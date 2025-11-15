# Keywords: configuration_git.py

**File**: `src/transformers/models/git/configuration_git.py`
**Keywords extracted**: 43

---

## Keyword Index

### `GitConfig`

Occurrences: 4

Context: ..._eps         self.hidden_act = hidden_act   class GitConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_git.py_docs.md)

### `GitModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`GitModel`]. It is used to instantiate a GIT model     acco...

[View in documentation](configuration_git.py_docs.md)

### `GitVisionConfig`

Occurrences: 9

Context: ...g   logger = logging.get_logger(__name__)   class GitVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_git.py_docs.md)

### `GitVisionModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`GitVisionModel`]. It is used to instantiate a GIT     vision enc...

[View in documentation](configuration_git.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_git.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...the License.   from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_git.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=768,         i...

[View in documentation](configuration_git.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_git.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_git.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...  ```"""      model_type = "git_vision_model"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_git.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...=True,         tie_word_embeddings=False,         bos_token_id=101,         eos_token_id=102,         num_image_...

[View in documentation](configuration_git.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ns and # limitations under the License.   from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_git.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...beddings=False,         bos_token_id=101,         eos_token_id=102,         num_image_with_embedding=None,      ...

[View in documentation](configuration_git.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](configuration_git.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class GitVisionConfig(PreTrainedConfi...

[View in documentation](configuration_git.py_docs.md)

### `git_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "git_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_git.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"q...

[View in documentation](configuration_git.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_git.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_git.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_git.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_git.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`GitModel`].         hidden...

[View in documentation](configuration_git.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_git.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_git.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class G...

[View in documentation](configuration_git.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_git.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "git_vision_model"     base_config_key = "visio...

[View in documentation](configuration_git.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_git.py_docs.md)

### `num_channels`

Occurrences: 3

Context: ...ayers=12,         num_attention_heads=12,         num_channels=3,         image_size=224,         patch_size=16,...

[View in documentation](configuration_git.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_git.py_docs.md)

### `num_image_with_embedding`

Occurrences: 4

Context: ...lues attentions (not used by all models).         num_image_with_embedding (`int`, *optional*):             The number of te...

[View in documentation](configuration_git.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...range=0.02,         layer_norm_eps=1e-12,         pad_token_id=0,         use_cache=True,         tie_word_embed...

[View in documentation](configuration_git.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_git.py_docs.md)

### `quick_gelu`

Occurrences: 3

Context: ...t (`str` or `function`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](configuration_git.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...del.config     ```"""      model_type = "git"     sub_configs = {"vision_config": GitVisionConfig}      def __i...

[View in documentation](configuration_git.py_docs.md)

### `tie_word_embeddings`

Occurrences: 3

Context: ...  pad_token_id=0,         use_cache=True,         tie_word_embeddings=False,         bos_token_id=101,         eos_toke...

[View in documentation](configuration_git.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...trices.      Example:      ```python     >>> from transformers import GitVisionConfig, GitVisionModel      >>> #...

[View in documentation](configuration_git.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.      Exampl...

[View in documentation](configuration_git.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...n used by the layer normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_git.py_docs.md)

### `vision_config`

Occurrences: 9

Context: ..._type = "git_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_git.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...s used to initialize [`GitVisionConfig`].         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_git.py_docs.md)

