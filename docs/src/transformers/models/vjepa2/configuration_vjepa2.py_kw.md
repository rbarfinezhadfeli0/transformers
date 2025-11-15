# Keywords: configuration_vjepa2.py

**File**: `src/transformers/models/vjepa2/configuration_vjepa2.py`
**Keywords extracted**: 34

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_vjepa2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig   class VJEPA2Config(PreTrainedConfig):     r""" ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `VJEPA2Config`

Occurrences: 4

Context: ...nfiguration_utils import PreTrainedConfig   class VJEPA2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_vjepa2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ig     ```"""      model_type = "vjepa2"      def __init__(         self,         patch_size=16,         cro...

[View in documentation](configuration_vjepa2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """VJEPA 2 model configuration"""  from ...configuration_utils import PreTrainedConfig   class VJEPA2Config(PreT...

[View in documentation](configuration_vjepa2.py_docs.md)

### `crop_size`

Occurrences: 5

Context: ...     The size (resolution) of each patch.         crop_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...:             The number of hidden layers         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `frames_per_clip`

Occurrences: 4

Context: ...            Input resolution of the model         frames_per_clip (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         initializer_range (`floa...

[View in documentation](configuration_vjepa2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...obability for all fully connected layers.         hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...rastor, check paper for more information.         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...nitializer_range = initializer_range         self.image_size = crop_size         self.attention_dropout = atte...

[View in documentation](configuration_vjepa2.py_docs.md)

### `in_chans`

Occurrences: 4

Context: ...     Dimensionality of the encoder layers         in_chans (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_vjepa2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...in Encoder relative to the `hidden_size`.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ...ied in the main path of residual layers).         mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "vjepa2"      def __init__(         self,      ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...             The number of input channels         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...s for each attention layer in the Encoder         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `num_pooler_layers`

Occurrences: 4

Context: ...  The dropout probability for attentions.         num_pooler_layers (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_vjepa2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `pred_hidden_size`

Occurrences: 5

Context: ...r of self-attention layers in the pooler.         pred_hidden_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `pred_mlp_ratio`

Occurrences: 4

Context: ... the mask tokens in the predictor with 0.         pred_mlp_ratio (`float`, *optional*, defaults to 4.0):          ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `pred_num_attention_heads`

Occurrences: 4

Context: ...   Dimensionality of the predictor layers         pred_num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `pred_num_hidden_layers`

Occurrences: 4

Context: ...for each attention layer in the Predictor         pred_num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `pred_num_mask_tokens`

Occurrences: 4

Context: ... Number of hidden layers in the Predictor         pred_num_mask_tokens (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `pred_zero_init_mask_tokens`

Occurrences: 4

Context: ...er of mask tokens to use in the Predictor         pred_zero_init_mask_tokens (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...n used by the layer normalization layers.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vjepa2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ..._size`.      Example:      ```python     >>> from transformers import VJEPA2Config, VJEPA2Model      >>> # Initi...

[View in documentation](configuration_vjepa2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         att...

[View in documentation](configuration_vjepa2.py_docs.md)

### `tubelet_size`

Occurrences: 4

Context: ...etrained with. Does not impact inference.         tubelet_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_vjepa2.py_docs.md)

