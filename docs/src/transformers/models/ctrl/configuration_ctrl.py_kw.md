# Keywords: configuration_ctrl.py

**File**: `src/transformers/models/ctrl/configuration_ctrl.py`
**Keywords extracted**: 32

---

## Keyword Index

### `CTRLConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class CTRLConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_ctrl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 Salesforce and HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](configuration_ctrl.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_ctrl.py_docs.md)

### `SalesForce`

Occurrences: 1

Context: ...huggingface.co/Salesforce/ctrl) architecture from SalesForce.      Configuration objects inherit from [`PreTra...

[View in documentation](configuration_ctrl.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   "num_hidden_layers": "n_layer",     }      def __init__(         self,         vocab_size=246534,        ...

[View in documentation](configuration_ctrl.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "max_position_embeddings": "n_positio...

[View in documentation](configuration_ctrl.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...nse. """Salesforce CTRL configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_ctrl.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         embd_pdrop (`int`, *optional*, defaults to 0.1):            ...

[View in documentation](configuration_ctrl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class CTRLConfig(PreTrainedConfig):  ...

[View in documentation](configuration_ctrl.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...max_position_embeddings": "n_positions",         "hidden_size": "n_embd",         "num_attention_heads": "n_hea...

[View in documentation](configuration_ctrl.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... to use in the layer normalization layers         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_ctrl.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`CTRLModel`] or [`TFCTRLMod...

[View in documentation](configuration_ctrl.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...el.config     ```"""      model_type = "ctrl"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_ctrl.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_ctrl.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_ctrl.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ..."past_key_values"]     attribute_map = {         "max_position_embeddings": "n_positions",         "hidden_size": "n_embd",...

[View in documentation](configuration_ctrl.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "ctrl"     keys_to_ignore_at_inference = ["past...

[View in documentation](configuration_ctrl.py_docs.md)

### `n_embd`

Occurrences: 5

Context: ...just in case (e.g., 512 or 1024 or 2048).         n_embd (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_ctrl.py_docs.md)

### `n_head`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_ctrl.py_docs.md)

### `n_layer`

Occurrences: 5

Context: ...nsion of the feed forward networks (FFN).         n_layer (`int`, *optional*, defaults to 48):             ...

[View in documentation](configuration_ctrl.py_docs.md)

### `n_positions`

Occurrences: 5

Context: ...calling [`CTRLModel`] or [`TFCTRLModel`].         n_positions (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_ctrl.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...tions",         "hidden_size": "n_embd",         "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer...

[View in documentation](configuration_ctrl.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer",     }      def __init__(         sel...

[View in documentation](configuration_ctrl.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...type = "ctrl"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "max_position_emb...

[View in documentation](configuration_ctrl.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         resid_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_ctrl.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...els).       Examples:      ```python     >>> from transformers import CTRLConfig, CTRLModel      >>> # Initializ...

[View in documentation](configuration_ctrl.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         use...

[View in documentation](configuration_ctrl.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_ctrl.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 246534):         ...

[View in documentation](configuration_ctrl.py_docs.md)

