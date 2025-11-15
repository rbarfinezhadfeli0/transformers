# Keywords: configuration_tvlt.py

**File**: `src/transformers/models/deprecated/tvlt/configuration_tvlt.py`
**Keywords extracted**: 47

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 MURGe-Lab and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_tvlt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_tvlt.py_docs.md)

### `TvltConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class TvltConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_tvlt.py_docs.md)

### `TvltModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`TvltModel`]. It is used to instantiate a TVLT     model acc...

[View in documentation](configuration_tvlt.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...("frame-level", "patch_level"):             raise ValueError(                 "audio_mask_type must be one of ...

[View in documentation](configuration_tvlt.py_docs.md)

### `ZinengTang`

Occurrences: 4

Context: ... a similar configuration to that of the TVLT     [ZinengTang/tvlt-base](https://huggingface.co/ZinengTang/tvlt...

[View in documentation](configuration_tvlt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "tvlt"      def __init__(         self,         image_size=224,         sp...

[View in documentation](configuration_tvlt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_tvlt.py_docs.md)

### `audio_mask_ratio`

Occurrences: 4

Context: ...):             Image patch masking ratio.         audio_mask_ratio (`float`, *optional*, defaults to 0.15):         ...

[View in documentation](configuration_tvlt.py_docs.md)

### `audio_mask_type`

Occurrences: 7

Context: ...):             Audio patch masking ratio.         audio_mask_type (`str`, *optional*, defaults to `"frame-level"`):...

[View in documentation](configuration_tvlt.py_docs.md)

### `audio_patch_size`

Occurrences: 4

Context: ...he size (resolution) of each image patch.         audio_patch_size (`list[int]`, *optional*, defaults to `[16, 16]`)...

[View in documentation](configuration_tvlt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...License. """TVLT model configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_tvlt.py_docs.md)

### `decoder_hidden_size`

Occurrences: 4

Context: ... for each attention layer in the decoder.         decoder_hidden_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_tvlt.py_docs.md)

### `decoder_intermediate_size`

Occurrences: 4

Context: ...  Number of hidden layers in the decoder.         decoder_intermediate_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_tvlt.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 4

Context: ...he final hidden state of the [CLS] token.         decoder_num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_tvlt.py_docs.md)

### `decoder_num_hidden_layers`

Occurrences: 4

Context: ...           Dimensionality of the decoder.         decoder_num_hidden_layers (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_tvlt.py_docs.md)

### `frame_level`

Occurrences: 1

Context: ...type must be one of two acceptable strategies - {'frame_level', 'patch-level') "                 f"got {audio_m...

[View in documentation](configuration_tvlt.py_docs.md)

### `frequency_length`

Occurrences: 4

Context: ...he time length of each audio spectrogram.         frequency_length (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_tvlt.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_tvlt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class TvltConfig(PreTrainedConfig):  ...

[View in documentation](configuration_tvlt.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_tvlt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_tvlt.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...imum number of frames for an input video.         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_tvlt.py_docs.md)

### `image_patch_size`

Occurrences: 4

Context: ...he frequency length of audio spectrogram.         image_patch_size (`list[int]`, *optional*, defaults to `[16, 16]`)...

[View in documentation](configuration_tvlt.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_tvlt.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_tvlt.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_tvlt.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_tvlt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class T...

[View in documentation](configuration_tvlt.py_docs.md)

### `loss_type`

Occurrences: 4

Context: ...masked auto-encoder (MAE) in pretraining.         loss_type (`str`, *optional*, defaults to `"classification"...

[View in documentation](configuration_tvlt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "tvlt"      def __init__(         self,        ...

[View in documentation](configuration_tvlt.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_tvlt.py_docs.md)

### `num_audio_channels`

Occurrences: 4

Context: ...      The number of input image channels.         num_audio_channels (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_tvlt.py_docs.md)

### `num_frames`

Occurrences: 4

Context: ...      The number of input audio channels.         num_frames (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_tvlt.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_tvlt.py_docs.md)

### `num_image_channels`

Occurrences: 4

Context: ...he size (resolution) of each audio patch.         num_image_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_tvlt.py_docs.md)

### `patch_level`

Occurrences: 1

Context: ...       if audio_mask_type not in ("frame-level", "patch_level"):             raise ValueError(                 ...

[View in documentation](configuration_tvlt.py_docs.md)

### `pixel_mask_ratio`

Occurrences: 4

Context: ...i.e., feed-forward) layer in the decoder.         pixel_mask_ratio (`float`, *optional*, defaults to 0.75):         ...

[View in documentation](configuration_tvlt.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...n used by the layer normalization layers.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_tvlt.py_docs.md)

### `spectrogram_length`

Occurrences: 4

Context: ...     The size (resolution) of each image.         spectrogram_length (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_tvlt.py_docs.md)

### `task_mae`

Occurrences: 4

Context: ...ision audio matching task in pretraining.         task_mae (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_tvlt.py_docs.md)

### `task_matching`

Occurrences: 4

Context: ... between "frame-level" and "patch-level".         task_matching (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_tvlt.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...cation.      Example:      ```python     >>> from transformers import TvltConfig, TvltModel      >>> # # Initial...

[View in documentation](configuration_tvlt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_tvlt.py_docs.md)

### `use_mean_pooling`

Occurrences: 4

Context: ...d a bias to the queries, keys and values.         use_mean_pooling (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_tvlt.py_docs.md)

