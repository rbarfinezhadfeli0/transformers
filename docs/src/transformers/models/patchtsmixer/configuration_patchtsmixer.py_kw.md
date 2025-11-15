# Keywords: configuration_patchtsmixer.py

**File**: `src/transformers/models/patchtsmixer/configuration_patchtsmixer.py`
**Keywords extracted**: 59

---

## Keyword Index

### `BatchNorm`

Occurrences: 1

Context: ... `"LayerNorm"`):             Normalization layer (BatchNorm or LayerNorm).         self_attn (`bool`, *option...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 IBM and HuggingFace Inc. team. All Rights Reserved. # # Licensed unde...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...       norm_mlp (`str`, *optional*, defaults to `"LayerNorm"`):             Normalization layer (BatchNorm or...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `Optional`

Occurrences: 6

Context: ...SMixer model configuration"""  from typing import Optional, Union  from ...configuration_utils import PreTra...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `PatchTSMixerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PatchTSMixerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...tional, Union  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ry, or the default initialization in             `PyTorch`. Setting it to `False` performs `PyTorch` weight...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."num_hidden_layers": "num_layers",     }      def __init__(         self,         # Time series specific con...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...g     ```"""      model_type = "patchtsmixer"     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `avg_pool`

Occurrences: 1

Context: ... are `None`, "use_last",             "max_pool", "avg_pool".      Example:      ```python     >>> from trans...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `channel_consistent_masking`

Occurrences: 4

Context: ...masked portions, or on the entire output.         channel_consistent_masking (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `common_channel`

Occurrences: 4

Context: ....7         mode (`str`, *optional*, defaults to `"common_channel"`):             Mixer Mode. Determines how to pro...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...n"""  from typing import Optional, Union  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `context_length`

Occurrences: 5

Context: ...Config`] for more information.      Args:         context_length (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...e in parallel for probabilistic forecast.         d_model (`int`, *optional*, defaults to 8):             H...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `distribution_output`

Occurrences: 5

Context: ...loss function for the model corresponding to the `distribution_output` head. For parametric             distributions i...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `expansion_factor`

Occurrences: 4

Context: ...arger value indicates more complex model.         expansion_factor (`int`, *optional*, defaults to 2):             E...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `gated_attn`

Occurrences: 4

Context: ...correlations are very important to model)         gated_attn (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class PatchTSMixerConfig(PreTrainedCo...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `head_aggregation`

Occurrences: 4

Context: ...or the regression task. Defaults to None.         head_aggregation (`str`, *optional*, defaults to `"max_pool"`):   ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `head_dropout`

Occurrences: 4

Context: ...s that are not masked during pretraining.         head_dropout (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...e = "patchtsmixer"     attribute_map = {         "hidden_size": "d_model",         "num_hidden_layers": "num_la...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...the mean squared             error "mse".         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `mask_type`

Occurrences: 5

Context: ...for numerical stability of normalization.         mask_type (`str`, *optional*, defaults to `"random"`):     ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `mask_value`

Occurrences: 4

Context: ...nt is only used for forecast pretraining.         mask_value (`float`, *optional*, defaults to `0.0`):        ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `masked_loss`

Occurrences: 4

Context: ...to `0.0`):             Mask value to use.         masked_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `max_pool`

Occurrences: 3

Context: ...ead_aggregation (`str`, *optional*, defaults to `"max_pool"`):             Aggregation mode to enable for cl...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `mix_channel`

Occurrences: 2

Context: ... the channels. Allowed values: "common_channel", "mix_channel". In             "common_channel" mode, we follow...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "patchtsmixer"     attribute_map = {         "h...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `negative_binomial`

Occurrences: 1

Context: ...d be either "student_t", "normal" or             "negative_binomial".         prediction_length (`int`, *optional*, d...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...performs `PyTorch` weight initialization.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `norm_mlp`

Occurrences: 4

Context: ...ue`):             Enable Gated Attention.         norm_mlp (`str`, *optional*, defaults to `"LayerNorm"`):  ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `num_forecast_mask_patches`

Occurrences: 4

Context: ...om`. Higher value indicates more masking.         num_forecast_mask_patches (`int` or `list`, *optional*, defaults to `[2]`):...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ap = {         "hidden_size": "d_model",         "num_hidden_layers": "num_layers",     }      def __init__(         ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `num_input_channels`

Occurrences: 4

Context: ... The patch length for the input sequence.         num_input_channels (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...arger value indicates more complex model.         num_layers (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `num_parallel_samples`

Occurrences: 4

Context: ...want             non-overlapping patches.         num_parallel_samples (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `num_patches`

Occurrences: 1

Context: ...    self.head_dropout = head_dropout         self.num_patches = (max(context_length, patch_length) - patch_leng...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `num_targets`

Occurrences: 4

Context: ...ction and target before loss computation.         num_targets (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `output_range`

Occurrences: 4

Context: ...egressed variable) for a regression task.         output_range (`list`, *optional*):             Output range to...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `patch_last`

Occurrences: 1

Context: ...      self.masked_loss = masked_loss         self.patch_last = True         self.use_positional_encoding = use...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `patch_length`

Occurrences: 9

Context: ...xt/history length for the input sequence.         patch_length (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `patch_stride`

Occurrences: 5

Context: ...ut variates. For Univariate, set it to 1.         patch_stride (`int`, *optional*, defaults to 8):             D...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `positional_encoding_type`

Occurrences: 4

Context: ...`self_attn` is             set to `True`.         positional_encoding_type (`str`, *optional*, defaults to `"sincos"`):     ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...ormal weight initialization distribution.         post_init (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `prediction_channel_indices`

Occurrences: 4

Context: ...task. Also known as the Forecast Horizon.         prediction_channel_indices (`list`, *optional*):             List of channel...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `prediction_length`

Occurrences: 4

Context: ...rmal" or             "negative_binomial".         prediction_length (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `random_mask_ratio`

Occurrences: 4

Context: ...sking, points are masked towards the end.         random_mask_ratio (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...alization layer (BatchNorm or LayerNorm).         self_attn (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `self_attn_heads`

Occurrences: 4

Context: ...and modelling             across patches.         self_attn_heads (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `student_t`

Occurrences: 3

Context: ...ution_output (`string`, *optional*, defaults to `"student_t"`):             The distribution emission head fo...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...Whether to use custom weight initialization from `transformers` library, or the default initialization in       ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """PatchTSMixer model configuration"""  from typing import Optional, Union  from ...configuration_uti...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `unmasked_channel_indices`

Occurrences: 4

Context: ...ns will vary             across channels.         unmasked_channel_indices (`list`, *optional*):             Channels that a...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `use_last`

Occurrences: 1

Context: ...n or regression task. Allowed values are `None`, "use_last",             "max_pool", "avg_pool".      Exampl...

[View in documentation](configuration_patchtsmixer.py_docs.md)

### `use_positional_encoding`

Occurrences: 5

Context: ...s only when `self_attn` is set to `True`.         use_positional_encoding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_patchtsmixer.py_docs.md)

