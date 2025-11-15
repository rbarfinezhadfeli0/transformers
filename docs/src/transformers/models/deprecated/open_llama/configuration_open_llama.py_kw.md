# Keywords: configuration_open_llama.py

**File**: `src/transformers/models/deprecated/open_llama/configuration_open_llama.py`
**Keywords extracted**: 44

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2023 EleutherAI and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](configuration_open_llama.py_docs.md)

### `OpenLlamaConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class OpenLlamaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_open_llama.py_docs.md)

### `OpenLlamaModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`OpenLlamaModel`]. It is used to instantiate an     Open-Llama mo...

[View in documentation](configuration_open_llama.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_open_llama.py_docs.md)

### `RopeParameters`

Occurrences: 1

Context: ...of the RoPE embeddings.         rope_parameters (`RopeParameters`, *optional*):             Dictionary containing ...

[View in documentation](configuration_open_llama.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...len(self.rope_parameters) != 2:             raise ValueError(                 f"`rope_parameters` must be a di...

[View in documentation](configuration_open_llama.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   ```"""      model_type = "open-llama"      def __init__(         self,         vocab_size=100000,        ...

[View in documentation](configuration_open_llama.py_docs.md)

### `_rope_parameters_validation`

Occurrences: 2

Context: ...rs = rope_scaling or rope_parameters         self._rope_parameters_validation()          super().__init__(             pad_toke...

[View in documentation](configuration_open_llama.py_docs.md)

### `attention_dropout_prob`

Occurrences: 3

Context: ...on=True,         hidden_dropout_prob=0.1,         attention_dropout_prob=0.1,         use_stable_embedding=True,         s...

[View in documentation](configuration_open_llama.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...  use_cache=True,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         tie_word_embed...

[View in documentation](configuration_open_llama.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e. """Open-Llama model configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_open_llama.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         tie_word_embeddings=False,         use...

[View in documentation](configuration_open_llama.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   class OpenLlamaConfig(PreTrainedConfi...

[View in documentation](configuration_open_llama.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_open_llama.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...     use_memory_efficient_attention=True,         hidden_dropout_prob=0.1,         attention_dropout_prob=0.1,         ...

[View in documentation](configuration_open_llama.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...s` passed when calling [`OpenLlamaModel`]         hidden_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_open_llama.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_open_llama.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`OpenLlamaModel`]         h...

[View in documentation](configuration_open_llama.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... Dimension of the hidden representations.         intermediate_size (`int`, *optional*, defaults to 11008):          ...

[View in documentation](configuration_open_llama.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings(`bool`, *optio...

[View in documentation](configuration_open_llama.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   class O...

[View in documentation](configuration_open_llama.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_open_llama.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "open-llama"      def __init__(         self,  ...

[View in documentation](configuration_open_llama.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_open_llama.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_open_llama.py_docs.md)

### `open_llama`

Occurrences: 2

Context: ...nLlamaConfig      >>> # Initializing a Open-Llama open_llama-7b style configuration     >>> configuration = Op...

[View in documentation](configuration_open_llama.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ms_norm_eps=1e-6,         use_cache=True,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2...

[View in documentation](configuration_open_llama.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_open_llama.py_docs.md)

### `rope_parameters`

Occurrences: 15

Context: ...  The base period of the RoPE embeddings.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_open_llama.py_docs.md)

### `rope_parameters_factor`

Occurrences: 5

Context: ... = self.rope_parameters.get("type", None)         rope_parameters_factor = self.rope_parameters.get("factor", None)       ...

[View in documentation](configuration_open_llama.py_docs.md)

### `rope_parameters_type`

Occurrences: 4

Context: ...got {self.rope_parameters}"             )         rope_parameters_type = self.rope_parameters.get("type", None)         ...

[View in documentation](configuration_open_llama.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...elf.rope_theta = rope_theta         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_open_llama.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_theta (`float`, *optional*, defaults to 10000.0):      ...

[View in documentation](configuration_open_llama.py_docs.md)

### `shared_input_output_embedding`

Occurrences: 3

Context: ...b=0.1,         use_stable_embedding=True,         shared_input_output_embedding=True,         rope_theta=10000.0,         rope_pa...

[View in documentation](configuration_open_llama.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings(`bool`, *optional*, defaults to `False`):        ...

[View in documentation](configuration_open_llama.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...s`.          Example:      ```python     >>> from transformers import OpenLlamaModel, OpenLlamaConfig      >>> #...

[View in documentation](configuration_open_llama.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](configuration_open_llama.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_open_llama.py_docs.md)

### `use_memorry_efficient_attention`

Occurrences: 1

Context: ...ry_efficient_attention = kwargs.pop(             "use_memorry_efficient_attention", use_memory_efficient_attention         )       ...

[View in documentation](configuration_open_llama.py_docs.md)

### `use_memory_efficient_attention`

Occurrences: 3

Context: ..._id=2,         tie_word_embeddings=False,         use_memory_efficient_attention=True,         hidden_dropout_prob=0.1,         at...

[View in documentation](configuration_open_llama.py_docs.md)

### `use_stable_embedding`

Occurrences: 3

Context: ...=0.1,         attention_dropout_prob=0.1,         use_stable_embedding=True,         shared_input_output_embedding=True,...

[View in documentation](configuration_open_llama.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_open_llama.py_docs.md)

