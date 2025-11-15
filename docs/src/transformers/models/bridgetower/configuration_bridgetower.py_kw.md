# Keywords: configuration_bridgetower.py

**File**: `src/transformers/models/bridgetower/configuration_bridgetower.py`
**Keywords extracted**: 57

---

## Keyword Index

### `BridegTower`

Occurrences: 1

Context: ...onfiguration to that     of the bridgetower-base [BridegTower/bridgetower-base](https://huggingface.co/BridgeTo...

[View in documentation](configuration_bridgetower.py_docs.md)

### `BridgeTower`

Occurrences: 14

Context: ...rmissions and # limitations under the License. """BridgeTower model configuration"""  from ...configuration_uti...

[View in documentation](configuration_bridgetower.py_docs.md)

### `BridgeTowerConfig`

Occurrences: 4

Context: ...         self.eos_token_id = eos_token_id   class BridgeTowerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_bridgetower.py_docs.md)

### `BridgeTowerModel`

Occurrences: 6

Context: ...on class to store the vision configuration of a [`BridgeTowerModel`]. Instantiating a     configuration with the def...

[View in documentation](configuration_bridgetower.py_docs.md)

### `BridgeTowerTextConfig`

Occurrences: 9

Context: ...elf.remove_last_layer = remove_last_layer   class BridgeTowerTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_bridgetower.py_docs.md)

### `BridgeTowerVisionConfig`

Occurrences: 9

Context: ...g   logger = logging.get_logger(__name__)   class BridgeTowerVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_bridgetower.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... Authors, The Microsoft Research Team Authors and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_bridgetower.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...tional*, defaults to `True`):             Whether LayerNorm layers are shared.         remove_last_layer (`bo...

[View in documentation](configuration_bridgetower.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_bridgetower.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=768,         n...

[View in documentation](configuration_bridgetower.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...      model_type = "bridgetower_vision_model"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_bridgetower.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...r_norm_eps=1e-05,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         use_cache=True...

[View in documentation](configuration_bridgetower.py_docs.md)

### `bridgetower_text_model`

Occurrences: 1

Context: ...  >>> configuration     ```"""      model_type = "bridgetower_text_model"     base_config_key = "text_config"      def __i...

[View in documentation](configuration_bridgetower.py_docs.md)

### `bridgetower_vision_model`

Occurrences: 1

Context: ...  >>> configuration     ```"""      model_type = "bridgetower_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_bridgetower.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e. """BridgeTower model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_bridgetower.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         use_cache=True,         **kwargs,     ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_bridgetower.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class BridgeTowerVisionConfig(PreTrai...

[View in documentation](configuration_bridgetower.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `Callable`, *optional*, defaults to `"g...

[View in documentation](configuration_bridgetower.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         image_size (`int`, *optional*, defaults to 288):            ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `init_layernorm_from_vision_encoder`

Occurrences: 4

Context: ...ether to tie input and output embeddings.         init_layernorm_from_vision_encoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `initializer_factor`

Occurrences: 12

Context: ...     The size (resolution) of each image.         initializer_factor (`float`, *optional*, defaults to 1):            ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be             represented by the `inputs_ids` passed when calling [`BridgeTowerModel`].       ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...n used by the layer normalization layers.         is_decoder (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `layer_norm_eps`

Occurrences: 12

Context: ... for initialization             testing).         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `link_tower_type`

Occurrences: 4

Context: ...r the bride/link tower layers are shared.         link_tower_type (`str`, *optional*, defaults to `"add"`):        ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class B...

[View in documentation](configuration_bridgetower.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 514):            ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...nfiguration     >>> configuration     ```"""      model_type = "bridgetower_vision_model"     base_config_key ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...n_size=768,         num_hidden_layers=12,         num_channels=3,         patch_size=16,         image_size=288,...

[View in documentation](configuration_bridgetower.py_docs.md)

### `num_hidden_layers`

Occurrences: 12

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...cab_size=1,         layer_norm_eps=1e-05,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_bridgetower.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...of hidden layers in visual encoder model.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `remove_last_layer`

Occurrences: 4

Context: ...     Whether LayerNorm layers are shared.         remove_last_layer (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `share_cross_modal_transformer_layers`

Occurrences: 4

Context: ...Config`] for more information.      Args:         share_cross_modal_transformer_layers (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `share_layernorm`

Occurrences: 4

Context: ...   Whether to stop gradient for training.         share_layernorm (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `share_link_tower_layers`

Occurrences: 4

Context: ...n used by the layer normalization layers.         share_link_tower_layers (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `stop_gradient`

Occurrences: 4

Context: ...n used by the layer normalization layers.         stop_gradient (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ig     ```"""      model_type = "bridgetower"     sub_configs = {"text_config": BridgeTowerTextConfig, "vision_...

[View in documentation](configuration_bridgetower.py_docs.md)

### `text_config`

Occurrences: 12

Context: ...= "bridgetower_text_model"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_bridgetower.py_docs.md)

### `text_config_dict`

Occurrences: 1

Context: ...he Hub files are updated.         _ = kwargs.pop("text_config_dict", None)         _ = kwargs.pop("vision_config_dic...

[View in documentation](configuration_bridgetower.py_docs.md)

### `tie_word_embeddings`

Occurrences: 6

Context: ...hidden layers in the Transformer encoder.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids`.         initializer_factor (`float`, *optional*...

[View in documentation](configuration_bridgetower.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...coder.       Example:      ```python     >>> from transformers import BridgeTowerVisionConfig      >>> # Initial...

[View in documentation](configuration_bridgetower.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_bridgetower.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...`False`, the model is used as an encoder.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_bridgetower.py_docs.md)

### `vision_config`

Occurrences: 12

Context: ..."bridgetower_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_bridgetower.py_docs.md)

### `vision_config_dict`

Occurrences: 1

Context: ..."text_config_dict", None)         _ = kwargs.pop("vision_config_dict", None)          self.share_cross_modal_transform...

[View in documentation](configuration_bridgetower.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 50265):          ...

[View in documentation](configuration_bridgetower.py_docs.md)

