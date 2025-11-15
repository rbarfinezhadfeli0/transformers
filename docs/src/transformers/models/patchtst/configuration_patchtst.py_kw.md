# Keywords: configuration_patchtst.py

**File**: `src/transformers/models/patchtst/configuration_patchtst.py`
**Keywords extracted**: 54

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_patchtst.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...tchTST model configuration"""  from typing import Optional, Union  from transformers.configuration_utils imp...

[View in documentation](configuration_patchtst.py_docs.md)

### `PatchTSTConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PatchTSTConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_patchtst.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...ion  from transformers.configuration_utils import PreTrainedConfig from transformers.utils import logging   logger =...

[View in documentation](configuration_patchtst.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...dden_layers": "num_hidden_layers",     }      def __init__(         self,         # time series specific con...

[View in documentation](configuration_patchtst.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...to add bias in the feed-forward networks.         activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_patchtst.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...for numerical stability of normalization.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_patchtst.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "patchtst"     attribute_map = {         "hidden_size": "d_model",         "nu...

[View in documentation](configuration_patchtst.py_docs.md)

### `channel_attention`

Occurrences: 4

Context: ... the input embedding across all channels.         channel_attention (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_patchtst.py_docs.md)

### `channel_consistent_masking`

Occurrences: 4

Context: ...sed             for forecast pretraining.         channel_consistent_masking (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_patchtst.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... typing import Optional, Union  from transformers.configuration_utils import PreTrainedConfig from transformers.utils i...

[View in documentation](configuration_patchtst.py_docs.md)

### `context_length`

Occurrences: 4

Context: ...case of             multivariate targets.         context_length (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_patchtst.py_docs.md)

### `d_model`

Occurrences: 5

Context: ... 3):             Number of hidden layers.         d_model (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_patchtst.py_docs.md)

### `distribution_output`

Occurrences: 5

Context: ...The context length of the input sequence.         distribution_output (`str`, *optional*, defaults to `"student_t"`):  ...

[View in documentation](configuration_patchtst.py_docs.md)

### `do_mask_input`

Occurrences: 4

Context: ... the             scaler is set to "mean".         do_mask_input (`bool`, *optional*):             Apply masking d...

[View in documentation](configuration_patchtst.py_docs.md)

### `ff_dropout`

Occurrences: 4

Context: ...  The dropout path in the residual block.         ff_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_patchtst.py_docs.md)

### `ffn_dim`

Occurrences: 4

Context: ...r to allow channels to attend each other.         ffn_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_patchtst.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nsformers.utils import logging   logger = logging.get_logger(__name__)   class PatchTSTConfig(PreTrainedConfig...

[View in documentation](configuration_patchtst.py_docs.md)

### `head_dropout`

Occurrences: 4

Context: ...mean"`, `"max"` and `None` are supported.         head_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_patchtst.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ..._type = "patchtst"     attribute_map = {         "hidden_size": "d_model",         "num_attention_heads": "num_...

[View in documentation](configuration_patchtst.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...):             Whether cls token is used.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_patchtst.py_docs.md)

### `logging`

Occurrences: 2

Context: ...t PreTrainedConfig from transformers.utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_patchtst.py_docs.md)

### `mask_type`

Occurrences: 4

Context: ...    Apply masking during the pretraining.         mask_type (`str`, *optional*, defaults to `"random"`):     ...

[View in documentation](configuration_patchtst.py_docs.md)

### `mask_value`

Occurrences: 5

Context: ...en 1 and             `num_input_channels`         mask_value (`int`, *optional*, defaults to 0):             V...

[View in documentation](configuration_patchtst.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "patchtst"     attribute_map = {         "hidde...

[View in documentation](configuration_patchtst.py_docs.md)

### `n_vars`

Occurrences: 1

Context: ...  self.num_input_channels = num_input_channels  # n_vars         self.loss = loss         self.distributio...

[View in documentation](configuration_patchtst.py_docs.md)

### `negative_binomial`

Occurrences: 1

Context: ...d be either "student_t", "normal" or             "negative_binomial".         loss (`str`, *optional*, defaults to `"...

[View in documentation](configuration_patchtst.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...r. Can be `"batchnorm"` or `"layernorm"`.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_patchtst.py_docs.md)

### `norm_type`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         norm_type (`str` , *optional*, defaults to `"batchnorm"`): ...

[View in documentation](configuration_patchtst.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...Dimensionality of the transformer layers.         num_attention_heads (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_patchtst.py_docs.md)

### `num_forecast_mask_patches`

Occurrences: 4

Context: ...the input data during random pretraining.         num_forecast_mask_patches (`int` or `list`, *optional*, defaults to `[2]`):...

[View in documentation](configuration_patchtst.py_docs.md)

### `num_hidden_layers`

Occurrences: 6

Context: ...the stride of the patchification process.         num_hidden_layers (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_patchtst.py_docs.md)

### `num_input_channels`

Occurrences: 5

Context: ...Config`] for more information.      Args:         num_input_channels (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_patchtst.py_docs.md)

### `num_parallel_samples`

Occurrences: 6

Context: ...roduce             values within a range.         num_parallel_samples (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_patchtst.py_docs.md)

### `num_targets`

Occurrences: 4

Context: ...ction horizon that the model will output.         num_targets (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_patchtst.py_docs.md)

### `output_range`

Occurrences: 4

Context: ... it is the number of             classes.         output_range (`list`, *optional*):             Output range fo...

[View in documentation](configuration_patchtst.py_docs.md)

### `patch_length`

Occurrences: 4

Context: ...the mean squared             error "mse".         patch_length (`int`, *optional*, defaults to 1):             D...

[View in documentation](configuration_patchtst.py_docs.md)

### `patch_stride`

Occurrences: 4

Context: ...tch length of the patchification process.         patch_stride (`int`, *optional*, defaults to 1):             D...

[View in documentation](configuration_patchtst.py_docs.md)

### `path_dropout`

Occurrences: 4

Context: ...bility in the positional embedding layer.         path_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_patchtst.py_docs.md)

### `pooling_type`

Occurrences: 4

Context: ...d patches will be filled by `mask_value`.         pooling_type (`str`, *optional*, defaults to `"mean"`):       ...

[View in documentation](configuration_patchtst.py_docs.md)

### `positional_dropout`

Occurrences: 4

Context: ...bability for the attention probabilities.         positional_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_patchtst.py_docs.md)

### `positional_encoding_type`

Occurrences: 4

Context: ...            applied after residual block.         positional_encoding_type (`str`, *optional*, defaults to `"sincos"`):     ...

[View in documentation](configuration_patchtst.py_docs.md)

### `pre_norm`

Occurrences: 5

Context: ...rmer.`"gelu"` and `"relu"` are supported.         pre_norm (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_patchtst.py_docs.md)

### `prediction_length`

Occurrences: 5

Context: ...        The dropout probability for head.         prediction_length (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_patchtst.py_docs.md)

### `random_mask_ratio`

Occurrences: 4

Context: ...and `"forecast"` are currently supported.         random_mask_ratio (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_patchtst.py_docs.md)

### `share_embedding`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         share_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_patchtst.py_docs.md)

### `share_projection`

Occurrences: 4

Context: ...ormal weight initialization distribution.         share_projection (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_patchtst.py_docs.md)

### `student_t`

Occurrences: 3

Context: ...ribution_output (`str`, *optional*, defaults to `"student_t"`):             The distribution emission head fo...

[View in documentation](configuration_patchtst.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...tion"""  from typing import Optional, Union  from transformers.configuration_utils import PreTrainedConfig from ...

[View in documentation](configuration_patchtst.py_docs.md)

### `transformers.configuration_utils`

Occurrences: 1

Context: ...tion"""  from typing import Optional, Union  from transformers.configuration_utils import PreTrainedConfig from transformers.utils i...

[View in documentation](configuration_patchtst.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ....configuration_utils import PreTrainedConfig from transformers.utils import logging   logger = logging.get_logger(__na...

[View in documentation](configuration_patchtst.py_docs.md)

### `typing`

Occurrences: 1

Context: ...License. """PatchTST model configuration"""  from typing import Optional, Union  from transformers.configu...

[View in documentation](configuration_patchtst.py_docs.md)

### `unmasked_channel_indices`

Occurrences: 4

Context: ...nnels will have the same masking pattern.         unmasked_channel_indices (`list`, *optional*):             Indices of chan...

[View in documentation](configuration_patchtst.py_docs.md)

### `use_cls_token`

Occurrences: 4

Context: ... `"random"` and `"sincos"` are supported.         use_cls_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_patchtst.py_docs.md)

