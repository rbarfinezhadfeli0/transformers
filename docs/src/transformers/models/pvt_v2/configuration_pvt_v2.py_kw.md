# Keywords: configuration_pvt_v2.py

**File**: `src/transformers/models/pvt_v2/configuration_pvt_v2.py`
**Keywords extracted**: 42

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...mport logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   log...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...del configuration"""  from collections.abc import Callable from typing import Union  from ...configuration_u...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... Ding Liang, Tong Lu, Ping Luo, Ling Shao and The HuggingFace Inc. team. # All rights reserved. # # Licensed un...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... import Union  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ...utils.backbo...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `PvtV2Config`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class PvtV2Config(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `PvtV2Model`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`PvtV2Model`]. It is used to instantiate a Pvt V2     model a...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `Union`

Occurrences: 4

Context: ...ollections.abc import Callable from typing import Union  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ig     ```"""      model_type = "pvt_v2"      def __init__(         self,         image_size: Union[int, tup...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...Config from ...utils import logging from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...e License. """Pvt V2 model configuration"""  from collections.abc import Callable from typing import Union  from .....

[View in documentation](configuration_pvt_v2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...import Callable from typing import Union  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...output_features_output_indices   logger = logging.get_logger(__name__)   class PvtV2Config(BackboneConfigMixin...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...x FFNs in the             encoder blocks.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `hidden_sizes`

Occurrences: 4

Context: ...l reduction ratios in each encoder block.         hidden_sizes (`list[int]`, *optional*, defaults to `[32, 64, 1...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `image_size`

Occurrences: 9

Context: ...Config`] for more information.      Args:         image_size (`Union[int, tuple[int, int]]`, *optional*, defau...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...in the blocks of the Transformer encoder.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `linear_attention`

Occurrences: 4

Context: ...be added to the queries, keys and values.         linear_attention (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `mlp_ratios`

Occurrences: 4

Context: ...in each block of the Transformer encoder.         mlp_ratios (`list[int]`, *optional*, defaults to `[8, 8, 4, ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "pvt_v2"      def __init__(         self,      ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...atch embedding before each encoder block.         num_attention_heads (`list[int]`, *optional*, defaults to `[1, 2, 5, ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...quare image, or tuple of (height, width).         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `num_encoder_blocks`

Occurrences: 4

Context: ...            The number of input channels.         num_encoder_blocks (`[int]`, *optional*, defaults to 4):            ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...n layers rather than strided convolution.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `out_indices`

Occurrences: 6

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `patch_sizes`

Occurrences: 4

Context: ... Dimension of each of the encoder blocks.         patch_sizes (`list[int]`, *optional*, defaults to `[7, 3, 3, ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...n used by the layer normalization layers.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `sr_ratio`

Occurrences: 1

Context: ...Use linear attention complexity. If set to True, `sr_ratio` is ignored and average pooling is used for      ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `sr_ratios`

Occurrences: 4

Context: ...e number of layers in each encoder block.         sr_ratios (`list[int]`, *optional*, defaults to `[8, 4, 2, ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `stage_names`

Occurrences: 3

Context: ....linear_attention = linear_attention         self.stage_names = [f"stage{idx}" for idx in range(1, len(depths) ...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...t stage.     Example:      ```python     >>> from transformers import PvtV2Model, PvtV2Config      >>> # Initial...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         dro...

[View in documentation](configuration_pvt_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ion"""  from collections.abc import Callable from typing import Union  from ...configuration_utils import ...

[View in documentation](configuration_pvt_v2.py_docs.md)

