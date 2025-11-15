# Keywords: configuration_xlm_roberta_xl.py

**File**: `src/transformers/models/xlm_roberta_xl/configuration_xlm_roberta_xl.py`
**Keywords extracted**: 33

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class XLMRobertaXLConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...``"""      model_type = "xlm-roberta-xl"      def __init__(         self,         vocab_size=250880,        ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...r_norm_eps=1e-05,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         use_cache=True...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...    relevant if `config.is_decoder=True`.         classifier_dropout (`float`, *optional*):             The dropout ra...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """XLM_ROBERTa_XL configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         use_cache=True,         classifier_dro...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class XLMRobertaXLConfig(PreTrainedCo...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...assed when calling [`XLMRobertaXLModel`].         hidden_size (`int`, *optional*, defaults to 2560):           ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...] or             [`TFXLMRobertaXLModel`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented             by the `inputs_ids` passed when calling [`XLMRobertaXLModel`].      ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 10240):          ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         classifier_dropout (`float`, *opti...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class X...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 514):            ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "xlm-roberta-xl"      def __init__(         sel...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 36):             ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...range=0.02,         layer_norm_eps=1e-05,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 1):             The vocabulary size of the `token_type_ids` passed when calling [`XLMRobertaXLModel`] or    ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... head.      Examples:      ```python     >>> from transformers import XLMRobertaXLConfig, XLMRobertaXLModel     ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...n used by the layer normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 250880):         ...

[View in documentation](configuration_xlm_roberta_xl.py_docs.md)

