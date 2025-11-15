# Keywords: configuration_kosmos2.py

**File**: `src/transformers/models/kosmos2/configuration_kosmos2.py`
**Keywords extracted**: 51

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2023 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_kosmos2.py_docs.md)

### `Kosmos2Config`

Occurrences: 4

Context: ..._eps         self.hidden_act = hidden_act   class Kosmos2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_kosmos2.py_docs.md)

### `Kosmos2TextConfig`

Occurrences: 6

Context: ...g   logger = logging.get_logger(__name__)   class Kosmos2TextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_kosmos2.py_docs.md)

### `Kosmos2VisionConfig`

Occurrences: 6

Context: ...edding         self.use_cache = use_cache   class Kosmos2VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_kosmos2.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.0):             The LayerDrop probability for the decoder. See the [LayerDrop p...

[View in documentation](configuration_kosmos2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 8

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_kosmos2.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...    "num_hidden_layers": "layers",     }      def __init__(         self,         vocab_size=65037,         ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         activation_function (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_kosmos2.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `attention_heads`

Occurrences: 5

Context: ...orward) layer in the Transformer encoder.         attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ..._to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_heads": "attention_hea...

[View in documentation](configuration_kosmos2.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...``"""      model_type = "kosmos_2_text_model"     base_config_key = "text_config"     keys_to_ignore_at_inference =...

[View in documentation](configuration_kosmos2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...):             Token id used for padding.         bos_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_kosmos2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """KOSMOS-2 model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_kosmos2.py_docs.md)

### `embed_dim`

Occurrences: 6

Context: ...just in case (e.g., 512 or 1024 or 2048).         embed_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ...   Token id used for beginning of string.         eos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_kosmos2.py_docs.md)

### `ffn_dim`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         ffn_dim (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_kosmos2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class Kosmos2TextConfig(PreTrainedCon...

[View in documentation](configuration_kosmos2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"q...

[View in documentation](configuration_kosmos2.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...num_attention_heads": "attention_heads",         "hidden_size": "embed_dim",         "num_hidden_layers": "laye...

[View in documentation](configuration_kosmos2.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...            The number of input channels.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `init_std`

Occurrences: 4

Context: ...n used by the layer normalization layers.         init_std (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `initializer_factor`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         initializer_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Kosmos2Model`].         ma...

[View in documentation](configuration_kosmos2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...xt_model"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {      ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `latent_query_num`

Occurrences: 4

Context: ...ed to initialize [`Kosmos2VisionConfig`].         latent_query_num (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ...1909.11556)             for more details.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class K...

[View in documentation](configuration_kosmos2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ds` passed when calling [`Kosmos2Model`].         max_position_embeddings (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... Token id used for end of string.     ```"""      model_type = "kosmos_2_text_model"     base_config_key = "te...

[View in documentation](configuration_kosmos2.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ..."past_key_values"]     attribute_map = {         "num_attention_heads": "attention_heads",         "hidden_size": "embe...

[View in documentation](configuration_kosmos2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_kosmos2.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...ds",         "hidden_size": "embed_dim",         "num_hidden_layers": "layers",     }      def __init__(         self...

[View in documentation](configuration_kosmos2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...lues attentions (not used by all models).         pad_token_id (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_kosmos2.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..."text_config"     keys_to_ignore_at_inference = ["past_key_values"]     attribute_map = {         "num_attention_he...

[View in documentation](configuration_kosmos2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `quick_gelu`

Occurrences: 3

Context: ...t (`str` or `function`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](configuration_kosmos2.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         scale_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "kosmos-2"     sub_configs = {"text_config": Kosmos2TextConfig, "vision_conf...

[View in documentation](configuration_kosmos2.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...pe = "kosmos_2_text_model"     base_config_key = "text_config"     keys_to_ignore_at_inference = ["past_key_val...

[View in documentation](configuration_kosmos2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...uments.      Example:      ```python     >>> from transformers import Kosmos2Config, Kosmos2Model      >>> # Ini...

[View in documentation](configuration_kosmos2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         sca...

[View in documentation](configuration_kosmos2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ... embeddings by diving by sqrt(embed_dim).         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_kosmos2.py_docs.md)

### `vision_config`

Occurrences: 12

Context: ... = "kosmos_2_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_kosmos2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 65037):          ...

[View in documentation](configuration_kosmos2.py_docs.md)

