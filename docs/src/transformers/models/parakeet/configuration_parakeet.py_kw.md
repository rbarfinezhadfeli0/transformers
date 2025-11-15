# Keywords: configuration_parakeet.py

**File**: `src/transformers/models/parakeet/configuration_parakeet.py`
**Keywords extracted**: 55

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_parakeet.py_docs.md)

### `LlamaAttention`

Occurrences: 1

Context: ...self.num_key_value_heads = num_attention_heads  # LlamaAttention compatibility         self.intermediate_size = in...

[View in documentation](configuration_parakeet.py_docs.md)

### `NVIDIA`

Occurrences: 2

Context: ...is based on the ParakeetEncoder architecture from NVIDIA NeMo. You can find more details     and pre-train...

[View in documentation](configuration_parakeet.py_docs.md)

### `NeMo`

Occurrences: 2

Context: ...d on the ParakeetEncoder architecture from NVIDIA NeMo. You can find more details     and pre-trained mo...

[View in documentation](configuration_parakeet.py_docs.md)

### `ParakeetCTCConfig`

Occurrences: 6

Context: ...elf.initializer_range = initializer_range   class ParakeetCTCConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_parakeet.py_docs.md)

### `ParakeetEncoder`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`ParakeetEncoder`]. It is used to instantiate a     `ParakeetEncod...

[View in documentation](configuration_parakeet.py_docs.md)

### `ParakeetEncoderConfig`

Occurrences: 10

Context: ...g   logger = logging.get_logger(__name__)   class ParakeetEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_parakeet.py_docs.md)

### `ParakeetEncoderModel`

Occurrences: 2

Context: ...   ```python         >>> from transformers import ParakeetEncoderModel, ParakeetEncoderConfig          >>> # Initializin...

[View in documentation](configuration_parakeet.py_docs.md)

### `ParakeetForCTC`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`ParakeetForCTC`]. It is used to instantiate a     Parakeet CTC m...

[View in documentation](configuration_parakeet.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ... import Union  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_parakeet.py_docs.md)

### `Union`

Occurrences: 3

Context: ...akeet model configuration."""  from typing import Union  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_parakeet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...conv_kernel_size - 1) % 2 != 0:             raise ValueError(f"conv_kernel_size must be odd, got {conv_kernel_...

[View in documentation](configuration_parakeet.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         hidden_size=1024,         ...

[View in documentation](configuration_parakeet.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...pout ratio for the layers in the encoder.         activation_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_parakeet.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...ion or string) in the encoder and pooler.         attention_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_parakeet.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...vations inside the fully connected layer.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_parakeet.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...figuration."""  from typing import Union  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_parakeet.py_docs.md)

### `conv_kernel_size`

Occurrences: 7

Context: ...ns of the conformer's convolution module.         conv_kernel_size (`int`, *optional*, defaults to 9):             T...

[View in documentation](configuration_parakeet.py_docs.md)

### `convolution_bias`

Occurrences: 4

Context: ...ther to use bias in the attention layers.         convolution_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_parakeet.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 4

Context: ...        Vocabulary size of the model.             ctc_loss_reduction (`str`, *optional*, defaults to `"mean"`):       ...

[View in documentation](configuration_parakeet.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 4

Context: ...      instance of [`ParakeetForCTC`].             ctc_zero_infinity (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_parakeet.py_docs.md)

### `dropout_positions`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         dropout_positions (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_parakeet.py_docs.md)

### `encoder_config`

Occurrences: 14

Context: ...               of [`ParakeetForCTC`].             encoder_config (`Union[dict, ParakeetEncoderConfig]`, *optional*...

[View in documentation](configuration_parakeet.py_docs.md)

### `from_encoder_config`

Occurrences: 1

Context: ...    **kwargs,         )      @classmethod     def from_encoder_config(cls, encoder_config: ParakeetEncoderConfig, **kwa...

[View in documentation](configuration_parakeet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ParakeetEncoderConfig(PreTraine...

[View in documentation](configuration_parakeet.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_parakeet.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_parakeet.py_docs.md)

### `initializer_range`

Occurrences: 6

Context: ...   Whether to scale the input embeddings.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_parakeet.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_parakeet.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...     """      model_type = "parakeet_encoder"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_parakeet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_parakeet.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...e dropout ratio for the attention layers.         max_position_embeddings (`int`, *optional*, defaults to 5000):           ...

[View in documentation](configuration_parakeet.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...ngface.co/nvidia/parakeet-ctc-1.1b).     """      model_type = "parakeet_encoder"     keys_to_ignore_at_infere...

[View in documentation](configuration_parakeet.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_parakeet.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...sion of the layers and the hidden states.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_parakeet.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...ttention_heads = num_attention_heads         self.num_key_value_heads = num_attention_heads  # LlamaAttention compatibi...

[View in documentation](configuration_parakeet.py_docs.md)

### `num_mel_bins`

Occurrences: 4

Context: ...ls in the subsampling convolution layers.         num_mel_bins (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_parakeet.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ... object or dictionary of the encoder.             pad_token_id (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_parakeet.py_docs.md)

### `parakeet`

Occurrences: 5

Context: ...ore details     and pre-trained models at [nvidia/parakeet-ctc-1.1b](https://huggingface.co/nvidia/parakeet-...

[View in documentation](configuration_parakeet.py_docs.md)

### `parakeet_ctc`

Occurrences: 1

Context: ...ia/parakeet-ctc-1.1b).     """      model_type = "parakeet_ctc"     sub_configs = {"encoder_config": ParakeetEnc...

[View in documentation](configuration_parakeet.py_docs.md)

### `parakeet_encoder`

Occurrences: 1

Context: ...ia/parakeet-ctc-1.1b).     """      model_type = "parakeet_encoder"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_parakeet.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...keet_encoder"     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         hidden...

[View in documentation](configuration_parakeet.py_docs.md)

### `scale_input`

Occurrences: 4

Context: ... that this model might ever be used with.         scale_input (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_parakeet.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...1b).     """      model_type = "parakeet_ctc"     sub_configs = {"encoder_config": ParakeetEncoderConfig}      ...

[View in documentation](configuration_parakeet.py_docs.md)

### `subsampling_conv_channels`

Occurrences: 4

Context: ...y which the input sequence is subsampled.         subsampling_conv_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_parakeet.py_docs.md)

### `subsampling_conv_kernel_size`

Occurrences: 4

Context: ... 80):             Number of mel features.         subsampling_conv_kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_parakeet.py_docs.md)

### `subsampling_conv_stride`

Occurrences: 4

Context: ...ze of the subsampling convolution layers.         subsampling_conv_stride (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_parakeet.py_docs.md)

### `subsampling_factor`

Occurrences: 4

Context: ...onvolution layers in the Conformer block.         subsampling_factor (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_parakeet.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...         return cls(encoder_config=encoder_config.to_dict(), **kwargs)   __all__ = ["ParakeetCTCConfig", "P...

[View in documentation](configuration_parakeet.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...      Example:         ```python         >>> from transformers import ParakeetEncoderModel, ParakeetEncoderConfi...

[View in documentation](configuration_parakeet.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](configuration_parakeet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. """Parakeet model configuration."""  from typing import Union  from ...configuration_utils import ...

[View in documentation](configuration_parakeet.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...ig`] for more information.      Args:             vocab_size (`int`, *optional*, defaults to 1025):           ...

[View in documentation](configuration_parakeet.py_docs.md)

