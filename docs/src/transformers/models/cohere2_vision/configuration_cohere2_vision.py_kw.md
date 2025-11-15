# Keywords: configuration_cohere2_vision.py

**File**: `src/transformers/models/cohere2_vision/configuration_cohere2_vision.py`
**Keywords extracted**: 24

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...eTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class Cohere2VisionConfig(PreTrainedConfig):   ...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ..._utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   class Cohere2VisionConfig(PreTraine...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `Cohere2VisionConfig`

Occurrences: 2

Context: ... ..auto import CONFIG_MAPPING, AutoConfig   class Cohere2VisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `CohereLabs`

Occurrences: 2

Context: ...arguments, defining the model architecture.      [CohereLabs/command-a-vision-07-2025](https://huggingface.co/...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG_MAPPING, AutoConfig   c...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 1

Context: ...ion[AutoConfig, dict]`,  *optional*, defaults to `SiglipVisionConfig`):             The config object or dictionary of...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...AutoConfig, "vision_config": AutoConfig}      def __init__(         self,         vision_config=None,       ...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `alignment_intermediate_size`

Occurrences: 4

Context: ...o use as placeholder for the image input.         alignment_intermediate_size (`int`, *optional*, defaults to 36864):          ...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ..auto import CONFIG...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `downsample_factor`

Occurrences: 4

Context: ...bject or dictionary of the text backbone.         downsample_factor (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...G_MAPPING["siglip_vision_model"](                 hidden_size=1152,                 intermediate_size=3072,    ...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `image_size`

Occurrences: 1

Context: ...          intermediate_size=3072,                 image_size=512,                 num_hidden_layers=27,       ...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `image_token_id`

Occurrences: 4

Context: ...r by which to downsample the input image.         image_token_id (`int`, *optional*, defaults to 255036):         ...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...                hidden_size=1152,                 intermediate_size=3072,                 image_size=512,            ...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `model_type`

Occurrences: 7

Context: ...he intermediate layer for alignment.     """      model_type = "cohere2_vision"     sub_configs = {"text_confi...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...            num_hidden_layers=27,                 num_attention_heads=12,             )          self.vision_config = v...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...,                 image_size=512,                 num_hidden_layers=27,                 num_attention_heads=12,      ...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `siglip_vision_model`

Occurrences: 2

Context: ...["model_type"] = vision_config.get("model_type", "siglip_vision_model")             vision_config = CONFIG_MAPPING[visi...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...t.     """      model_type = "cohere2_vision"     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...ect or dictionary of the vision backbone.         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...          text_config = CONFIG_MAPPING["cohere2"](tie_word_embeddings=True)          self.text_config = text_config    ...

[View in documentation](configuration_cohere2_vision.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...Config`] for more information.      Args:         vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](configuration_cohere2_vision.py_docs.md)

