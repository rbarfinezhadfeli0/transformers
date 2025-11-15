# Keywords: configuration_encodec.py

**File**: `src/transformers/models/encodec/configuration_encodec.py`
**Keywords extracted**: 48

---

## Keyword Index

### `Demucs`

Occurrences: 1

Context: ...Reduced dimensionality in residual branches (from Demucs v3).         num_lstm_layers (`int`, *optional*, ...

[View in documentation](configuration_encodec.py_docs.md)

### `EnCodec`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """EnCodec model configuration"""  import math from typing i...

[View in documentation](configuration_encodec.py_docs.md)

### `EncodecConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class EncodecConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_encodec.py_docs.md)

### `EncodecModel`

Occurrences: 3

Context: ...guration class to store the configuration of an [`EncodecModel`]. It is used to instantiate a     Encodec model ...

[View in documentation](configuration_encodec.py_docs.md)

### `EncodecResnetBlock`

Occurrences: 1

Context: ...volutional layer as the 'skip' connection in the `EncodecResnetBlock` block. If False,             an identity functio...

[View in documentation](configuration_encodec.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...2023 Meta Platforms, Inc. and affiliates, and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_encodec.py_docs.md)

### `Optional`

Occurrences: 3

Context: ... configuration"""  import math from typing import Optional  import numpy as np  from ...configuration_utils ...

[View in documentation](configuration_encodec.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...t numpy as np  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_encodec.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ight_norm", "time_group_norm"]:             raise ValueError(                 f'self.norm_type must be one of ...

[View in documentation](configuration_encodec.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...g     ```"""      model_type = "encodec"      def __init__(         self,         target_bandwidths=[1.5, 3....

[View in documentation](configuration_encodec.py_docs.md)

### `audio_channels`

Occurrences: 4

Context: ...d be digitalized expressed in hertz (Hz).         audio_channels (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_encodec.py_docs.md)

### `chunk_length`

Occurrences: 3

Context: ...      formulae : `int((1.0 - self.overlap) * self.chunk_length)`.         hidden_size (`int`, *optional*, defaul...

[View in documentation](configuration_encodec.py_docs.md)

### `chunk_length_s`

Occurrences: 10

Context: ...he audio shall be normalized when passed.         chunk_length_s (`float`, *optional*):             If defined the...

[View in documentation](configuration_encodec.py_docs.md)

### `chunk_stride`

Occurrences: 2

Context: ...ap between each chunk. It is used to compute the `chunk_stride` using the following             formulae : `int(...

[View in documentation](configuration_encodec.py_docs.md)

### `codebook_dim`

Occurrences: 5

Context: ...mber of discret codes that make up VQVAE.         codebook_dim (`int`, *optional*):             Dimension of the...

[View in documentation](configuration_encodec.py_docs.md)

### `codebook_nbits`

Occurrences: 2

Context: ...d(self.upsampling_ratios))      @property     def codebook_nbits(self) -> int:         return math.ceil(math.log2(...

[View in documentation](configuration_encodec.py_docs.md)

### `codebook_size`

Occurrences: 5

Context: ...at all the trimming is done at the right.         codebook_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_encodec.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ping import Optional  import numpy as np  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_encodec.py_docs.md)

### `dilation_growth_rate`

Occurrences: 4

Context: ...     Kernel size for the residual layers.         dilation_growth_rate (`int`, *optional*, defaults to 2):             H...

[View in documentation](configuration_encodec.py_docs.md)

### `frame_rate`

Occurrences: 2

Context: ....log2(self.codebook_size))      @property     def frame_rate(self) -> int:         return math.ceil(self.sampl...

[View in documentation](configuration_encodec.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class EncodecConfig(PreTrainedConfig)...

[View in documentation](configuration_encodec.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ....0 - self.overlap) * self.chunk_length)`.         hidden_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_encodec.py_docs.md)

### `hop_length`

Occurrences: 2

Context: ...lap) * self.chunk_length))      @property     def hop_length(self) -> int:         return int(np.prod(self.ups...

[View in documentation](configuration_encodec.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...e in `["weight_norm", "time_group_norm"]`         kernel_size (`int`, *optional*, defaults to 7):             K...

[View in documentation](configuration_encodec.py_docs.md)

### `last_kernel_size`

Occurrences: 4

Context: ... Kernel size for the initial convolution.         last_kernel_size (`int`, *optional*, defaults to 7):             K...

[View in documentation](configuration_encodec.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class E...

[View in documentation](configuration_encodec.py_docs.md)

### `math`

Occurrences: 4

Context: ...icense. """EnCodec model configuration"""  import math from typing import Optional  import numpy as np  ...

[View in documentation](configuration_encodec.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "encodec"      def __init__(         self,     ...

[View in documentation](configuration_encodec.py_docs.md)

### `norm_type`

Occurrences: 7

Context: ...d here that must match the decoder order.         norm_type (`str`, *optional*, defaults to `"weight_norm"`):...

[View in documentation](configuration_encodec.py_docs.md)

### `num_filters`

Occurrences: 4

Context: ...   Intermediate representation dimension.         num_filters (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_encodec.py_docs.md)

### `num_lstm_layers`

Occurrences: 4

Context: ...ty in residual branches (from Demucs v3).         num_lstm_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_encodec.py_docs.md)

### `num_quantizers`

Occurrences: 1

Context: ...ng_rate / self.hop_length)      @property     def num_quantizers(self) -> int:         return int(1000 * self.targ...

[View in documentation](configuration_encodec.py_docs.md)

### `num_residual_layers`

Occurrences: 4

Context: ...irst `EncodecConv1d` down sampling layer.         num_residual_layers (`int`,  *optional*, defaults to 1):             ...

[View in documentation](configuration_encodec.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...  import math from typing import Optional  import numpy as np  from ...configuration_utils import PreTrai...

[View in documentation](configuration_encodec.py_docs.md)

### `pad_mode`

Occurrences: 4

Context: ... Whether to use fully causal convolution.         pad_mode (`str`, *optional*, defaults to `"reflect"`):    ...

[View in documentation](configuration_encodec.py_docs.md)

### `residual_kernel_size`

Occurrences: 4

Context: ...rnel size for the last convolution layer.         residual_kernel_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](configuration_encodec.py_docs.md)

### `sampling_rate`

Occurrences: 6

Context: ...ndwidths the model can encode audio with.         sampling_rate (`int`, *optional*, defaults to 24000):          ...

[View in documentation](configuration_encodec.py_docs.md)

### `target_bandwidths`

Occurrences: 5

Context: ...Config`] for more information.      Args:         target_bandwidths (`list[float]`, *optional*, defaults to `[1.5, 3....

[View in documentation](configuration_encodec.py_docs.md)

### `time_group_norm`

Occurrences: 3

Context: ...malization method. Should be in `["weight_norm", "time_group_norm"]`         kernel_size (`int`, *optional*, defaul...

[View in documentation](configuration_encodec.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ection.      Example:      ```python     >>> from transformers import EncodecModel, EncodecConfig      >>> # Ini...

[View in documentation](configuration_encodec.py_docs.md)

### `trim_right_ratio`

Occurrences: 4

Context: ...of LSTM layers at the end of the encoder.         trim_right_ratio (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_encodec.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."EnCodec model configuration"""  import math from typing import Optional  import numpy as np  from ...conf...

[View in documentation](configuration_encodec.py_docs.md)

### `upsampling_ratios`

Occurrences: 5

Context: ...):             Number of residual layers.         upsampling_ratios (`Sequence[int]` , *optional*, defaults to `[8, 5...

[View in documentation](configuration_encodec.py_docs.md)

### `use_causal_conv`

Occurrences: 5

Context: ...to increase the dilation with each layer.         use_causal_conv (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_encodec.py_docs.md)

### `use_conv_shortcut`

Occurrences: 4

Context: ...tors. If not defined, uses `hidden_size`.         use_conv_shortcut (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_encodec.py_docs.md)

### `weight_norm`

Occurrences: 5

Context: ...      norm_type (`str`, *optional*, defaults to `"weight_norm"`):             Normalization method. Should be i...

[View in documentation](configuration_encodec.py_docs.md)

