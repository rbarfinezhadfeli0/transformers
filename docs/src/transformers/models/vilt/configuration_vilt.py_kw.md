# Keywords: configuration_vilt.py

**File**: `src/transformers/models/vilt/configuration_vilt.py`
**Keywords extracted**: 39

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_vilt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_vilt.py_docs.md)

### `ViLTModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`ViLTModel`]. It is used to instantiate an ViLT     model ac...

[View in documentation](configuration_vilt.py_docs.md)

### `ViltConfig`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class ViltConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_vilt.py_docs.md)

### `ViltForImagesAndTextClassification`

Occurrences: 1

Context: ...a positive integer, will be             used by [`ViltForImagesAndTextClassification`] for defining the classifier head.      Example:...

[View in documentation](configuration_vilt.py_docs.md)

### `ViltModel`

Occurrences: 3

Context: ...esented by the `inputs_ids` passed when calling [`ViltModel`].         type_vocab_size (`int`, *optional*, de...

[View in documentation](configuration_vilt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "vilt"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_vilt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vilt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """VilT model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_vilt.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_vilt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ViltConfig(PreTrainedConfig):  ...

[View in documentation](configuration_vilt.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_vilt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vilt.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... that this model might ever be used with.         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_vilt.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_vilt.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_vilt.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be             represented by the `inputs_ids` passed when calling [`ViltModel`].         type_...

[View in documentation](configuration_vilt.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_vilt.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_vilt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_vilt.py_docs.md)

### `max_image_length`

Occurrences: 5

Context: ...d a bias to the queries, keys and values.         max_image_length (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_vilt.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...eddings of the text and image modalities.         max_position_embeddings (`int`, *optional*, defaults to 40):             ...

[View in documentation](configuration_vilt.py_docs.md)

### `modality_type_vocab_size`

Occurrences: 4

Context: ...s is used when encoding             text.         modality_type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_vilt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "vilt"      def __init__(         self,        ...

[View in documentation](configuration_vilt.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vilt.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_vilt.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vilt.py_docs.md)

### `num_images`

Occurrences: 4

Context: ...ll not be taken into             account.         num_images (`int`, *optional*, defaults to -1):             ...

[View in documentation](configuration_vilt.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_vilt.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...            The number of input channels.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vilt.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 1

Context: ...        self.num_images = num_images         self.tie_encoder_decoder = True   __all__ = ["ViltConfig"] ...

[View in documentation](configuration_vilt.py_docs.md)

### `tie_word_embeddings`

Occurrences: 3

Context: ...v_bias=True,         max_image_length=-1,         tie_word_embeddings=False,         num_images=-1,         **kwargs,  ...

[View in documentation](configuration_vilt.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`ViltModel`]. This is used ...

[View in documentation](configuration_vilt.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...r head.      Example:      ```python     >>> from transformers import ViLTModel, ViLTConfig      >>> # Initializ...

[View in documentation](configuration_vilt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_vilt.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...s_ids` passed when calling [`ViltModel`].         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_vilt.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_vilt.py_docs.md)

