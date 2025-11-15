# Keywords: configuration_gpt_neox_japanese.py

**File**: `src/transformers/models/gpt_neox_japanese/configuration_gpt_neox_japanese.py`
**Keywords extracted**: 42

---

## Keyword Index

### `GPTNeoXJapaneseConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class GPTNeoXJapaneseConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2022 ABEJA, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...panese model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...eTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...""      model_type = "gpt_neox_japanese"      def __init__(         self,         vocab_size: Optional[int] ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...        use_cache: Optional[bool] = True,         bos_token_id: Optional[int] = 31996,         eos_token_id: Opt...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...modeling_rope_uti...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...     bos_token_id: Optional[int] = 31996,         eos_token_id: Optional[int] = 31999,         rope_parameters: ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class GPTNeoXJapaneseConfig(PreTraine...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `gpt_neox_japanese`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "gpt_neox_japanese"      def __init__(         self,         vocab_s...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...*             intermediate_multiple_size.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ...     The dropout ratio for the attention.         hidden_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ... passed when calling [`GPTNeoXJapanese`].         hidden_size (`int`, *optional*, defaults to 2560):           ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... that this model might ever be used with.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be             represented by the `inputs_ids` passed when calling [`GPTNeoXJapanese`].        ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `intermediate_multiple_size`

Occurrences: 5

Context: ...tention layer in the Transformer encoder.         intermediate_multiple_size (`int`, *optional*, defaults to 4):             D...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         rope_parameters (`RopeParameters`,...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...mensions to allocate to rotary embeddings         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "gpt_neox_japanese"      def __init__(         ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `partial_rotary_factor`

Occurrences: 1

Context: ...        self.rotary_pct = rotary_pct         self.partial_rotary_factor = rotary_pct         self.initializer_range = ini...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `rope_parameters`

Occurrences: 8

Context: ...    relevant if `config.is_decoder=True`.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `rope_scaling`

Occurrences: 8

Context: ... self.use_cache = use_cache         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `rope_theta`

Occurrences: 4

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `rotary_emb_base`

Occurrences: 1

Context: ...dings parameters         rope_theta = kwargs.get("rotary_emb_base", 10000.0)         standardize_rope_params(self, ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `rotary_pct`

Occurrences: 5

Context: ...ion or string) in the encoder and pooler.         rotary_pct (`float`, *optional*, defaults to 1.00):         ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...yer.         Example:      ```python     >>> from transformers import GPTNeoXJapaneseConfig, GPTNeoXJapaneseMode...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """GPTNeoX Japanese model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...n used by the layer normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...t configs is set as 2.7B model      Args:         vocab_size (`int`, *optional*, defaults to 32000):          ...

[View in documentation](configuration_gpt_neox_japanese.py_docs.md)

