# Keywords: configuration_maskformer_swin.py

**File**: `src/transformers/models/maskformer/configuration_maskformer_swin.py`
**Keywords extracted**: 43

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """MaskFormer Swin Transformer model configuration"""  from ......

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `MaskFormerSwinConfig`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class MaskFormerSwinConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `MaskFormerSwinModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`MaskFormerSwinModel`]. It is used to instantiate     a Donut model ac...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 1

Context: ...en_size attribute in order to make Swin work with VisionEncoderDecoderModel         # this indicates the channel dimension af...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."num_hidden_layers": "num_layers",     }      def __init__(         self,         image_size=224,         pa...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...ted layers in the embeddings and encoder.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...  ```"""      model_type = "maskformer-swin"      attribute_map = {         "num_attention_heads": "num_heads",  ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... Swin Transformer model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         drop_path_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...            The number of input channels.         embed_dim (`int`, *optional*, defaults to 96):             ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`, `"relu"`,             `"selu"` and `"gelu_new"` are supported.         use_absolute_embeddings ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class MaskFormerSwinConfig(BackboneCo...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... 0.1):             Stochastic depth rate.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...be added to the queries, keys and values.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...er_range = initializer_range         # we set the hidden_size attribute in order to make Swin work with VisionE...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ition embeddings to the patch embeddings.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...aults to 7):             Size of windows.         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "maskformer-swin"      attribute_map = {       ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..."maskformer-swin"      attribute_map = {         "num_attention_heads": "num_heads",         "num_hidden_layers": "num_...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...of each layer in the Transformer encoder.         num_heads (`list[int]`, *optional*, defaults to `[3, 6, 12,...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...     "num_attention_heads": "num_heads",         "num_hidden_layers": "num_layers",     }      def __init__(         ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...eads": "num_heads",         "num_hidden_layers": "num_layers",     }      def __init__(         self,         ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...n used by the layer normalization layers.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...mensionality to embedding dimensionality.         qkv_bias (`bool`, *optional*, defaults to True):          ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ribute.      Example:      ```python     >>> from transformers import MaskFormerSwinConfig, MaskFormerSwinModel ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `use_absolute_embeddings`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         use_absolute_embeddings (`bool`, *optional*, defaults to False):         ...

[View in documentation](configuration_maskformer_swin.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...in each layer of the Transformer encoder.         window_size (`int`, *optional*, defaults to 7):             S...

[View in documentation](configuration_maskformer_swin.py_docs.md)

