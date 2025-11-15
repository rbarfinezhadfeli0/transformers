# Keywords: configuration_xcodec.py

**File**: `src/transformers/models/xcodec/configuration_xcodec.py`
**Keywords extracted**: 46

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...ion  import numpy as np  from transformers import AutoConfig, DacConfig, HubertConfig, WavLMConfig  from ...co...

[View in documentation](configuration_xcodec.py_docs.md)

### `DacConfig`

Occurrences: 8

Context: ...numpy as np  from transformers import AutoConfig, DacConfig, HubertConfig, WavLMConfig  from ...configuration...

[View in documentation](configuration_xcodec.py_docs.md)

### `HubertConfig`

Occurrences: 9

Context: ...  from transformers import AutoConfig, DacConfig, HubertConfig, WavLMConfig  from ...configuration_utils import ...

[View in documentation](configuration_xcodec.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_xcodec.py_docs.md)

### `Optional`

Occurrences: 5

Context: ... configuration"""  import math from typing import Optional, Union  import numpy as np  from transformers imp...

[View in documentation](configuration_xcodec.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ..., WavLMConfig  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_xcodec.py_docs.md)

### `ResidualUnit`

Occurrences: 1

Context: ...faults to 3):             Kernel size inside each ResidualUnit in semantic blocks.         codebook_size (`int`,...

[View in documentation](configuration_xcodec.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...stic_model_config         else:             raise ValueError(                 f"acoustic_model_config must be ...

[View in documentation](configuration_xcodec.py_docs.md)

### `XcodecConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class XcodecConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_xcodec.py_docs.md)

### `XcodecModel`

Occurrences: 3

Context: ...guration class to store the configuration of an [`XcodecModel`]. It is used to instantiate a     Xcodec model a...

[View in documentation](configuration_xcodec.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...emantic_model_config": AutoConfig,     }      def __init__(         self,         target_bandwidths: Optiona...

[View in documentation](configuration_xcodec.py_docs.md)

### `acoustic_model_config`

Occurrences: 16

Context: ...rmal initializer for all weight matrices.         acoustic_model_config (`Union[Dict, DacConfig]`, *optional*):          ...

[View in documentation](configuration_xcodec.py_docs.md)

### `block_dilations`

Occurrences: 4

Context: ... Strides for each semantic encoder block.         block_dilations (`List[int]`, *optional*, defaults to `[1, 1]`): ...

[View in documentation](configuration_xcodec.py_docs.md)

### `channel_ratios`

Occurrences: 4

Context: ...ize for the initial semantic convolution.         channel_ratios (`List[float]`, *optional*, defaults to `[1, 1]`)...

[View in documentation](configuration_xcodec.py_docs.md)

### `codebook_dim`

Occurrences: 6

Context: ...es in each residual quantizer's codebook.         codebook_dim (`int`, *optional*):             Dimensionality o...

[View in documentation](configuration_xcodec.py_docs.md)

### `codebook_nbits`

Occurrences: 2

Context: ...nfig.downsampling_ratios))      @property     def codebook_nbits(self) -> int:         return math.ceil(math.log2(...

[View in documentation](configuration_xcodec.py_docs.md)

### `codebook_size`

Occurrences: 5

Context: ...ide each ResidualUnit in semantic blocks.         codebook_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_xcodec.py_docs.md)

### `config`

Occurrences: 3

Context: ...model configuration     >>> configuration = model.config     ```"""      model_type = "xcodec"      sub_co...

[View in documentation](configuration_xcodec.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ig, DacConfig, HubertConfig, WavLMConfig  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_xcodec.py_docs.md)

### `decoder_hidden_size`

Occurrences: 1

Context: ...downsampling_ratios=[8, 5, 4, 2],                 decoder_hidden_size=1024,                 upsampling_ratios=[8, 5, 4,...

[View in documentation](configuration_xcodec.py_docs.md)

### `downsampling_ratios`

Occurrences: 2

Context: ...ntional by Xcodec but we keep it)                 downsampling_ratios=[8, 5, 4, 2],                 decoder_hidden_size...

[View in documentation](configuration_xcodec.py_docs.md)

