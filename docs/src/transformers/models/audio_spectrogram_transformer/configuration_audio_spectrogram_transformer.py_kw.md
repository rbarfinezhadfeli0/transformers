# Keywords: configuration_audio_spectrogram_transformer.py

**File**: `src/transformers/models/audio_spectrogram_transformer/configuration_audio_spectrogram_transformer.py`
**Keywords extracted**: 32

---

## Keyword Index

### `ASTConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class ASTConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 Google AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...ng import Any  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...l_type = "audio-spectrogram-transformer"      def __init__(         self,         hidden_size=768,         n...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `_get_non_default_generation_parameters`

Occurrences: 1

Context: ...is function prevents this from happening.     def _get_non_default_generation_parameters(self) -> dict[str, Any]:         return {}   __al...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...configuration"""  from typing import Any  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `frequency_stride`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         frequency_stride (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ...same name triggers checks regarding the config -> generation_config     # generative parameters deprecation cycle, ov...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ASTConfig(PreTrainedConfig):   ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class A...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...to use when patchifying the spectrograms.         max_length (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "audio-spectrogram-transformer"      def __init...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `num_mel_bins`

Occurrences: 4

Context: ...  Temporal dimension of the spectrograms.         num_mel_bins (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `time_stride`

Occurrences: 4

Context: ...to use when patchifying the spectrograms.         time_stride (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... bins).      Example:      ```python     >>> from transformers import ASTConfig, ASTModel      >>> # Initializin...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...am Transformer (AST) model configuration"""  from typing import Any  from ...configuration_utils import Pr...

[View in documentation](configuration_audio_spectrogram_transformer.py_docs.md)

