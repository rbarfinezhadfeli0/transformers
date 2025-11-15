# Keywords: configuration_layoutlmv3.py

**File**: `src/transformers/models/layoutlmv3/configuration_layoutlmv3.py`
**Keywords extracted**: 42

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `LayoutLMv3Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class LayoutLMv3Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   ```"""      model_type = "layoutlmv3"      def __init__(         self,         vocab_size=50265,         ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...er_norm_eps=1e-5,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         max_2d_positio...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...    The size (resolution) of the patches.         classifier_dropout (`float`, *optional*):             The dropout ra...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """LayoutLMv3 model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `coordinate_size`

Occurrences: 4

Context: ...         large just in case (e.g., 1024).         coordinate_size (`int`, *optional*, defaults to `128`):          ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         max_2d_position_embeddings=1024,      ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class LayoutLMv3Config(PreTrainedConf...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 4

Context: ...nsion of the width and height embeddings.         has_relative_attention_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `has_spatial_attention_bias`

Occurrences: 4

Context: ...ion bins in the self-attention mechanism.         has_spatial_attention_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... passed when calling [`LayoutLMv3Model`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... passed when calling [`LayoutLMv3Model`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `input_size`

Occurrences: 4

Context: ...  Whether or not to add patch embeddings.         input_size (`int`, *optional*, defaults to `224`):          ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`LayoutLMv3Model`].        ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class L...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `max_rel_pos`

Occurrences: 4

Context: ... be used in the self-attention mechanism.         max_rel_pos (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "layoutlmv3"      def __init__(         self,  ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of the images.         num_channels (`int`, *optional*, defaults to `3`):            ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ..._range=0.02,         layer_norm_eps=1e-5,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...    The number of channels of the images.         patch_size (`int`, *optional*, defaults to `16`)            ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `rel_pos_bins`

Occurrences: 4

Context: ...ion bias in the self-attention mechanism.         rel_pos_bins (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `shape_size`

Occurrences: 4

Context: ...  Dimension of the coordinate embeddings.         shape_size (`int`, *optional*, defaults to `128`):          ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `text_embed`

Occurrences: 3

Context: ...         has_spatial_attention_bias=True,         text_embed=True,         visual_embed=True,         input_si...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`LayoutLMv3Model`].        ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...n head.      Example:      ```python     >>> from transformers import LayoutLMv3Config, LayoutLMv3Model      >>>...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `visual_embed`

Occurrences: 4

Context: ...ion bias in the self-attention mechanism.         visual_embed (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 50265):          ...

[View in documentation](configuration_layoutlmv3.py_docs.md)

