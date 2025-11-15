# Keywords: configuration_cvt.py

**File**: `src/transformers/models/cvt/configuration_cvt.py`
**Keywords extracted**: 35

---

## Keyword Index

### `CvtConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class CvtConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_cvt.py_docs.md)

### `CvtModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`CvtModel`]. It is used to instantiate a CvT model     acco...

[View in documentation](configuration_cvt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_cvt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_cvt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfig     ```"""      model_type = "cvt"      def __init__(         self,         num_channels=3,         pa...

[View in documentation](configuration_cvt.py_docs.md)

### `attention_drop_rate`

Occurrences: 4

Context: ...x FFNs in the             encoder blocks.         attention_drop_rate (`list[float]`, *optional*, defaults to `[0.0, 0....

[View in documentation](configuration_cvt.py_docs.md)

### `cls_token`

Occurrences: 4

Context: ...ol for query, key and value in attentions         cls_token (`list[bool]`, *optional*, defaults to `[False, F...

[View in documentation](configuration_cvt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e License. """CvT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_cvt.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...o for the patch embeddings probabilities.         drop_path_rate (`list[float]`, *optional*, defaults to `[0.0, 0....

[View in documentation](configuration_cvt.py_docs.md)

### `drop_rate`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         drop_rate (`list[float]`, *optional*, defaults to `[0.0, 0....

[View in documentation](configuration_cvt.py_docs.md)

### `dw_bn`

Occurrences: 6

Context: ...method (`list[string]`, *optional*, defaults to ["dw_bn", "dw_bn", "dw_bn"]`):             The projection...

[View in documentation](configuration_cvt.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...g size of each encoder's patch embedding.         embed_dim (`list[int]`, *optional*, defaults to `[64, 192, ...

[View in documentation](configuration_cvt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class CvtConfig(PreTrainedConfig):   ...

[View in documentation](configuration_cvt.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... stride size for query in attention layer         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_cvt.py_docs.md)

### `kernel_qkv`

Occurrences: 4

Context: ...             Linear projection use "avg".         kernel_qkv (`list[int]`, *optional*, defaults to `[3, 3, 3]`...

[View in documentation](configuration_cvt.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-6):         ...

[View in documentation](configuration_cvt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_cvt.py_docs.md)

### `mlp_ratio`

Occurrences: 3

Context: ...eads=[1, 3, 6],         depth=[1, 2, 10],         mlp_ratio=[4.0, 4.0, 4.0],         attention_drop_rate=[0.0...

[View in documentation](configuration_cvt.py_docs.md)

### `mlp_ratios`

Occurrences: 1

Context: ...e number of layers in each encoder block.         mlp_ratios (`list[float]`, *optional*, defaults to `[4.0, 4....

[View in documentation](configuration_cvt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "cvt"      def __init__(         self,         ...

[View in documentation](configuration_cvt.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_cvt.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ... Dimension of each of the encoder blocks.         num_heads (`list[int]`, *optional*, defaults to `[1, 3, 6]`...

[View in documentation](configuration_cvt.py_docs.md)

### `padding_kv`

Occurrences: 4

Context: ...r query, key and value in attention layer         padding_kv (`list[int]`, *optional*, defaults to `[1, 1, 1]`...

[View in documentation](configuration_cvt.py_docs.md)

### `padding_q`

Occurrences: 4

Context: ...size for key and value in attention layer         padding_q (`list[int]`, *optional*, defaults to `[1, 1, 1]`...

[View in documentation](configuration_cvt.py_docs.md)

### `patch_padding`

Occurrences: 4

Context: ...e size of each encoder's patch embedding.         patch_padding (`list[int]`, *optional*, defaults to `[2, 1, 1]`...

[View in documentation](configuration_cvt.py_docs.md)

### `patch_sizes`

Occurrences: 4

Context: ...            The number of input channels.         patch_sizes (`list[int]`, *optional*, defaults to `[7, 3, 3]`...

[View in documentation](configuration_cvt.py_docs.md)

### `patch_stride`

Occurrences: 4

Context: ...l size of each encoder's patch embedding.         patch_stride (`list[int]`, *optional*, defaults to `[4, 2, 2]`...

[View in documentation](configuration_cvt.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...in the blocks of the Transformer encoder.         qkv_bias (`list[bool]`, *optional*, defaults to `[True, Tr...

[View in documentation](configuration_cvt.py_docs.md)

### `qkv_projection_method`

Occurrences: 4

Context: ... the output of each of the last 3 stages.         qkv_projection_method (`list[string]`, *optional*, defaults to ["dw_bn"...

[View in documentation](configuration_cvt.py_docs.md)

### `stride_kv`

Occurrences: 4

Context: ...size for key and value in attention layer         stride_kv (`list[int]`, *optional*, defaults to `[2, 2, 2]`...

[View in documentation](configuration_cvt.py_docs.md)

### `stride_q`

Occurrences: 4

Context: ...padding size for query in attention layer         stride_q (`list[int]`, *optional*, defaults to `[1, 1, 1]`...

[View in documentation](configuration_cvt.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...layers.      Example:      ```python     >>> from transformers import CvtConfig, CvtModel      >>> # Initializin...

[View in documentation](configuration_cvt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_cvt.py_docs.md)

