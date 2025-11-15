# Keywords: configuration_dac.py

**File**: `src/transformers/models/dac/configuration_dac.py`
**Keywords extracted**: 28

---

## Keyword Index

### `DacConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class DacConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_dac.py_docs.md)

### `DacModel`

Occurrences: 3

Context: ...guration class to store the configuration of an [`DacModel`]. It is used to instantiate a     Dac model acco...

[View in documentation](configuration_dac.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Descript and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_dac.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...t numpy as np  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_dac.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...onfig     ```"""      model_type = "dac"      def __init__(         self,         encoder_hidden_size=64,   ...

[View in documentation](configuration_dac.py_docs.md)

### `codebook_dim`

Occurrences: 4

Context: ...umber of discrete codes in each codebook.         codebook_dim (`int`, *optional*, defaults to 8):             D...

[View in documentation](configuration_dac.py_docs.md)

### `codebook_loss_weight`

Occurrences: 4

Context: ...ent loss term in the VQVAE loss function.         codebook_loss_weight (float, *optional*, defaults to 1.0):            ...

[View in documentation](configuration_dac.py_docs.md)

### `codebook_size`

Occurrences: 4

Context: ...        Number of codebooks in the VQVAE.         codebook_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_dac.py_docs.md)

### `commitment_loss_weight`

Occurrences: 4

Context: ...hether to apply dropout to the quantizer.         commitment_loss_weight (float, *optional*, defaults to 0.25):           ...

[View in documentation](configuration_dac.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...tion"""  import math  import numpy as np  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_dac.py_docs.md)

### `decoder_hidden_size`

Occurrences: 4

Context: ...erse order for upsampling in the decoder.         decoder_hidden_size (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_dac.py_docs.md)

### `downsampling_ratios`

Occurrences: 7

Context: ...representation dimension for the encoder.         downsampling_ratios (`list[int]`, *optional*, defaults to `[2, 4, 8, ...

[View in documentation](configuration_dac.py_docs.md)

### `encoder_hidden_size`

Occurrences: 6

Context: ...Config`] for more information.      Args:         encoder_hidden_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_dac.py_docs.md)

### `frame_rate`

Occurrences: 1

Context: ...super().__init__(**kwargs)      @property     def frame_rate(self) -> int:         hop_length = np.prod(self.u...

[View in documentation](configuration_dac.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class DacConfig(PreTrainedConfig):   ...

[View in documentation](configuration_dac.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ... self.sampling_rate = sampling_rate          self.hidden_size = encoder_hidden_size * (2 ** len(downsampling_ra...

[View in documentation](configuration_dac.py_docs.md)

### `hop_length`

Occurrences: 3

Context: ...e * (2 ** len(downsampling_ratios))          self.hop_length = int(np.prod(downsampling_ratios))         self....

[View in documentation](configuration_dac.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class D...

[View in documentation](configuration_dac.py_docs.md)

### `math`

Occurrences: 2

Context: ...he License. """Dac model configuration"""  import math  import numpy as np  from ...configuration_utils ...

[View in documentation](configuration_dac.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "dac"      def __init__(         self,         ...

[View in documentation](configuration_dac.py_docs.md)

### `n_codebooks`

Occurrences: 4

Context: ...representation dimension for the decoder.         n_codebooks (`int`, *optional*, defaults to 9):             N...

[View in documentation](configuration_dac.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...""Dac model configuration"""  import math  import numpy as np  from ...configuration_utils import PreTrai...

[View in documentation](configuration_dac.py_docs.md)

### `quantizer_dropout`

Occurrences: 4

Context: ... not defined, uses `encoder_hidden_size`.         quantizer_dropout (`bool`, *optional*, defaults to 0):             ...

[View in documentation](configuration_dac.py_docs.md)

### `sampling_rate`

Occurrences: 5

Context: ...ook loss term in the VQVAE loss function.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](configuration_dac.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...tz (Hz).     Example:      ```python     >>> from transformers import DacModel, DacConfig      >>> # Initializin...

[View in documentation](configuration_dac.py_docs.md)

### `upsampling_ratios`

Occurrences: 2

Context: ...er_hidden_size = decoder_hidden_size         self.upsampling_ratios = downsampling_ratios[::-1]         self.n_codebo...

[View in documentation](configuration_dac.py_docs.md)