### `encoder_hidden_size`

Occurrences: 1

Context: ...coustic_model_config = DacConfig(                 encoder_hidden_size=64,                 # NOTE: original DAC uses [2,...

[View in documentation](configuration_xcodec.py_docs.md)

### `frame_rate`

Occurrences: 2

Context: ...super().__init__(**kwargs)      @property     def frame_rate(self) -> int:         return math.ceil(self.sampl...

[View in documentation](configuration_xcodec.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...          self.semantic_model_config = AutoConfig.from_pretrained(semantic_model_config["_name_or_path"])          ...

[View in documentation](configuration_xcodec.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class XcodecConfig(PreTrainedConfig):...

[View in documentation](configuration_xcodec.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...  upsampling_ratios=[8, 5, 4, 2],                 hidden_size=256,             )         elif isinstance(acoust...

[View in documentation](configuration_xcodec.py_docs.md)

### `hop_length`

Occurrences: 2

Context: ...         return math.ceil(self.sample_rate / self.hop_length)      @property     def semantic_hidden_size(self...

[View in documentation](configuration_xcodec.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...den size of acoustic and semantic models.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_xcodec.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...orm should be digitalized, in hertz (Hz).         kernel_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](configuration_xcodec.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class X...

[View in documentation](configuration_xcodec.py_docs.md)

### `math`

Occurrences: 4

Context: ...License. """Xcodec model configuration"""  import math from typing import Optional, Union  import numpy ...

[View in documentation](configuration_xcodec.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "xcodec"      sub_configs = {         "acoustic...

[View in documentation](configuration_xcodec.py_docs.md)

### `num_quantizers`

Occurrences: 1

Context: ...c_model_config.hidden_size      @property     def num_quantizers(self) -> int:         return int(1000 * self.targ...

[View in documentation](configuration_xcodec.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...t math from typing import Optional, Union  import numpy as np  from transformers import AutoConfig, DacCo...

[View in documentation](configuration_xcodec.py_docs.md)

### `sample_rate`

Occurrences: 5

Context: ...in kbps) the model can encode audio with.         sample_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](configuration_xcodec.py_docs.md)

### `scratch`

Occurrences: 1

Context: ...   # assume HubertConfig as probably created from scratch                 logger.warning(                  ...

[View in documentation](configuration_xcodec.py_docs.md)

### `semantic_hidden_size`

Occurrences: 1

Context: ...le_rate / self.hop_length)      @property     def semantic_hidden_size(self) -> int:         return self.semantic_model_...

[View in documentation](configuration_xcodec.py_docs.md)

### `semantic_model_config`

Occurrences: 20

Context: ...nfiguration for the acoustic (DAC) model.         semantic_model_config (`Union[Dict, HubertConfig, WavLMConfig]`, *optio...

[View in documentation](configuration_xcodec.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...config     ```"""      model_type = "xcodec"      sub_configs = {         "acoustic_model_config": DacConfig,  ...

[View in documentation](configuration_xcodec.py_docs.md)

### `target_bandwidths`

Occurrences: 7

Context: ...Config`] for more information.      Args:         target_bandwidths (`List[float]`, *optional*, defaults to `[0.5, 1,...

[View in documentation](configuration_xcodec.py_docs.md)

### `transformers`

Occurrences: 2

Context: ... import Optional, Union  import numpy as np  from transformers import AutoConfig, DacConfig, HubertConfig, WavLM...

[View in documentation](configuration_xcodec.py_docs.md)

### `typing`

Occurrences: 1

Context: ...""Xcodec model configuration"""  import math from typing import Optional, Union  import numpy as np  from ...

[View in documentation](configuration_xcodec.py_docs.md)

### `unit_kernel_size`

Occurrences: 4

Context: ...or the residual units in semantic blocks.         unit_kernel_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](configuration_xcodec.py_docs.md)

### `upsampling_ratios`

Occurrences: 2

Context: ..., 8, 8] `downsampling ratios`, namely reverse of `upsampling_ratios`                 # (not sure if intentional by Xc...

[View in documentation](configuration_xcodec.py_docs.md)

