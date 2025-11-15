# Keywords: configuration_segformer.py

**File**: `src/transformers/models/segformer/configuration_segformer.py`
**Keywords extracted**: 34

---

## Keyword Index

### `FutureWarning`

Occurrences: 1

Context: ...t of reshape_last_stage = True.",                 FutureWarning,             )          self.num_channels = num_c...

[View in documentation](configuration_segformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 NVIDIA and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_segformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port warnings  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_segformer.py_docs.md)

### `SegFormer`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """SegFormer model configuration"""  import warnings  from ......

[View in documentation](configuration_segformer.py_docs.md)

### `SegformerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class SegformerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_segformer.py_docs.md)

### `SegformerModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`SegformerModel`]. It is used to instantiate an     SegFormer mod...

[View in documentation](configuration_segformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    ```"""      model_type = "segformer"      def __init__(         self,         num_channels=3,         nu...

[View in documentation](configuration_segformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_segformer.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         classifier_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_segformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... model configuration"""  import warnings  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_segformer.py_docs.md)

### `decoder_hidden_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         decoder_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_segformer.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         drop_path_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_segformer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_segformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class SegformerConfig(PreTrainedConfi...

[View in documentation](configuration_segformer.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...x FFNs in the             encoder blocks.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_segformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_segformer.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...e reduction ratios in each encoder block.         hidden_sizes (`list[int]`, *optional*, defaults to `[32, 64, 1...

[View in documentation](configuration_segformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...obability before the classification head.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_segformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...in the blocks of the Transformer encoder.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_segformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_segformer.py_docs.md)

### `mlp_ratios`

Occurrences: 4

Context: ...in each block of the Transformer encoder.         mlp_ratios (`list[int]`, *optional*, defaults to `[4, 4, 4, ...

[View in documentation](configuration_segformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "segformer"      def __init__(         self,   ...

[View in documentation](configuration_segformer.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...        Stride before each encoder block.         num_attention_heads (`list[int]`, *optional*, defaults to `[1, 2, 5, ...

[View in documentation](configuration_segformer.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_segformer.py_docs.md)

### `num_encoder_blocks`

Occurrences: 4

Context: ...            The number of input channels.         num_encoder_blocks (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_segformer.py_docs.md)

### `patch_sizes`

Occurrences: 4

Context: ... Dimension of each of the encoder blocks.         patch_sizes (`list[int]`, *optional*, defaults to `[7, 3, 3, ...

[View in documentation](configuration_segformer.py_docs.md)

### `reshape_last_stage`

Occurrences: 5

Context: ...:         super().__init__(**kwargs)          if "reshape_last_stage" in kwargs and kwargs["reshape_last_stage"] is Fa...

[View in documentation](configuration_segformer.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 4

Context: ...The dimension of the all-MLP decode head.         semantic_loss_ignore_index (`int`, *optional*, defaults to 255):            ...

[View in documentation](configuration_segformer.py_docs.md)

### `sr_ratios`

Occurrences: 4

Context: ...e number of layers in each encoder block.         sr_ratios (`list[int]`, *optional*, defaults to `[8, 4, 2, ...

[View in documentation](configuration_segformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... model.      Example:      ```python     >>> from transformers import SegformerModel, SegformerConfig      >>> #...

[View in documentation](configuration_segformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         dro...

[View in documentation](configuration_segformer.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...ense. """SegFormer model configuration"""  import warnings  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_segformer.py_docs.md)

