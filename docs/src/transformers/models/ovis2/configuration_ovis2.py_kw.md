# Keywords: configuration_ovis2.py

**File**: `src/transformers/models/ovis2/configuration_ovis2.py`
**Keywords extracted**: 38

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...2-1B-hf)      Args:         vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults to `Ovis2VisionCon...

[View in documentation](configuration_ovis2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_ovis2.py_docs.md)

### `Ovis2Config`

Occurrences: 4

Context: ...elf.initializer_range = initializer_range   class Ovis2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_ovis2.py_docs.md)

### `Ovis2ForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Ovis2ForConditionalGeneration`]. It is used to instantiate a     Ovis2 model ac...

[View in documentation](configuration_ovis2.py_docs.md)

### `Ovis2VisionConfig`

Occurrences: 7

Context: ...n2.configuration_qwen2 import Qwen2Config   class Ovis2VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_ovis2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ..qwen2.configuration_qwen2 import Qwen2Conf...

[View in documentation](configuration_ovis2.py_docs.md)

### `Qwen2Config`

Occurrences: 6

Context: ...nedConfig from ..qwen2.configuration_qwen2 import Qwen2Config   class Ovis2VisionConfig(PreTrainedConfig):     ...

[View in documentation](configuration_ovis2.py_docs.md)

### `__init__`

Occurrences: 4

Context: ..."      base_config_key = "vision_config"      def __init__(         self,         hidden_size: int = 1024,  ...

[View in documentation](configuration_ovis2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...  The epsilon used by the RMSNorm layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_ovis2.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...okenize the visual indicator tokens.     """      base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_ovis2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ..qwen2.configuratio...

[View in documentation](configuration_ovis2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         vocab_siz...

[View in documentation](configuration_ovis2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...o add a learnable bias to the MLP layers.         hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_ovis2.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...onfiguration to that of Ovis2.      Args:         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_ovis2.py_docs.md)

### `hidden_stride`

Occurrences: 4

Context: ...ocabulary size of the Vision Transformer.         hidden_stride (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_ovis2.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...  Number of channels in the input images.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_ovis2.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...bject or dictionary of the text backbone.         image_token_id (`int`, *optional*, defaults to 151665):         ...

[View in documentation](configuration_ovis2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...       Number of visual indicator tokens.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_ovis2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 2816):           ...

[View in documentation](configuration_ovis2.py_docs.md)

### `mlp_bias`

Occurrences: 4

Context: ...d value sequences at each attention head.         mlp_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_ovis2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...configuration = model.config     ```     """      model_type = "ovis2"     sub_configs = {"text_config": Qwen2...

[View in documentation](configuration_ovis2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_ovis2.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_ovis2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_ovis2.py_docs.md)

### `num_visual_indicator_tokens`

Occurrences: 5

Context: ...e hidden layer in the Vision Transformer.         num_visual_indicator_tokens (`int`, *optional*, defaults to 5):             N...

[View in documentation](configuration_ovis2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_ovis2.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         qkv_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_ovis2.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         vocab_size (`int`, *opti...

[View in documentation](configuration_ovis2.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_ovis2.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...fig     ```     """      model_type = "ovis2"     sub_configs = {"text_config": Qwen2Config, "vision_config": O...

[View in documentation](configuration_ovis2.py_docs.md)

### `text_config`

Occurrences: 11

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_ovis2.py_docs.md)

### `tokenize_function`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         tokenize_function (`str`, *optional*, defaults to `"softmax"`):    ...

[View in documentation](configuration_ovis2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...and the pooler layer.      ```python     >>> from transformers import Ovis2ForConditionalGeneration, Ovis2Config...

[View in documentation](configuration_ovis2.py_docs.md)

### `vision_config`

Occurrences: 12

Context: ...indicator tokens.     """      base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_ovis2.py_docs.md)

### `visual_indicator_token_ids`

Occurrences: 5

Context: ...mage token id to encode the image prompt.         visual_indicator_token_ids (`List[int]`, *optional*, defaults to `[151666, 1...

[View in documentation](configuration_ovis2.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ..."gelu_new"` `"quick_gelu"` are supported.         vocab_size (`int`, *optional*, defaults to 16384):          ...

[View in documentation](configuration_ovis2.py_docs.md)

