# Keywords: configuration_data2vec_vision.py

**File**: `src/transformers/models/data2vec/configuration_data2vec_vision.py`
**Keywords extracted**: 40

---

## Keyword Index

### `Data2VecVisionConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Data2VecVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright Meta Platforms and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...`"""      model_type = "data2vec-vision"      def __init__(         self,         hidden_size=768,         n...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `auxiliary_channels`

Occurrences: 4

Context: ...cross-entropy loss of the auxiliary head.         auxiliary_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `auxiliary_concat_input`

Occurrences: 4

Context: ...onal layers to use in the auxiliary head.         auxiliary_concat_input (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `auxiliary_loss_weight`

Occurrences: 4

Context: ...to use an auxiliary head during training.         auxiliary_loss_weight (`float`, *optional*, defaults to 0.4):          ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `auxiliary_num_convs`

Occurrences: 4

Context: ...of channels to use in the auxiliary head.         auxiliary_num_convs (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..."""Data2VecVision model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ... for large. Set 0 to disable layer scale.         drop_path_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class Data2VecVisionConfig(PreTrained...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...vec-vision-base) architecture.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `layer_scale_init_value`

Occurrences: 4

Context: ...self-attention layers of the Transformer.         layer_scale_init_value (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "data2vec-vision"      def __init__(         se...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `out_indices`

Occurrences: 4

Context: ... before applying the classification head.         out_indices (`list[int]`, *optional*, defaults to `[3, 5, 7, ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `pool_scales`

Occurrences: 4

Context: ...re maps to use for semantic segmentation.         pool_scales (`tuple[int]`, *optional*, defaults to `[1, 2, 3,...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 4

Context: ...he input before the classification layer.         semantic_loss_ignore_index (`int`, *optional*, defaults to 255):            ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... model.      Example:      ```python     >>> from transformers import Data2VecVisionConfig, Data2VecVisionModel ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 4

Context: ...e a mask token for masked image modeling.         use_absolute_position_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `use_auxiliary_head`

Occurrences: 4

Context: ...d Module applied on the last feature map.         use_auxiliary_head (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `use_mask_token`

Occurrences: 4

Context: ...            The number of input channels.         use_mask_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `use_mean_pooling`

Occurrences: 4

Context: ...ied in the main path of residual layers).         use_mean_pooling (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `use_relative_position_bias`

Occurrences: 4

Context: ... BERT-style absolute position embeddings.         use_relative_position_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

### `use_shared_relative_position_bias`

Occurrences: 4

Context: ... embeddings in the self-attention layers.         use_shared_relative_position_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_data2vec_vision.py_docs.md)

