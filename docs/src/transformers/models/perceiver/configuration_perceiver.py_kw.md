# Keywords: configuration_perceiver.py

**File**: `src/transformers/models/perceiver/configuration_perceiver.py`
**Keywords extracted**: 43

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright Deepmind and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_perceiver.py_docs.md)

### `PerceiverConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PerceiverConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_perceiver.py_docs.md)

### `PerceiverForImageClassificationLearned`

Occurrences: 1

Context: ...    Size of the images after preprocessing, for [`PerceiverForImageClassificationLearned`].         train_size (`list[int]`, *optional*, d...

[View in documentation](configuration_perceiver.py_docs.md)

### `PerceiverModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`PerceiverModel`]. It is used to instantiate an     Perceiver mod...

[View in documentation](configuration_perceiver.py_docs.md)

### `PerceiverTextPreprocessor`

Occurrences: 1

Context: ... of the inputs. Should only be provided in case [*PerceiverTextPreprocessor*] is used or no             preprocessor is provi...

[View in documentation](configuration_perceiver.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_perceiver.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    ```"""      model_type = "perceiver"      def __init__(         self,         num_latents=256,         d...

[View in documentation](configuration_perceiver.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_perceiver.py_docs.md)

### `audio_samples_per_frame`

Occurrences: 4

Context: ...ed for the multimodal autoencoding model.         audio_samples_per_frame (`int`, *optional*, defaults to 1920):           ...

[View in documentation](configuration_perceiver.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...16, 224, 224]`):             Shape of the output (batch_size, num_frames, height, width) for the video decoder...

[View in documentation](configuration_perceiver.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...nse. """Perceiver model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_perceiver.py_docs.md)

### `cross_attention_shape_for_attention`

Occurrences: 4

Context: ...imension of the queries if not specified.         cross_attention_shape_for_attention (`str`, *optional*, defaults to `"kv"`):         ...

[View in documentation](configuration_perceiver.py_docs.md)

### `cross_attention_widening_factor`

Occurrences: 4

Context: ...tention layer of the Transformer encoder.         cross_attention_widening_factor (`int`, *optional*, defaults to 1):             D...

[View in documentation](configuration_perceiver.py_docs.md)

### `d_latents`

Occurrences: 4

Context: ... 256):             The number of latents.         d_latents (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_perceiver.py_docs.md)

### `d_model`

Occurrences: 4

Context: ...      Dimension of the latent embeddings.         d_model (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_perceiver.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         attention_probs_dropout_...

[View in documentation](configuration_perceiver.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class PerceiverConfig(PreTrainedConfi...

[View in documentation](configuration_perceiver.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ention layers of the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_perceiver.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         image_size (`int`, *optional*, defaults to 56):             ...

[View in documentation](configuration_perceiver.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_perceiver.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_perceiver.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_perceiver.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...e for the masked language modeling model.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_perceiver.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "perceiver"      def __init__(         self,   ...

[View in documentation](configuration_perceiver.py_docs.md)

### `num_blocks`

Occurrences: 4

Context: ... no             preprocessor is provided.         num_blocks (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_perceiver.py_docs.md)

### `num_cross_attention_heads`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_cross_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_perceiver.py_docs.md)

### `num_frames`

Occurrences: 5

Context: ...of the images for the optical flow model.         num_frames (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_perceiver.py_docs.md)

### `num_latents`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_latents (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_perceiver.py_docs.md)

### `num_self_attends_per_block`

Occurrences: 4

Context: ...ber of blocks in the Transformer encoder.         num_self_attends_per_block (`int`, *optional*, defaults to 26):             ...

[View in documentation](configuration_perceiver.py_docs.md)

### `num_self_attention_heads`

Occurrences: 4

Context: ...umber of self-attention layers per block.         num_self_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_perceiver.py_docs.md)

### `output_num_channels`

Occurrences: 4

Context: ...del. This excludes the channel dimension.         output_num_channels (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_perceiver.py_docs.md)

### `output_shape`

Occurrences: 4

Context: ...io for the multimodal autoencoding model.         output_shape (`list[int]`, *optional*, defaults to `[1, 16, 22...

[View in documentation](configuration_perceiver.py_docs.md)

### `qk_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         qk_channels (`int`, *optional*):             Dimension to pro...

[View in documentation](configuration_perceiver.py_docs.md)

### `samples_per_patch`

Occurrences: 4

Context: ...me for the multimodal autoencoding model.         samples_per_patch (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_perceiver.py_docs.md)

### `self_attention_widening_factor`

Occurrences: 4

Context: ...the cross-attention layer of the encoder.         self_attention_widening_factor (`int`, *optional*, defaults to 1):             D...

[View in documentation](configuration_perceiver.py_docs.md)

### `train_size`

Occurrences: 4

Context: ...PerceiverForImageClassificationLearned`].         train_size (`list[int]`, *optional*, defaults to `[368, 496]...

[View in documentation](configuration_perceiver.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ecoder.      Example:      ```python     >>> from transformers import PerceiverModel, PerceiverConfig      >>> #...

[View in documentation](configuration_perceiver.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_perceiver.py_docs.md)

### `use_query_residual`

Occurrences: 4

Context: ...n used by the layer normalization layers.         use_query_residual (`float`, *optional*, defaults to `True`):       ...

[View in documentation](configuration_perceiver.py_docs.md)

### `v_channels`

Occurrences: 4

Context: ...imension of the queries if not specified.         v_channels (`int`, *optional*):             Dimension to pro...

[View in documentation](configuration_perceiver.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...the cross-attention layer of the encoder.         vocab_size (`int`, *optional*, defaults to 262):            ...

[View in documentation](configuration_perceiver.py_docs.md)

