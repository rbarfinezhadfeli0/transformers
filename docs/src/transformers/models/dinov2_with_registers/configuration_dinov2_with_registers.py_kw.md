# Keywords: configuration_dinov2_with_registers.py

**File**: `src/transformers/models/dinov2_with_registers/configuration_dinov2_with_registers.py`
**Keywords extracted**: 38

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...TrainedConfig from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   cla...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `Dinov2WithRegistersConfig`

Occurrences: 4

Context: ...et_aligned_output_features_output_indices   class Dinov2WithRegistersConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta Inc. and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    model_type = "dinov2_with_registers"      def __init__(         self,         hidden_size=768,         n...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `apply_layernorm`

Occurrences: 4

Context: ...s defined in the `stage_names` attribute.         apply_layernorm (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...ation_utils import PreTrainedConfig from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...reshape the feature maps to 4D tensors of shape `(batch_size, hidden_size, height, width)` in             case...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ...utils.backbone_ut...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...    Initial value to use for layer scale.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   class Dinov2WithRegistersConfig(BackboneConfigM...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...f the MLPs relative to the `hidden_size`.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `layerscale_value`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         layerscale_value (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         mlp_ratio (`int`, *optional*, defaults to 4):             R...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "dinov2_with_registers"      def __init__(     ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `num_register_tokens`

Occurrences: 4

Context: ...se the SwiGLU feedforward neural network.         num_register_tokens (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...        Number of register tokens to use.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...            The number of input channels.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `reshape_hidden_states`

Occurrences: 4

Context: ...ps in case the model is used as backbone.         reshape_hidden_states (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ... be 3D tensors of shape `(batch_size,             seq_len, hidden_size)`.      Example:      ```python     ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/dinov2_with_registers/modular_dinov2_with_...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

### `use_swiglu_ffn`

Occurrences: 4

Context: ...ied in the main path of residual layers).         use_swiglu_ffn (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dinov2_with_registers.py_docs.md)

