# Keywords: configuration_codegen.py

**File**: `src/transformers/models/codegen/configuration_codegen.py`
**Keywords extracted**: 39

---

## Keyword Index

### `CodeGen`

Occurrences: 5

Context: ...rmissions and # limitations under the License. """CodeGen model configuration"""  from ...configuration_uti...

[View in documentation](configuration_codegen.py_docs.md)

### `CodeGenConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class CodeGenConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_codegen.py_docs.md)

### `CodeGenModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`CodeGenModel`]. It is used to instantiate a     CodeGen model ...

[View in documentation](configuration_codegen.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ight 2022 Salesforce authors, The EleutherAI, and HuggingFace Teams. All rights reserved. # # Licensed under th...

[View in documentation](configuration_codegen.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_codegen.py_docs.md)

### `__init__`

Occurrences: 3

Context: ...          This attribute is used in `CodeGenModel.__init__` without any real effect.         n_embd (`int`, ...

[View in documentation](configuration_codegen.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ers. `None` will set it to 4 times n_embd         activation_function (`str`, *optional*, defaults to `"gelu_new"`):   ...

[View in documentation](configuration_codegen.py_docs.md)

### `attn_pdrop`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         attn_pdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_codegen.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...config     ```"""      model_type = "codegen"     attribute_map = {         "max_position_embeddings": "n_positio...

[View in documentation](configuration_codegen.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...lues attentions (not used by all models).         bos_token_id (`int`, *optional*, defaults to 50256):          ...

[View in documentation](configuration_codegen.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...cense. """CodeGen model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_codegen.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         embd_pdrop (`int`, *optional*, defaults to 0.0):            ...

[View in documentation](configuration_codegen.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...            Beginning of stream token id.         eos_token_id (`int`, *optional*, defaults to 50256):          ...

[View in documentation](configuration_codegen.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...vation_function (`str`, *optional*, defaults to `"gelu_new"`):             Activation function, to be select...

[View in documentation](configuration_codegen.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class CodeGenConfig(PreTrainedConfig)...

[View in documentation](configuration_codegen.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...max_position_embeddings": "n_positions",         "hidden_size": "n_embd",         "num_attention_heads": "n_hea...

[View in documentation](configuration_codegen.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...to use in the layer normalization layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_codegen.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`CodeGenModel`].         n_...

[View in documentation](configuration_codegen.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...     The dropout ratio for the attention.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_codegen.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](configuration_codegen.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...l_type = "codegen"     attribute_map = {         "max_position_embeddings": "n_positions",         "hidden_size": "n_embd",...

[View in documentation](configuration_codegen.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "codegen"     attribute_map = {         "max_po...

[View in documentation](configuration_codegen.py_docs.md)

### `n_ctx`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         n_ctx (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_codegen.py_docs.md)

### `n_embd`

Occurrences: 6

Context: ...nModel.__init__` without any real effect.         n_embd (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_codegen.py_docs.md)

### `n_head`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_codegen.py_docs.md)

### `n_inner`

Occurrences: 4

Context: ... Rotary Position Embedding is applied to.         n_inner (`int`, *optional*):             Dimensionality o...

[View in documentation](configuration_codegen.py_docs.md)

### `n_layer`

Occurrences: 5

Context: ...lity of the embeddings and hidden states.         n_layer (`int`, *optional*, defaults to 28):             ...

[View in documentation](configuration_codegen.py_docs.md)

### `n_positions`

Occurrences: 5

Context: ...ds` passed when calling [`CodeGenModel`].         n_positions (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_codegen.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...tions",         "hidden_size": "n_embd",         "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer...

[View in documentation](configuration_codegen.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer",     }      def __init__(         sel...

[View in documentation](configuration_codegen.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...u", "silu", "gelu", "tanh", "gelu_new"]`.         resid_pdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_codegen.py_docs.md)

### `rotary_dim`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         rotary_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_codegen.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...256):             End of stream token id.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_codegen.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... layer.      Example:      ```python     >>> from transformers import CodeGenConfig, CodeGenModel      >>> # Ini...

[View in documentation](configuration_codegen.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         use...

[View in documentation](configuration_codegen.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_codegen.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 50400):          ...

[View in documentation](configuration_codegen.py_docs.md)

