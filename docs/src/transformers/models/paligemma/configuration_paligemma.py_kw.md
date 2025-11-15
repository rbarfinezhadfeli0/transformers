# Keywords: configuration_paligemma.py

**File**: `src/transformers/models/paligemma/configuration_paligemma.py`
**Keywords extracted**: 46

---

## Keyword Index

### `AutoConfig`

Occurrences: 4

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class P...

[View in documentation](configuration_paligemma.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...g from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_paligemma.py_docs.md)

### `GemmaConfig`

Occurrences: 2

Context: ...lGeneration, PaliGemmaConfig, SiglipVisionConfig, GemmaConfig      >>> # Initializing a Siglip-like vision conf...

[View in documentation](configuration_paligemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...esearch & University of Wisconsin-Madison and the HuggingFace Inc. team. All rights reserved. # Licensed under ...

[View in documentation](configuration_paligemma.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...onfig object of the text backbone. Can be any of `LlamaConfig` or `MistralConfig`.         image_token_index (`...

[View in documentation](configuration_paligemma.py_docs.md)

### `MistralConfig`

Occurrences: 1

Context: ...he text backbone. Can be any of `LlamaConfig` or `MistralConfig`.         image_token_index (`int`, *optional*, d...

[View in documentation](configuration_paligemma.py_docs.md)

### `PaliGemma`

Occurrences: 3

Context: ...will yield a similar configuration to that of the PaliGemma-2B.      e.g. [paligemma-hf/paligemma-2b](https:/...

[View in documentation](configuration_paligemma.py_docs.md)

### `PaliGemmaConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class PaliGemmaConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_paligemma.py_docs.md)

### `PaliGemmaForConditionalGeneration`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`PaliGemmaForConditionalGeneration`]. It is used to instantiate an     PaliGemmamode...

[View in documentation](configuration_paligemma.py_docs.md)

### `PaliGemmaVisionConfig`

Occurrences: 1

Context: ...e information.      Args:         vision_config (`PaliGemmaVisionConfig`,  *optional*):             Custom vision config ...

[View in documentation](configuration_paligemma.py_docs.md)

### `PaliGemmamodel`

Occurrences: 3

Context: ...rmissions and # limitations under the License. """PaliGemmamodel configuration"""  from ...configuration_utils imp...

[View in documentation](configuration_paligemma.py_docs.md)

### `PaliGemmas`

Occurrences: 1

Context: ...ND PaliGemma2         # (backbone = Gemma2). Both PaliGemmas want to default to True.         if self.text_con...

[View in documentation](configuration_paligemma.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto import C...

[View in documentation](configuration_paligemma.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...liGemmaForConditionalGeneration, PaliGemmaConfig, SiglipVisionConfig, GemmaConfig      >>> # Initializing a Siglip-lik...

[View in documentation](configuration_paligemma.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...gnore_at_inference = ["past_key_values"]      def __init__(         self,         vision_config=None,       ...

[View in documentation](configuration_paligemma.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...nfig     ```"""      model_type = "paligemma"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_paligemma.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ense. """PaliGemmamodel configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_paligemma.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class PaliGemmaConfig(PreTrainedConfi...

[View in documentation](configuration_paligemma.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...nsion of the multimodal projection space.         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_paligemma.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...2,                 patch_size=14,                 image_size=224,                 num_hidden_layers=27,       ...

[View in documentation](configuration_paligemma.py_docs.md)

### `image_token_id`

Occurrences: 1

Context: ...type = "paligemma"     attribute_map = {         "image_token_id": "image_token_index",     }     sub_configs = {"...

[View in documentation](configuration_paligemma.py_docs.md)

### `image_token_index`

Occurrences: 5

Context: ... any of `LlamaConfig` or `MistralConfig`.         image_token_index (`int`, *optional*, defaults to 256000):         ...

[View in documentation](configuration_paligemma.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`~PaliGemmaForConditionalGe...

[View in documentation](configuration_paligemma.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...G_MAPPING["siglip_vision_model"](                 intermediate_size=4096,                 hidden_size=1152,          ...

[View in documentation](configuration_paligemma.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...  self.vision_config = vision_config         self.is_encoder_decoder = False          if isinstance(self.vision_config...

[View in documentation](configuration_paligemma.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...ig": AutoConfig, "vision_config": AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](configuration_paligemma.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_paligemma.py_docs.md)

### `model_type`

Occurrences: 7

Context: ... >>> configuration = model.config     ```"""      model_type = "paligemma"     attribute_map = {         "imag...

[View in documentation](configuration_paligemma.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...            num_hidden_layers=27,                 num_attention_heads=16,                 vocab_size=257152,           ...

[View in documentation](configuration_paligemma.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...,                 image_size=224,                 num_hidden_layers=27,                 num_attention_heads=16,      ...

[View in documentation](configuration_paligemma.py_docs.md)

### `num_image_tokens`

Occurrences: 1

Context: ...tional_attention = True          self.text_config.num_image_tokens = (self.vision_config.image_size // self.vision_c...

[View in documentation](configuration_paligemma.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...           num_attention_heads=8,                 num_key_value_heads=1,                 is_encoder_decoder=False,     ...

[View in documentation](configuration_paligemma.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...: AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         vision...

[View in documentation](configuration_paligemma.py_docs.md)

### `patch_size`

Occurrences: 2

Context: ...                hidden_size=1152,                 patch_size=14,                 image_size=224,              ...

[View in documentation](configuration_paligemma.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ...ng [`~PaliGemmaForConditionalGeneration`]         projection_dim (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_paligemma.py_docs.md)

### `siglip_vision_model`

Occurrences: 2

Context: ...["model_type"] = vision_config.get("model_type", "siglip_vision_model")             self.vision_config = CONFIG_MAPPING...

[View in documentation](configuration_paligemma.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "image_token_id": "image_token_index",     }     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](configuration_paligemma.py_docs.md)

### `text_config`

Occurrences: 18

Context: ...             Custom vision config or dict         text_config (`Union[AutoConfig, dict]`, *optional*):         ...

[View in documentation](configuration_paligemma.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... model.      Example:      ```python     >>> from transformers import PaliGemmaForConditionalGeneration, PaliGem...

[View in documentation](configuration_paligemma.py_docs.md)

### `use_bidirectional_attention`

Occurrences: 3

Context: ...ab_size=vocab_size,             )          # BC: `use_bidirectional_attention` was originally unset in PaliGemma1 (backbone = G...

[View in documentation](configuration_paligemma.py_docs.md)

### `vision_config`

Occurrences: 18

Context: ...Config`] for more information.      Args:         vision_config (`PaliGemmaVisionConfig`,  *optional*):          ...

[View in documentation](configuration_paligemma.py_docs.md)

### `vision_use_head`

Occurrences: 1

Context: ...               vocab_size=257152,                 vision_use_head=False,             )          self.text_config = ...

[View in documentation](configuration_paligemma.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...e token index to encode the image prompt.         vocab_size (`int`, *optional*, defaults to 257152):         ...

[View in documentation](configuration_paligemma.py_docs.md)

