# Keywords: configuration_openai.py

**File**: `src/transformers/models/openai/configuration_openai.py`
**Keywords extracted**: 37

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2018 The OpenAI Team Authors and HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](configuration_openai.py_docs.md)

### `OpenAIGPTConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class OpenAIGPTConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_openai.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_openai.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   "num_hidden_layers": "n_layer",     }      def __init__(         self,         vocab_size=40478,         ...

[View in documentation](configuration_openai.py_docs.md)

### `attn_pdrop`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         attn_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_openai.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...fig     ```"""      model_type = "openai-gpt"     attribute_map = {         "max_position_embeddings": "n_positio...

[View in documentation](configuration_openai.py_docs.md)

### `cls_index`

Occurrences: 3

Context: ...   summary_type (`str`, *optional*, defaults to `"cls_index"`):             Argument used when doing sequence...

[View in documentation](configuration_openai.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """OpenAI GPT configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_openai.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         embd_pdrop (`int`, *optional*, defaults to 0.1):            ...

[View in documentation](configuration_openai.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         resid_pdrop (`float`, *o...

[View in documentation](configuration_openai.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class OpenAIGPTConfig(PreTrainedConfi...

[View in documentation](configuration_openai.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...utputs should have `config.num_labels` or `config.hidden_size` classes.         summary_first_dropout (`float`,...

[View in documentation](configuration_openai.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... to use in the layer normalization layers         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_openai.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`OpenAIGPTModel`] or [`TFOp...

[View in documentation](configuration_openai.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...     The dropout ratio for the attention.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_openai.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class O...

[View in documentation](configuration_openai.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...ype = "openai-gpt"     attribute_map = {         "max_position_embeddings": "n_positions",         "hidden_size": "n_embd",...

[View in documentation](configuration_openai.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "openai-gpt"     attribute_map = {         "max...

[View in documentation](configuration_openai.py_docs.md)

### `n_embd`

Occurrences: 5

Context: ...just in case (e.g., 512 or 1024 or 2048).         n_embd (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_openai.py_docs.md)

### `n_head`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_openai.py_docs.md)

### `n_layer`

Occurrences: 5

Context: ...lity of the embeddings and hidden states.         n_layer (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_openai.py_docs.md)

### `n_positions`

Occurrences: 5

Context: ...OpenAIGPTModel`] or [`TFOpenAIGPTModel`].         n_positions (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_openai.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...tions",         "hidden_size": "n_embd",         "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer...

[View in documentation](configuration_openai.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer",     }      def __init__(         sel...

[View in documentation](configuration_openai.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...hether the projection outputs should have `config.num_labels` or `config.hidden_size` classes.         summary...

[View in documentation](configuration_openai.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         resid_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_openai.py_docs.md)

### `summary_activation`

Occurrences: 4

Context: ...a projection after the vector extraction.         summary_activation (`str`, *optional*):             Argument used wh...

[View in documentation](configuration_openai.py_docs.md)

### `summary_first_dropout`

Occurrences: 4

Context: ..._labels` or `config.hidden_size` classes.         summary_first_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_openai.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 4

Context: ...other value will result in no activation.         summary_proj_to_labels (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_openai.py_docs.md)

### `summary_type`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         summary_type (`str`, *optional*, defaults to `"cls_index"`):  ...

[View in documentation](configuration_openai.py_docs.md)

### `summary_use_proj`

Occurrences: 4

Context: ...mplemented now, use multi-head attention.         summary_use_proj (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_openai.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...tion.       Examples:      ```python     >>> from transformers import OpenAIGPTConfig, OpenAIGPTModel      >>> #...

[View in documentation](configuration_openai.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sum...

[View in documentation](configuration_openai.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 40478):          ...

[View in documentation](configuration_openai.py_docs.md)

