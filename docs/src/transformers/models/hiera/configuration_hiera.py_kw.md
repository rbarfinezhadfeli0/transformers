# Keywords: configuration_hiera.py

**File**: `src/transformers/models/hiera/configuration_hiera.py`
**Keywords extracted**: 51

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_hiera.py_docs.md)

### `HieraConfig`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class HieraConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_hiera.py_docs.md)

### `HieraModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`HieraModel`]. It is used to instantiate a Hiera     model ac...

[View in documentation](configuration_hiera.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_hiera.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_hiera.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...e[0] ** (len(depths) - 1) != 0:             raise ValueError(                 f"masked_unit_size[0] ({masked_u...

[View in documentation](configuration_hiera.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 1

Context: ...n_size attribute in order to make Hiera work with VisionEncoderDecoderModel         # this indicates the channel dimension af...

[View in documentation](configuration_hiera.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ap = {"num_hidden_layers": "num_layers"}      def __init__(         self,         embed_dim=96,         imag...

[View in documentation](configuration_hiera.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ....config     ```"""      model_type = "hiera"      attribute_map = {"num_hidden_layers": "num_layers"}      def __...

[View in documentation](configuration_hiera.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_hiera.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...License. """Hiera model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_hiera.py_docs.md)

### `decoder_depth`

Occurrences: 4

Context: ...f decoder embeddings for MAE pretraining.         decoder_depth (`int`, *optional*):             Depth of the dec...

[View in documentation](configuration_hiera.py_docs.md)

### `decoder_hidden_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         decoder_hidden_size (`int`, *optional*):             Dimensionality o...

[View in documentation](configuration_hiera.py_docs.md)

### `decoder_num_heads`

Occurrences: 4

Context: ...Depth of the decoder for MAE pretraining.         decoder_num_heads (`int`, *optional*):             Number of attent...

[View in documentation](configuration_hiera.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...in each layer of the Transformer encoder.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_hiera.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...Config`] for more information.      Args:         embed_dim (`int`, *optional*, defaults to 96):             ...

[View in documentation](configuration_hiera.py_docs.md)

### `embed_dim_multiplier`

Occurrences: 5

Context: ...in each layer of the Transformer encoder.         embed_dim_multiplier (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_hiera.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`, `"relu"`,             `"selu"` and `"gelu_new"` are supported.         initializer_range (`floa...

[View in documentation](configuration_hiera.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class H...

[View in documentation](configuration_hiera.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class HieraConfig(BackboneConfigMixin...

[View in documentation](configuration_hiera.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...            The number of input channels.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_hiera.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...self.mask_ratio = mask_ratio         # we set the hidden_size attribute in order to make Hiera work with Vision...

[View in documentation](configuration_hiera.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...       Dimensionality of patch embedding.         image_size (`list(int)`, *optional*, defaults to `[224, 224]...

[View in documentation](configuration_hiera.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_hiera.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...ght value for layer normalization layers.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_hiera.py_docs.md)

### `layer_norm_init`

Occurrences: 4

Context: ...alizer for initializing all bias vectors.         layer_norm_init (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_hiera.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_hiera.py_docs.md)

### `mask_ratio`

Occurrences: 4

Context: ...e the pixel loss by the number of pixels.         mask_ratio (`float`, *optional*, defaults to 0.6):          ...

[View in documentation](configuration_hiera.py_docs.md)

### `masked_unit_attention`

Occurrences: 4

Context: ...             The size of the masked unit.         masked_unit_attention (`list(bool)`, *optional*, defaults to `[True, Tr...

[View in documentation](configuration_hiera.py_docs.md)

### `masked_unit_size`

Occurrences: 7

Context: ...            The stride of the query pool.         masked_unit_size (`list(int)`, *optional*, defaults to `[8, 8]`): ...

[View in documentation](configuration_hiera.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...`):             The padding of the patch.         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_hiera.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "hiera"      attribute_map = {"num_hidden_layer...

[View in documentation](configuration_hiera.py_docs.md)

### `normalize_pixel_loss`

Occurrences: 4

Context: ...layer of the decoder for MAE pretraining.         normalize_pixel_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_hiera.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ... to 0.0):             The drop path rate.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_hiera.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...of each layer in the Transformer encoder.         num_heads (`list(int)`, *optional*, defaults to `[1, 2, 4, ...

[View in documentation](configuration_hiera.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...      model_type = "hiera"      attribute_map = {"num_hidden_layers": "num_layers"}      def __init__(         self, ...

[View in documentation](configuration_hiera.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...iera"      attribute_map = {"num_hidden_layers": "num_layers"}      def __init__(         self,         embed_...

[View in documentation](configuration_hiera.py_docs.md)

### `num_query_pool`

Occurrences: 7

Context: ...in each layer of the Transformer encoder.         num_query_pool (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_hiera.py_docs.md)

### `out_features`

Occurrences: 6

Context: ... The ratio of masked tokens in the input.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_hiera.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_hiera.py_docs.md)

### `patch_padding`

Occurrences: 4

Context: ...]`):             The stride of the patch.         patch_padding (`list(int)`, *optional*, defaults to `[3, 3]`): ...

[View in documentation](configuration_hiera.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...  and (frames, height, width) for videos.         patch_size (`list(int)`, *optional*, defaults to `[7, 7]`): ...

[View in documentation](configuration_hiera.py_docs.md)

### `patch_stride`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         patch_stride (`list(int)`, *optional*, defaults to `[4, 4]`): ...

[View in documentation](configuration_hiera.py_docs.md)

### `query_stride`

Occurrences: 7

Context: ...         The number of query pool stages.         query_stride (`list(int)`, *optional*, defaults to `[2, 2]`): ...

[View in documentation](configuration_hiera.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](configuration_hiera.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ibute.       Example:      ```python     >>> from transformers import HieraConfig, HieraModel      >>> # Initial...

[View in documentation](configuration_hiera.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices and         ...

[View in documentation](configuration_hiera.py_docs.md)

### `zero_initializer`

Occurrences: 1

Context: ...tializing all weight matrices and             the zero_initializer for initializing all bias vectors.         layer_...

[View in documentation](configuration_hiera.py_docs.md)

