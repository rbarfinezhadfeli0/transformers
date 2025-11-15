# Keywords: configuration_videomae.py

**File**: `src/transformers/models/videomae/configuration_videomae.py`
**Keywords extracted**: 34

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_videomae.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_videomae.py_docs.md)

### `VideoMAEConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class VideoMAEConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_videomae.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...     ```"""      model_type = "videomae"      def __init__(         self,         image_size=224,         pa...

[View in documentation](configuration_videomae.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_videomae.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """VideoMAE model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_videomae.py_docs.md)

### `decoder_hidden_size`

Occurrences: 4

Context: ... for each attention layer in the decoder.         decoder_hidden_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_videomae.py_docs.md)

### `decoder_intermediate_size`

Occurrences: 4

Context: ...  Number of hidden layers in the decoder.         decoder_intermediate_size (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_videomae.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 4

Context: ...he final hidden state of the [CLS] token.         decoder_num_attention_heads (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_videomae.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 4

Context: ...           Dimensionality of the decoder.         decoder_num_hidden_layers (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_videomae.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_videomae.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class VideoMAEConfig(PreTrainedConfig...

[View in documentation](configuration_videomae.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_videomae.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_videomae.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...o 2):             The number of tubelets.         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_videomae.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_videomae.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_videomae.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_videomae.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_videomae.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_videomae.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "videomae"      def __init__(         self,    ...

[View in documentation](configuration_videomae.py_docs.md)

### `norm_pix_loss`

Occurrences: 4

Context: ...i.e., feed-forward) layer in the decoder.         norm_pix_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_videomae.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_videomae.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_videomae.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...            The number of input channels.         num_frames (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_videomae.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_videomae.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_videomae.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...n used by the layer normalization layers.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_videomae.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...pixels.      Example:      ```python     >>> from transformers import VideoMAEConfig, VideoMAEModel      >>> # I...

[View in documentation](configuration_videomae.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_videomae.py_docs.md)

### `tubelet_size`

Occurrences: 4

Context: ...      The number of frames in each video.         tubelet_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_videomae.py_docs.md)

### `use_mean_pooling`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         use_mean_pooling (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_videomae.py_docs.md)

