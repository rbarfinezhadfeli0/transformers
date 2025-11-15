# Keywords: configuration_pvt.py

**File**: `src/transformers/models/pvt/configuration_pvt.py`
**Keywords extracted**: 32

---

## Keyword Index

### `Callable`

Occurrences: 2

Context: ...del configuration"""  from collections.abc import Callable, Mapping  from ...configuration_utils import PreT...

[View in documentation](configuration_pvt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... Ding Liang, Tong Lu, Ping Luo, Ling Shao and The HuggingFace Inc. team. # All rights reserved. # # Licensed un...

[View in documentation](configuration_pvt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...able, Mapping  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_pvt.py_docs.md)

### `PvtConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PvtConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_pvt.py_docs.md)

### `PvtModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`PvtModel`]. It is used to instantiate an Pvt     model acc...

[View in documentation](configuration_pvt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfig     ```"""      model_type = "pvt"      def __init__(         self,         image_size: int = 224,    ...

[View in documentation](configuration_pvt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_pvt.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... the License. """Pvt model configuration"""  from collections.abc import Callable, Mapping  from ...configuration_u...

[View in documentation](configuration_pvt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...collections.abc import Callable, Mapping  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_pvt.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_pvt.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_pvt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class PvtConfig(PreTrainedConfig):   ...

[View in documentation](configuration_pvt.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...x FFNs in the             encoder blocks.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_pvt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_pvt.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...e reduction ratios in each encoder block.         hidden_sizes (`list[int]`, *optional*, defaults to `[64, 128, ...

[View in documentation](configuration_pvt.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_pvt.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_pvt.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...in the blocks of the Transformer encoder.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_pvt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_pvt.py_docs.md)

### `mlp_ratios`

Occurrences: 4

Context: ...in each block of the Transformer encoder.         mlp_ratios (`list[int]`, *optional*, defaults to `[8, 8, 4, ...

[View in documentation](configuration_pvt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "pvt"      def __init__(         self,         ...

[View in documentation](configuration_pvt.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...        Stride before each encoder block.         num_attention_heads (`list[int]`, *optional*, defaults to `[1, 2, 5, ...

[View in documentation](configuration_pvt.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...to 224):             The input image size         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_pvt.py_docs.md)

### `num_encoder_blocks`

Occurrences: 4

Context: ...            The number of input channels.         num_encoder_blocks (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_pvt.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...be added to the queries, keys and values.         num_labels ('int', *optional*, defaults to 1000):           ...

[View in documentation](configuration_pvt.py_docs.md)

### `patch_sizes`

Occurrences: 4

Context: ... Dimension of each of the encoder blocks.         patch_sizes (`list[int]`, *optional*, defaults to `[4, 2, 2, ...

[View in documentation](configuration_pvt.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...n used by the layer normalization layers.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_pvt.py_docs.md)

### `sequence_reduction_ratios`

Occurrences: 4

Context: ...e number of layers in each encoder block.         sequence_reduction_ratios (`list[int]`, *optional*, defaults to `[8, 4, 2, ...

[View in documentation](configuration_pvt.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...classes.     Example:      ```python     >>> from transformers import PvtModel, PvtConfig      >>> # Initializin...

[View in documentation](configuration_pvt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         dro...

[View in documentation](configuration_pvt.py_docs.md)

