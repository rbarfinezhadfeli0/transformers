# Keywords: configuration_vitpose_backbone.py

**File**: `src/transformers/models/vitpose_backbone/configuration_vitpose_backbone.py`
**Keywords extracted**: 38

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `VitPose`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """VitPose backbone configuration"""  from ...configuration_...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `VitPoseBackbone`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`VitPoseBackbone`]. It is used to instantiate a     VitPose model ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `VitPoseBackboneConfig`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class VitPoseBackboneConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."""      model_type = "vitpose_backbone"      def __init__(         self,         image_size=[256, 192],    ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """VitPose backbone configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class VitPoseBackboneConfig(BackboneC...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ... in case `num_experts` is greater than 1.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...            The number of input channels.         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to `[256, 192]`):   ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         mlp_ratio (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "vitpose_backbone"      def __init__(         s...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `num_experts`

Occurrences: 5

Context: ... the hidden size in the attention layers.         num_experts (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...d a bias to the queries, keys and values.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `part_features`

Occurrences: 4

Context: ...  The number of experts in the MoE layer.         part_features (`int`, *optional*):             The number of pa...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`list[int]`, *optional*, defaults to `[16, 16]`)...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...n used by the layer normalization layers.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ribute.      Example:      ```python     >>> from transformers import VitPoseBackboneConfig, VitPoseBackbone    ...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

### `vitpose_backbone`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "vitpose_backbone"      def __init__(         self,         image_s...

[View in documentation](configuration_vitpose_backbone.py_docs.md)

