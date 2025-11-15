# Keywords: configuration_bark.py

**File**: `src/transformers/models/bark/configuration_bark.py`
**Keywords extracted**: 56

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...rings, logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   BARK_SU...

[View in documentation](configuration_bark.py_docs.md)

### `BarkCoarseConfig`

Occurrences: 12

Context: ...ARK_SUBMODELCONFIG_START_DOCSTRING.format(config="BarkCoarseConfig", model="BarkCoarseModel"),     """     Example: ...

[View in documentation](configuration_bark.py_docs.md)

### `BarkCoarseModel`

Occurrences: 3

Context: ...OCSTRING.format(config="BarkCoarseConfig", model="BarkCoarseModel"),     """     Example:      ```python     >>> fr...

[View in documentation](configuration_bark.py_docs.md)

### `BarkConfig`

Occurrences: 4

Context: ...embeddings=tie_word_embeddings, **kwargs)   class BarkConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_bark.py_docs.md)

### `BarkFineConfig`

Occurrences: 12

Context: ...ARK_SUBMODELCONFIG_START_DOCSTRING.format(config="BarkFineConfig", model="BarkFineModel"),     """         n_codes...

[View in documentation](configuration_bark.py_docs.md)

### `BarkFineModel`

Occurrences: 3

Context: ..._DOCSTRING.format(config="BarkFineConfig", model="BarkFineModel"),     """         n_codes_total (`int`, *optiona...

[View in documentation](configuration_bark.py_docs.md)

### `BarkModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`BarkModel`]. It is used to instantiate a Bark     model acc...

[View in documentation](configuration_bark.py_docs.md)

### `BarkSemanticConfig`

Occurrences: 12

Context: ...ARK_SUBMODELCONFIG_START_DOCSTRING.format(config="BarkSemanticConfig", model="BarkSemanticModel"),     """     Example...

[View in documentation](configuration_bark.py_docs.md)

### `BarkSemanticModel`

Occurrences: 3

Context: ...STRING.format(config="BarkSemanticConfig", model="BarkSemanticModel"),     """     Example:      ```python     >>> fr...

[View in documentation](configuration_bark.py_docs.md)

### `BarkSubModelConfig`

Occurrences: 4

Context: ... attentions (not used by all models). """   class BarkSubModelConfig(PreTrainedConfig):     keys_to_ignore_at_inferenc...

[View in documentation](configuration_bark.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ... add_start_docstrings, logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_bark.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2023 The Suno AI Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_bark.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ...,         bias=True,  # True: bias in Linears and LayerNorms, like GPT-2. False: a bit better and faster      ...

[View in documentation](configuration_bark.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...""BARK model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_bark.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import add_start_docstrings, loggin...

[View in documentation](configuration_bark.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...      "window_size": "block_size",     }      def __init__(         self,         block_size=1024,         i...

[View in documentation](configuration_bark.py_docs.md)

### `add_start_docstrings`

Occurrences: 4

Context: ...tils import PreTrainedConfig from ...utils import add_start_docstrings, logging from ..auto import CONFIG_MAPPING, AutoC...

[View in documentation](configuration_bark.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...to_ignore_at_inference = ["past_key_values"]      attribute_map = {         "num_attention_heads": "num_heads",  ...

[View in documentation](configuration_bark.py_docs.md)

### `base_config_key`

Occurrences: 3

Context: ...kSubModelConfig):     model_type = "semantic"     base_config_key = "semantic_config"   @add_start_docstrings(     ...

[View in documentation](configuration_bark.py_docs.md)

### `block_size`

Occurrences: 5

Context: ...Config`] for more information.      Args:         block_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_bark.py_docs.md)

### `coarse_acoustics`

Occurrences: 1

Context: ...arseConfig(BarkSubModelConfig):     model_type = "coarse_acoustics"     base_config_key = "coarse_acoustics_config" ...

[View in documentation](configuration_bark.py_docs.md)

### `coarse_acoustics_config`

Occurrences: 14

