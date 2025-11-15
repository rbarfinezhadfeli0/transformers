# Keywords: configuration_mimi.py

**File**: `src/transformers/models/mimi/configuration_mimi.py`
**Keywords extracted**: 72

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...2024 Meta Platforms, Inc. and affiliates, and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_mimi.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...ts to 1e-05):             The epsilon used by the LayerNorm normalization layers.         use_cache (`bool`, ...

[View in documentation](configuration_mimi.py_docs.md)

### `MimiConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class MimiConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mimi.py_docs.md)

### `MimiModel`

Occurrences: 3

Context: ...guration class to store the configuration of an [`MimiModel`]. It is used to instantiate a     Mimi model acc...

[View in documentation](configuration_mimi.py_docs.md)

### `MimiResnetBlock`

Occurrences: 1

Context: ...volutional layer as the 'skip' connection in the `MimiResnetBlock` block. If False,             an identity functio...

[View in documentation](configuration_mimi.py_docs.md)

### `Optional`

Occurrences: 39

Context: ... configuration"""  import math from typing import Optional  import numpy as np  from ...configuration_utils ...

[View in documentation](configuration_mimi.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...t numpy as np  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_mimi.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_mimi.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ntizers >= self.num_quantizers:             raise ValueError(                 f"The number of semantic quantiz...

[View in documentation](configuration_mimi.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "mimi"      def __init__(         self,         sampling_rate: Optional[in...

[View in documentation](configuration_mimi.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...operation done in the Transformer models.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_mimi.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ... If not specified, will default to `250`.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_mimi.py_docs.md)

### `audio_channels`

Occurrences: 4

Context: ...ers, yet kept for backward compatibility.         audio_channels (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_mimi.py_docs.md)

### `codebook_dim`

Occurrences: 5

Context: ...umber of discret codes in each codebooks.         codebook_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_mimi.py_docs.md)

### `codebook_size`

Occurrences: 4

Context: ...at all the trimming is done at the right.         codebook_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_mimi.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ping import Optional  import numpy as np  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_mimi.py_docs.md)

### `dilation_growth_rate`

Occurrences: 4

Context: ...     Kernel size for the residual layers.         dilation_growth_rate (`int`, *optional*, defaults to 2):             H...

[View in documentation](configuration_mimi.py_docs.md)

### `encodec_frame_rate`

Occurrences: 2

Context: ...l*, defaults to 512):             If `frame_rate!=encodec_frame_rate`, indicates the number of groups used in the upsa...

[View in documentation](configuration_mimi.py_docs.md)

### `frame_rate`

Occurrences: 8

Context: ...d be digitalized expressed in hertz (Hz).         frame_rate (`float`, *optional*):             Should be comp...

[View in documentation](configuration_mimi.py_docs.md)

### `frame_size`

Occurrences: 2

Context: ...return self.num_quantizers      @property     def frame_size(self) -> int:         # 1. we need each encoder c...

[View in documentation](configuration_mimi.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class MimiConfig(PreTrainedConfig):  ...

[View in documentation](configuration_mimi.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...it is not specified, will default to `8`.         head_dim (`int`, *optional*, defaults to `hidden_size // n...

[View in documentation](configuration_mimi.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...            The attention head dimension.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_mimi.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ... data. Either 1 for mono or 2 for stereo.         hidden_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_mimi.py_docs.md)

### `hop_length`

Occurrences: 2

Context: ...     def encodec_frame_rate(self) -> int:         hop_length = np.prod(self.upsampling_ratios)         return ...

[View in documentation](configuration_mimi.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...    allows sequence of up to 8000 tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_mimi.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... hidden layers in the Transformer models.         intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_mimi.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         use_streaming (`bool`, *optional*,...

[View in documentation](configuration_mimi.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...pecified, will defaults to `[8, 6, 5, 4]`         kernel_size (`int`, *optional*, defaults to 7):             K...

[View in documentation](configuration_mimi.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_mimi.py_docs.md)

### `last_kernel_size`

Occurrences: 4

Context: ... Kernel size for the initial convolution.         last_kernel_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](configuration_mimi.py_docs.md)

### `layer_scale_initial_scale`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         layer_scale_initial_scale (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_mimi.py_docs.md)

### `len_kernel_sizes`

Occurrences: 2

Context: ... range(self.num_residual_layers):                 len_kernel_sizes = len(self.residual_kernel_size) if isinstance(se...

[View in documentation](configuration_mimi.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class M...

[View in documentation](configuration_mimi.py_docs.md)

### `math`

Occurrences: 3

Context: ...e License. """Mimi model configuration"""  import math from typing import Optional  import numpy as np  ...

[View in documentation](configuration_mimi.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 8000):           ...

[View in documentation](configuration_mimi.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "mimi"      def __init__(         self,        ...

[View in documentation](configuration_mimi.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_mimi.py_docs.md)

### `norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_mimi.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...    Dimension of the MLP representations.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_mimi.py_docs.md)

### `num_codebooks`

Occurrences: 1

Context: ...ampling_rate / hop_length)      @property     def num_codebooks(self) -> int:         # alias to num_quantizers  ...

[View in documentation](configuration_mimi.py_docs.md)

### `num_filters`

Occurrences: 4

Context: ...   Intermediate representation dimension.         num_filters (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_mimi.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...operation to go from one rate to another.         num_hidden_layers (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_mimi.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_mimi.py_docs.md)

### `num_quantizers`

Occurrences: 9

Context: ...tors. If not defined, uses `hidden_size`.         num_quantizers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_mimi.py_docs.md)

### `num_residual_layers`

Occurrences: 5

Context: ...f first `MimiConv1d` down sampling layer.         num_residual_layers (`int`,  *optional*, defaults to 1):             ...

[View in documentation](configuration_mimi.py_docs.md)

### `num_semantic_quantizers`

Occurrences: 6

Context: ...n the residual vector quantization space.         num_semantic_quantizers (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_mimi.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...  import math from typing import Optional  import numpy as np  from ...configuration_utils import PreTrai...

[View in documentation](configuration_mimi.py_docs.md)

### `other`

Occurrences: 2

Context: ...tional*):             Should be computed from the other parameters, yet kept for backward compatibility. ...

[View in documentation](configuration_mimi.py_docs.md)

### `pad_mode`

Occurrences: 4

Context: ... Whether to use fully causal convolution.         pad_mode (`str`, *optional*, defaults to `"constant"`):   ...

[View in documentation](configuration_mimi.py_docs.md)

### `residual_kernel_size`

Occurrences: 6

Context: ...rnel size for the last convolution layer.         residual_kernel_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](configuration_mimi.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_mimi.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...n a subsequent call to the encode method.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_mimi.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...ntion_bias = attention_bias         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_mimi.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_mimi.py_docs.md)

### `sampling_rate`

Occurrences: 6

Context: ...Config`] for more information.      Args:         sampling_rate (`int`, *optional*, defaults to 24000):          ...

[View in documentation](configuration_mimi.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         sliding_window (`int`, *optional*, defaults to 250):            ...

[View in documentation](configuration_mimi.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_mimi.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...tention.     Example:      ```python     >>> from transformers import MimiModel, MimiConfig      >>> # Initializ...

[View in documentation](configuration_mimi.py_docs.md)

### `trim_right_ratio`

Occurrences: 4

Context: ...uced dimensionality in residual branches.         trim_right_ratio (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_mimi.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         nor...

[View in documentation](configuration_mimi.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """Mimi model configuration"""  import math from typing import Optional  import numpy as np  from ...conf...

[View in documentation](configuration_mimi.py_docs.md)

### `upsample_groups`

Occurrences: 4

Context: ...zer. Must be lower than `num_quantizers`.         upsample_groups (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_mimi.py_docs.md)

### `upsampling_ratios`

Occurrences: 7

Context: ...):             Number of residual layers.         upsampling_ratios (`Sequence[int]`, *optional*):             Kernel...

[View in documentation](configuration_mimi.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ed by the LayerNorm normalization layers.         use_cache (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mimi.py_docs.md)

### `use_causal_conv`

Occurrences: 5

Context: ...to increase the dilation with each layer.         use_causal_conv (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_mimi.py_docs.md)

### `use_conv_shortcut`

Occurrences: 5

Context: ...channels, or codebooks, in the quantizer.         use_conv_shortcut (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mimi.py_docs.md)

### `use_streaming`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         use_streaming (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mimi.py_docs.md)

### `vector_quantization_hidden_dimension`

Occurrences: 4

Context: ...ed, giving a generic residual connection.         vector_quantization_hidden_dimension (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_mimi.py_docs.md)

