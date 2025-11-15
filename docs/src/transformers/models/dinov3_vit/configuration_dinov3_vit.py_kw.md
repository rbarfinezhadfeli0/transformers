# Keywords: configuration_dinov3_vit.py

**File**: `src/transformers/models/dinov3_vit/configuration_dinov3_vit.py`
**Keywords extracted**: 48

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `DINOv3ViTConfig`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class DINOv3ViTConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...DINOv3 model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   ```"""      model_type = "dinov3_vit"      def __init__(         self,         patch_size: int = 16,     ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `apply_layernorm`

Occurrences: 4

Context: ... Will default to the last stage if unset.         apply_layernorm (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...    Initial value to use for layer scale.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         attention_dropout (`floa...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class DINOv3ViTConfig(BackboneConfigM...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         hidden_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...  The base period of the RoPE embeddings.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `key_bias`

Occurrences: 4

Context: ...er to add a bias to the query projection.         key_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `layerscale_value`

Occurrences: 4

Context: ... Whether to add a bias to the MLP layers.         layerscale_value (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...r to add a bias to the output projection.         mlp_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...fig     >>> config = model.config     ```"""      model_type = "dinov3_vit"      def __init__(         self,  ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each image.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...intermediate" (i.e., feed-forward) layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `num_register_tokens`

Occurrences: 4

Context: ...se the SwiGLU feedforward neural network.         num_register_tokens (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `out_features`

Occurrences: 4

Context: ...lied only in training mode if not `None`.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `out_indices`

Occurrences: 4

Context: ... Will default to the last stage if unset.         out_indices (`list[int]`, *optional*):             If used as...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `pos_embed_jitter`

Occurrences: 4

Context: ...lied only in training mode if not `None`.         pos_embed_jitter (`float`, *optional*):             Amount to rand...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `pos_embed_rescale`

Occurrences: 4

Context: ...lied only in training mode if not `None`.         pos_embed_rescale (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `pos_embed_shift`

Occurrences: 4

Context: ...           The number of register tokens.         pos_embed_shift (`float`, *optional*):             Amount to rand...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `proj_bias`

Occurrences: 4

Context: ...er to add a bias to the value projection.         proj_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `query_bias`

Occurrences: 4

Context: ...            The number of input channels.         query_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `reshape_hidden_states`

Occurrences: 4

Context: ...o the feature maps when used as backbone.         reshape_hidden_states (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ...n used by the layer normalization layers.         rope_theta (`float`, *optional*, defaults to 100.0):        ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ...        # Initialize backbone stage names         stage_names = ["stem"] + [f"stage{i}" for i in range(1, num_h...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ckbone.      Example:      ```python     >>> from transformers import DINOv3ViTConfig, DINOv3ViTModel      >>> #...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. """DINOv3 model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `use_gated_mlp`

Occurrences: 4

Context: ...ied in the main path of residual layers).         use_gated_mlp (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

### `value_bias`

Occurrences: 4

Context: ...ther to add a bias to the key projection.         value_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_dinov3_vit.py_docs.md)

