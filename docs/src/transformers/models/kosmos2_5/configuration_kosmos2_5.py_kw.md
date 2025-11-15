# Keywords: configuration_kosmos2_5.py

**File**: `src/transformers/models/kosmos2_5/configuration_kosmos2_5.py`
**Keywords extracted**: 52

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2024 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `Kosmos2_5Config`

Occurrences: 2

Context: ...elf.initializer_range = initializer_range   class Kosmos2_5Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `Kosmos2_5TextConfig`

Occurrences: 6

Context: ...g   logger = logging.get_logger(__name__)   class Kosmos2_5TextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `Kosmos2_5VisionConfig`

Occurrences: 9

Context: ...edding         self.use_cache = use_cache   class Kosmos2_5VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the decoder. See the [LayerDrop p...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `PreTrainedConfig`

Occurrences: 8

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...    "num_hidden_layers": "layers",     }      def __init__(         self,         vocab_size=108481,        ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `attention_heads`

Occurrences: 5

Context: ...orward) layer in the Transformer encoder.         attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_heads": "attention_hea...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ..."""      model_type = "kosmos_2_5_text_model"     base_config_key = "text_config"     keys_to_ignore_at_inference =...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...  use_cache=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """KOSMOS-2.5 model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `dense_act_fn`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         dense_act_fn (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `dropout_rate`

Occurrences: 4

Context: ...n used by the layer normalization layers.         dropout_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `embed_dim`

Occurrences: 6

Context: ...just in case (e.g., 512 or 1024 or 2048).         embed_dim (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         **kwargs,     ):         super().__ini...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `ffn_dim`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         ffn_dim (`int`, *optional*, defaults to 6144):           ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `gelu_new`

Occurrences: 4

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class Kosmos2_5TextConfig(PreTrainedC...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         head_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...num_attention_heads": "attention_heads",         "hidden_size": "embed_dim",         "num_hidden_layers": "laye...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...n used by the layer normalization layers.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `initializer_factor`

Occurrences: 3

Context: ...ropout=0.0,         max_num_patches=4096,         initializer_factor=1.0,         initializer_range=0.02,         **kw...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...hes=4096,         initializer_factor=1.0,         initializer_range=0.02,         **kwargs,     ):         super().__...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Kosmos2_5Model`].         ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...bedding layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3968):           ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...xt_model"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `latent_query_num`

Occurrences: 4

Context: ... to initialize [`Kosmos2_5VisionConfig`].         latent_query_num (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ...e.co/papers/1909.11556) for more details.         layer_norm_eps (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class K...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `max_num_patches`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_num_patches (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...` passed when calling [`Kosmos2_5Model`].         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...entions (not used by all models).     ```"""      model_type = "kosmos_2_5_text_model"     base_config_key = "...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ..."past_key_values"]     attribute_map = {         "num_attention_heads": "attention_heads",         "hidden_size": "embe...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...ds",         "hidden_size": "embed_dim",         "num_hidden_layers": "layers",     }      def __init__(         self...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...e_embedding=True,         use_cache=True,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..."text_config"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_he...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `patch_embed_hidden_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         patch_embed_hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `patch_embedding`

Occurrences: 1

Context: ... to 768):             Dimensionality of the input patch_embedding layer in the Transformer encoder.         interme...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         scale_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ments.     """      model_type = "kosmos-2.5"     sub_configs = {"text_config": Kosmos2_5TextConfig, "vision_co...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `text_config`

Occurrences: 12

Context: ... = "kosmos_2_5_text_model"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...e model.     Example:      ```python     >>> from transformers import Kosmos2_5VisionConfig, Kosmos2_5VisionMode...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sca...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ... embeddings by diving by sqrt(embed_dim).         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `vision_config`

Occurrences: 12

Context: ... "kosmos_2_5_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_kosmos2_5.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 108481):         ...

[View in documentation](configuration_kosmos2_5.py_docs.md)

