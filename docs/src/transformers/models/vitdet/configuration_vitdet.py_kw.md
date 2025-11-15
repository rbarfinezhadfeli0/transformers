# Keywords: configuration_vitdet.py

**File**: `src/transformers/models/vitdet/configuration_vitdet.py`
**Keywords extracted**: 41

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_vitdet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_vitdet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_vitdet.py_docs.md)

### `VitDet`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """VitDet model configuration"""  from ...configuration_uti...

[View in documentation](configuration_vitdet.py_docs.md)

### `VitDetConfig`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class VitDetConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_vitdet.py_docs.md)

### `VitDetModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`VitDetModel`]. It is used to instantiate an     VitDet model ...

[View in documentation](configuration_vitdet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ig     ```"""      model_type = "vitdet"      def __init__(         self,         hidden_size=768,         n...

[View in documentation](configuration_vitdet.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_vitdet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icense. """VitDet model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_vitdet.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vitdet.py_docs.md)

### `dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vitdet.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         dropout_prob (`float`, *...

[View in documentation](configuration_vitdet.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_vitdet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class VitDetConfig(BackboneConfigMixi...

[View in documentation](configuration_vitdet.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...Ratio of mlp hidden dim to embedding dim.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_vitdet.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_vitdet.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_vitdet.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_vitdet.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_vitdet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_vitdet.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         mlp_ratio (`int`, *optional*, defaults to 4):             R...

[View in documentation](configuration_vitdet.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "vitdet"      def __init__(         self,      ...

[View in documentation](configuration_vitdet.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vitdet.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_vitdet.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vitdet.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...        The size of the attention window.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_vitdet.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_vitdet.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...lution) of each image during pretraining.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_vitdet.py_docs.md)

### `pretrain_image_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         pretrain_image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_vitdet.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...            The number of input channels.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vitdet.py_docs.md)

### `residual_block_indices`

Occurrences: 4

Context: ...instead of regular global self-attention.         residual_block_indices (`list[int]`, *optional*, defaults to `[]`):     ...

[View in documentation](configuration_vitdet.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](configuration_vitdet.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ribute.      Example:      ```python     >>> from transformers import VitDetConfig, VitDetModel      >>> # Initi...

[View in documentation](configuration_vitdet.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_vitdet.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 4

Context: ...ve an extra residual block after the MLP.         use_absolute_position_embeddings (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vitdet.py_docs.md)

### `use_relative_position_embeddings`

Occurrences: 4

Context: ...ition embeddings to the patch embeddings.         use_relative_position_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_vitdet.py_docs.md)

### `window_block_indices`

Occurrences: 4

Context: ... 0.0):             Stochastic depth rate.         window_block_indices (`list[int]`, *optional*, defaults to `[]`):     ...

[View in documentation](configuration_vitdet.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...osition embeddings to the attention maps.         window_size (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_vitdet.py_docs.md)

