# Keywords: configuration_gpt2.py

**File**: `src/transformers/models/gpt2/configuration_gpt2.py`
**Keywords extracted**: 47

---

## Keyword Index

### `GPT2Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class GPT2Config(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_gpt2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2018 The OpenAI Team Authors and HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](configuration_gpt2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_gpt2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   "num_hidden_layers": "n_layer",     }      def __init__(         self,         vocab_size=50257,         ...

[View in documentation](configuration_gpt2.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ers. `None` will set it to 4 times n_embd         activation_function (`str`, *optional*, defaults to `"gelu_new"`):   ...

[View in documentation](configuration_gpt2.py_docs.md)

### `attn_pdrop`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         attn_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_gpt2.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "n_embd",         "max...

[View in documentation](configuration_gpt2.py_docs.md)

### `bos_token_id`

Occurrences: 6

Context: ...lues attentions (not used by all models).         bos_token_id (`int`, *optional*, defaults to 50256):          ...

[View in documentation](configuration_gpt2.py_docs.md)

### `cls_index`

Occurrences: 3

Context: ...summary_type (`string`, *optional*, defaults to `"cls_index"`):             Argument used when doing sequence...

[View in documentation](configuration_gpt2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...icense. """OpenAI GPT-2 configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_gpt2.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         embd_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_gpt2.py_docs.md)

### `eos_token_id`

Occurrences: 6

Context: ...ning of sentence token in the vocabulary.         eos_token_id (`int`, *optional*, defaults to 50256):          ...

[View in documentation](configuration_gpt2.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...vation_function (`str`, *optional*, defaults to `"gelu_new"`):             Activation function, to be select...

[View in documentation](configuration_gpt2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class GPT2Config(PreTrainedConfig):  ...

[View in documentation](configuration_gpt2.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...utputs should have `config.num_labels` or `config.hidden_size` classes.         summary_first_dropout (`float`,...

[View in documentation](configuration_gpt2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...to use in the layer normalization layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_gpt2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`GPT2Model`] or [`TFGPT2Mod...

[View in documentation](configuration_gpt2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...el.config     ```"""      model_type = "gpt2"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_gpt2.py_docs.md)

### `layer_idx`

Occurrences: 1

Context: ...r to additionally scale attention weights by `1 / layer_idx + 1`.         reorder_and_upcast_attn (`bool`, *o...

[View in documentation](configuration_gpt2.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...     The dropout ratio for the attention.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_gpt2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_gpt2.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...map = {         "hidden_size": "n_embd",         "max_position_embeddings": "n_positions",         "num_attention_heads": "...

[View in documentation](configuration_gpt2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "gpt2"     keys_to_ignore_at_inference = ["past...

[View in documentation](configuration_gpt2.py_docs.md)

### `n_embd`

Occurrences: 6

Context: ...just in case (e.g., 512 or 1024 or 2048).         n_embd (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_gpt2.py_docs.md)

### `n_head`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_gpt2.py_docs.md)

### `n_inner`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         n_inner (`int`, *optional*):             Dimensionality o...

[View in documentation](configuration_gpt2.py_docs.md)

### `n_layer`

Occurrences: 5

Context: ...lity of the embeddings and hidden states.         n_layer (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_gpt2.py_docs.md)

### `n_positions`

Occurrences: 5

Context: ...calling [`GPT2Model`] or [`TFGPT2Model`].         n_positions (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_gpt2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...max_position_embeddings": "n_positions",         "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer...

[View in documentation](configuration_gpt2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer",     }      def __init__(         sel...

[View in documentation](configuration_gpt2.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...hether the projection outputs should have `config.num_labels` or `config.hidden_size` classes.         summary...

[View in documentation](configuration_gpt2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...type = "gpt2"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "n...

[View in documentation](configuration_gpt2.py_docs.md)

### `reorder_and_upcast_attn`

Occurrences: 4

Context: ...attention weights by `1 / layer_idx + 1`.         reorder_and_upcast_attn (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_gpt2.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...u", "silu", "gelu", "tanh", "gelu_new"]`.         resid_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_gpt2.py_docs.md)

### `scale_attn_by_inverse_layer_idx`

Occurrences: 4

Context: ... end of sentence token in the vocabulary.         scale_attn_by_inverse_layer_idx (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_gpt2.py_docs.md)

### `scale_attn_weights`

Occurrences: 4

Context: ...used after the projection and activation.         scale_attn_weights (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt2.py_docs.md)

### `summary_activation`

Occurrences: 4

Context: ...a projection after the vector extraction.         summary_activation (`str`, *optional*):             Argument used wh...

[View in documentation](configuration_gpt2.py_docs.md)

### `summary_first_dropout`

Occurrences: 4

Context: ..._labels` or `config.hidden_size` classes.         summary_first_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_gpt2.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 4

Context: ...other value will result in no activation.         summary_proj_to_labels (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt2.py_docs.md)

### `summary_type`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         summary_type (`string`, *optional*, defaults to `"cls_index"`)...

[View in documentation](configuration_gpt2.py_docs.md)

### `summary_use_proj`

Occurrences: 4

Context: ...mplemented now, use multi-head attention.         summary_use_proj (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...cision.      Example:      ```python     >>> from transformers import GPT2Config, GPT2Model      >>> # Initializ...

[View in documentation](configuration_gpt2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sum...

[View in documentation](configuration_gpt2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...eights by dividing by sqrt(hidden_size)..         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50257):          ...

[View in documentation](configuration_gpt2.py_docs.md)

