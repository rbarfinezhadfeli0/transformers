# Keywords: configuration_gpt_bigcode.py

**File**: `src/transformers/models/gpt_bigcode/configuration_gpt_bigcode.py`
**Keywords extracted**: 43

---

## Keyword Index

### `BigCode`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The BigCode team and HuggingFace Inc. team. # # Licensed unde...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `GPTBigCodeConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class GPTBigCodeConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...oding=utf-8 # Copyright 2023 The BigCode team and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   "num_hidden_layers": "n_layer",     }      def __init__(         self,         vocab_size=50257,         ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ers. `None` will set it to 4 times n_embd         activation_function (`str`, *optional*, defaults to `"gelu_pytorch_ta...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `attention_type`

Occurrences: 1

Context: ...o scale the attention softmax in float32.         attention_type (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `attn_pdrop`

Occurrences: 4

Context: ...    The dropout ratio for the embeddings.         attn_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "n_embd",         "max...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `bos_token_id`

Occurrences: 5

Context: ...ttn_weights=True,         use_cache=True,         bos_token_id=50256,         eos_token_id=50256,         attent...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """GPTBigCode configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `embd_pdrop`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         embd_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...e_cache=True,         bos_token_id=50256,         eos_token_id=50256,         attention_softmax_in_fp32=True,   ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...ed in the list `["relu", "silu", "gelu", "tanh", "gelu_new",             "gelu_pytorch_tanh"]`.         resi...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 3

Context: ...vation_function (`str`, *optional*, defaults to `"gelu_pytorch_tanh"`):             Activation function, to be select...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class GPTBigCodeConfig(PreTrainedConf...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `gpt_bigcode`

Occurrences: 3

Context: ...ilar configuration to that of the GPTBigCode     [gpt_bigcode](https://huggingface.co/gpt_bigcode) architecture...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...      Scale attention weights by dividing by sqrt(hidden_size)..         use_cache (`bool`, *optional*, default...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...to use in the layer normalization layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`GPTBigCodeModel`].        ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...ig     ```"""      model_type = "gpt_bigcode"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...     The dropout ratio for the attention.         layer_norm_epsilon (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...map = {         "hidden_size": "n_embd",         "max_position_embeddings": "n_positions",         "num_attention_heads": "...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "gpt_bigcode"     keys_to_ignore_at_inference =...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `multi_query`

Occurrences: 4

Context: ...    scale_attention_softmax_in_fp32=True,         multi_query=True,         **kwargs,     ):         self.vocab...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `n_embd`

Occurrences: 6

Context: ...just in case (e.g., 512 or 1024 or 2048).         n_embd (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `n_head`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         n_head (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `n_inner`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         n_inner (`int`, *optional*, defaults to None):           ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `n_layer`

Occurrences: 5

Context: ...lity of the embeddings and hidden states.         n_layer (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `n_positions`

Occurrences: 5

Context: ... passed when calling [`GPTBigCodeModel`].         n_positions (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...max_position_embeddings": "n_positions",         "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...        "num_attention_heads": "n_head",         "num_hidden_layers": "n_layer",     }      def __init__(         sel...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...      self.multi_query = multi_query         self.num_key_value_heads = 1 if multi_query else n_head          self.bos_...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..."gpt_bigcode"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "hidden_size": "n...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ..._new",             "gelu_pytorch_tanh"]`.         resid_pdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `scale_attn_weights`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         scale_attn_weights (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...False`).     Example:      ```python     >>> from transformers import GPTBigCodeConfig, GPTBigCodeModel      >>>...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sca...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...eights by dividing by sqrt(hidden_size)..         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 50257):          ...

[View in documentation](configuration_gpt_bigcode.py_docs.md)

