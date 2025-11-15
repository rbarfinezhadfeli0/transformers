# Keywords: configuration_imagegpt.py

**File**: `src/transformers/models/imagegpt/configuration_imagegpt.py`
**Keywords extracted**: 39

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_imagegpt.py_docs.md)

### `ImageGPTConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class ImageGPTConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_imagegpt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_imagegpt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   "num_hidden_layers": "n_layer",     }      def __init__(         self,         vocab_size=512 + 1,  # add...

[View in documentation](configuration_imagegpt.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ers. `None` will set it to 4 times n_embd         activation_function (`str`, *optional*, defaults to `"quick_gelu"`): ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `attn_pdrop`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         attn_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "n_embd",         "max...

[View in documentation](configuration_imagegpt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...nse. """OpenAI ImageGPT configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_imagegpt.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         embd_pdrop (`int`, *optional*, defaults to 0.1):            ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class ImageGPTConfig(PreTrainedConfig...

[View in documentation](configuration_imagegpt.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...      Scale attention weights by dividing by sqrt(hidden_size)..         use_cache (`bool`, *optional*, default...

[View in documentation](configuration_imagegpt.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...to use in the layer normalization layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`ImageGPTModel`] or [`TFIma...

[View in documentation](configuration_imagegpt.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "imagegpt"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `layer_idx`

Occurrences: 1

Context: ...r to additionally scale attention weights by `1 / layer_idx + 1`.         reorder_and_upcast_attn (`bool`, *o...

[View in documentation](configuration_imagegpt.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...     The dropout ratio for the attention.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class I...

[View in documentation](configuration_imagegpt.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...map = {         "hidden_size": "n_embd",         "max_position_embeddings": "n_positions",         "num_attention_heads": "...

[View in documentation](configuration_imagegpt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "imagegpt"     keys_to_ignore_at_inference = ["...

[View in documentation](configuration_imagegpt.py_docs.md)

### `n_embd`

Occurrences: 6

Context: ...just in case (e.g., 512 or 1024 or 2048).         n_embd (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `n_head`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_imagegpt.py_docs.md)

### `n_inner`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         n_inner (`int`, *optional*, defaults to None):           ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `n_layer`

Occurrences: 5

Context: ...lity of the embeddings and hidden states.         n_layer (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `n_positions`

Occurrences: 5

Context: ...[`ImageGPTModel`] or [`TFImageGPTModel`].         n_positions (`int`, *optional*, defaults to 32*32):          ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...max_position_embeddings": "n_positions",         "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer...

[View in documentation](configuration_imagegpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer",     }      def __init__(         sel...

[View in documentation](configuration_imagegpt.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ... = "imagegpt"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "n...

[View in documentation](configuration_imagegpt.py_docs.md)

### `quick_gelu`

Occurrences: 3

Context: ...vation_function (`str`, *optional*, defaults to `"quick_gelu"`):             Activation function (can be one o...

[View in documentation](configuration_imagegpt.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 4

Context: ...attention weights by `1 / layer_idx + 1`.         reorder_and_upcast_attn (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...y).             Defaults to "quick_gelu".         resid_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 4

Context: ...lues attentions (not used by all models).         scale_attn_by_inverse_layer_idx (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `scale_attn_weights`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         scale_attn_weights (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `tie_word_embeddings`

Occurrences: 5

Context: ...ttn_weights=True,         use_cache=True,         tie_word_embeddings=False,         scale_attn_by_inverse_layer_idx=Fa...

[View in documentation](configuration_imagegpt.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...be one of the activation functions defined in src/transformers/activations.py).             Defaults to "quick_g...

[View in documentation](configuration_imagegpt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sca...

[View in documentation](configuration_imagegpt.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...eights by dividing by sqrt(hidden_size)..         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_imagegpt.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_imagegpt.py_docs.md)