Context: ..._type = "coarse_acoustics"     base_config_key = "coarse_acoustics_config"   @add_start_docstrings(     BARK_SUBMODELCONFIG...

[View in documentation](configuration_bark.py_docs.md)

### `codec_config`

Occurrences: 15

Context: ...n of the underlying fine acoustics sub-model.     codec_config ([`AutoConfig`], *optional*):         Configurati...

[View in documentation](configuration_bark.py_docs.md)

### `codec_model_type`

Occurrences: 2

Context: ... elif isinstance(codec_config, dict):             codec_model_type = codec_config.get("model_type", "encodec")      ...

[View in documentation](configuration_bark.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import add_...

[View in documentation](configuration_bark.py_docs.md)

### `fine_acoustics`

Occurrences: 1

Context: ...FineConfig(BarkSubModelConfig):     model_type = "fine_acoustics"     base_config_key = "fine_acoustics_config"   ...

[View in documentation](configuration_bark.py_docs.md)

### `fine_acoustics_config`

Occurrences: 14

Context: ...el_type = "fine_acoustics"     base_config_key = "fine_acoustics_config"      def __init__(self, tie_word_embeddings=True...

[View in documentation](configuration_bark.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...arkFineConfig()     >>> codec_config = AutoConfig.from_pretrained("facebook/encodec_24khz")       >>> # Initializin...

[View in documentation](configuration_bark.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   BARK_SUBMODELCONFIG_START_DOCSTRING =...

[View in documentation](configuration_bark.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...on layer in the Transformer architecture.         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_bark.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ... the linear layers and layer norm layers.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_bark.py_docs.md)

### `input_vocab_size`

Occurrences: 5

Context: ...just in case (e.g., 512 or 1024 or 2048).         input_vocab_size (`int`, *optional*, defaults to 10_048):         ...

[View in documentation](configuration_bark.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`{model}`]. Defaults to 10_...

[View in documentation](configuration_bark.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...  class BarkSubModelConfig(PreTrainedConfig):     keys_to_ignore_at_inference = ["past_key_values"]      attribute_map = {     ...

[View in documentation](configuration_bark.py_docs.md)

### `model_type`

Occurrences: 5

Context: ...class BarkSemanticConfig(BarkSubModelConfig):     model_type = "semantic"     base_config_key = "semantic_conf...

[View in documentation](configuration_bark.py_docs.md)

### `n_codes_given`

Occurrences: 4

Context: ...ed. Used in the fine acoustics sub-model.         n_codes_given (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_bark.py_docs.md)

### `n_codes_total`

Occurrences: 4

Context: ...eConfig", model="BarkFineModel"),     """         n_codes_total (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_bark.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...past_key_values"]      attribute_map = {         "num_attention_heads": "num_heads",         "num_hidden_layers": "num_...

[View in documentation](configuration_bark.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ... of hidden layers in the given sub-model.         num_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_bark.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...     "num_attention_heads": "num_heads",         "num_hidden_layers": "num_layers",         "vocab_size": "input_voca...

[View in documentation](configuration_bark.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...    with regards to the chosen sub-model.         num_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_bark.py_docs.md)

### `output_ids`

Occurrences: 1

Context: ...kens that can be represented             by the: `output_ids` when passing forward a [`{model}`]. Defaults to ...

[View in documentation](configuration_bark.py_docs.md)

### `output_vocab_size`

Occurrences: 4

Context: ...         regards to the chosen sub-model.         output_vocab_size (`int`, *optional*, defaults to 10_048):         ...

[View in documentation](configuration_bark.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...ainedConfig):     keys_to_ignore_at_inference = ["past_key_values"]      attribute_map = {         "num_attention_h...

[View in documentation](configuration_bark.py_docs.md)

### `semantic_config`

Occurrences: 14

Context: ...   model_type = "semantic"     base_config_key = "semantic_config"   @add_start_docstrings(     BARK_SUBMODELCONFIG...

[View in documentation](configuration_bark.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...nfig     ```     """      model_type = "bark"     sub_configs = {         "semantic_config": BarkSemanticConfig...

[View in documentation](configuration_bark.py_docs.md)

### `tie_word_embeddings`

Occurrences: 3

Context: ...= "fine_acoustics_config"      def __init__(self, tie_word_embeddings=True, n_codes_total=8, n_codes_given=1, **kwargs)...

[View in documentation](configuration_bark.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...     """     Example:      ```python     >>> from transformers import BarkSemanticConfig, BarkSemanticModel     ...

[View in documentation](configuration_bark.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         use...

[View in documentation](configuration_bark.py_docs.md)

### `typing`

Occurrences: 1

Context: ...the License. """BARK model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_bark.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_bark.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...      "num_hidden_layers": "num_layers",         "vocab_size": "input_vocab_size",         "window_size": "blo...

[View in documentation](configuration_bark.py_docs.md)

### `window_size`

Occurrences: 1

Context: ...       "vocab_size": "input_vocab_size",         "window_size": "block_size",     }      def __init__(         ...

[View in documentation](configuration_bark.py_docs.md)

