# Keywords: configuration_mistral3.py

**File**: `src/transformers/models/mistral3/configuration_mistral3.py`
**Keywords extracted**: 42

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class Mistral3Config(PreTrainedConfig):     r""...

[View in documentation](configuration_mistral3.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class Mistral3Config(PreTrainedConf...

[View in documentation](configuration_mistral3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_mistral3.py_docs.md)

### `Mistral3Config`

Occurrences: 4

Context: ... ..auto import CONFIG_MAPPING, AutoConfig   class Mistral3Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_mistral3.py_docs.md)

### `Mistral3ForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Mistral3ForConditionalGeneration`]. It is used to instantiate an     Mistral3 mode...

[View in documentation](configuration_mistral3.py_docs.md)

### `MistralConfig`

Occurrences: 3

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `MistralConfig`):             The config object or dictionary of...

[View in documentation](configuration_mistral3.py_docs.md)

### `PixtralVisionConfig`

Occurrences: 3

Context: ...ion[AutoConfig, dict]`,  *optional*, defaults to `PixtralVisionConfig`):             The config object or dictionary of...

[View in documentation](configuration_mistral3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   c...

[View in documentation](configuration_mistral3.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...": AutoConfig}     is_composition = True      def __init__(         self,         vision_config=None,       ...

[View in documentation](configuration_mistral3.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...nfig = CONFIG_MAPPING["mistral"](                 attention_dropout=0.0,                 head_dim=128,               ...

[View in documentation](configuration_mistral3.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "mistral3"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_mistral3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_mistral3.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ...                vocab_size=32000,                 head_dim=64,                 hidden_act="gelu",           ...

[View in documentation](configuration_mistral3.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...000,                 head_dim=64,                 hidden_act="gelu",             )          self.vision_config...

[View in documentation](configuration_mistral3.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...          intermediate_size=4096,                 hidden_size=1024,                 patch_size=14,             ...

[View in documentation](configuration_mistral3.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...4,                 patch_size=14,                 image_size=1540,                 num_hidden_layers=24,      ...

[View in documentation](configuration_mistral3.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ..._type = "mistral3"     attribute_map = {         "image_token_id": "image_token_index",     }     sub_configs = {"...

[View in documentation](configuration_mistral3.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ...bject or dictionary of the text backbone.         image_token_index (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_mistral3.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...                hidden_size=5120,                 initializer_range=0.02,                 intermediate_size=32768,   ...

[View in documentation](configuration_mistral3.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...nfig = CONFIG_MAPPING["pixtral"](                 intermediate_size=4096,                 hidden_size=1024,          ...

[View in documentation](configuration_mistral3.py_docs.md)

### `is_composition`

Occurrences: 1

Context: ...ig": AutoConfig, "vision_config": AutoConfig}     is_composition = True      def __init__(         self,         v...

[View in documentation](configuration_mistral3.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...         intermediate_size=32768,                 max_position_embeddings=131072,                 model_type="mistral",    ...

[View in documentation](configuration_mistral3.py_docs.md)

### `model_type`

Occurrences: 8

Context: ... >>> configuration = model.config     ```"""      model_type = "mistral3"     attribute_map = {         "image...

[View in documentation](configuration_mistral3.py_docs.md)

### `multimodal_projector_bias`

Occurrences: 4

Context: ... to form the             vision features.         multimodal_projector_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_mistral3.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...            num_hidden_layers=24,                 num_attention_heads=16,                 vocab_size=32000,            ...

[View in documentation](configuration_mistral3.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...                 image_size=1540,                 num_hidden_layers=24,                 num_attention_heads=16,      ...

[View in documentation](configuration_mistral3.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...            num_hidden_layers=40,                 num_key_value_heads=8,                 rms_norm_eps=1e-05,           ...

[View in documentation](configuration_mistral3.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...                hidden_size=1024,                 patch_size=14,                 image_size=1540,             ...

[View in documentation](configuration_mistral3.py_docs.md)

### `projector_hidden_act`

Occurrences: 4

Context: ...e token index to encode the image prompt.         projector_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_mistral3.py_docs.md)

### `rms_norm_eps`

Occurrences: 1

Context: ...           num_key_value_heads=8,                 rms_norm_eps=1e-05,                 rope_theta=1000000000.0,  ...

[View in documentation](configuration_mistral3.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...              rms_norm_eps=1e-05,                 rope_theta=1000000000.0,                 sliding_window=None...

[View in documentation](configuration_mistral3.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...         rope_theta=1000000000.0,                 sliding_window=None,                 use_cache=True,            ...

[View in documentation](configuration_mistral3.py_docs.md)

### `spatial_merge_size`

Occurrences: 4

Context: ... to use bias in the multimodal projector.         spatial_merge_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_mistral3.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "image_token_id": "image_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](configuration_mistral3.py_docs.md)

### `text_config`

Occurrences: 15

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_mistral3.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ration.      Example:      ```python     >>> from transformers import Mistral3ForConditionalGeneration, Mistral3...

[View in documentation](configuration_mistral3.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...             sliding_window=None,                 use_cache=True,                 vocab_size=131072,         ...

[View in documentation](configuration_mistral3.py_docs.md)

### `vision_config`

Occurrences: 15

Context: ...Config`] for more information.      Args:         vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](configuration_mistral3.py_docs.md)

### `vision_feature_layer`

Occurrences: 4

Context: ...unction used by the multimodal projector.         vision_feature_layer (`Union[int, list[int]]`, *optional*, defaults to...

[View in documentation](configuration_mistral3.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...          num_attention_heads=16,                 vocab_size=32000,                 head_dim=64,              ...

[View in documentation](configuration_mistral3.py_docs.md)

