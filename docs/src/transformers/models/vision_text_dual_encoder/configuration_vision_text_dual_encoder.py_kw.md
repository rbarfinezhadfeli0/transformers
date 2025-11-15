# Keywords: configuration_vision_text_dual_encoder.py

**File**: `src/transformers/models/vision_text_dual_encoder/configuration_vision_text_dual_encoder.py`
**Keywords extracted**: 52

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...ort logging from ..auto.configuration_auto import AutoConfig from ..chinese_clip.configuration_chinese_clip im...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `BertConfig`

Occurrences: 2

Context: ...ython     >>> from transformers import ViTConfig, BertConfig, VisionTextDualEncoderConfig, VisionTextDualEncod...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `CLIPVisionConfig`

Occurrences: 2

Context: ...isionConfig from ..clip.configuration_clip import CLIPVisionConfig from ..siglip.configuration_siglip import SiglipV...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `ChineseCLIPVisionConfig`

Occurrences: 2

Context: ... ..chinese_clip.configuration_chinese_clip import ChineseCLIPVisionConfig from ..clip.configuration_clip import CLIPVisionC...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `PreTrainedConfig`

Occurrences: 6

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto.configur...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...nConfig from ..siglip.configuration_siglip import SiglipVisionConfig   logger = logging.get_logger(__name__)  VISION_M...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... "vision_config" not in kwargs:             raise ValueError("`vision_config` can not be `None`.")          if...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `ViTConfig`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import ViTConfig, BertConfig, VisionTextDualEncoderConfig, VisionT...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoder`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """VisionTextDualEncoder model configuration"""  from ...configuration_uti...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderConfig`

Occurrences: 8

Context: ...glip_vision_model": SiglipVisionConfig, }   class VisionTextDualEncoderConfig(PreTrainedConfig):     r"""     [`VisionTextDualE...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `VisionTextDualEncoderModel`

Occurrences: 5

Context: ...ation class to store the configuration of a     [`VisionTextDualEncoderModel`]. It is used to instantiate [`VisionTextDualEnco...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig}     has_no_defaults_at_init = True      def __init__(self, projection_dim=512, logit_scale_init_value=...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `chinese_clip`

Occurrences: 1

Context: ....auto.configuration_auto import AutoConfig from ..chinese_clip.configuration_chinese_clip import ChineseCLIPVisi...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `chinese_clip_vision_model`

Occurrences: 1

Context: ...{     "clip_vision_model": CLIPVisionConfig,     "chinese_clip_vision_model": ChineseCLIPVisionConfig,     "siglip_vision_mod...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `clip_vision_model`

Occurrences: 1

Context: ...t_logger(__name__)  VISION_MODEL_CONFIGS = {     "clip_vision_model": CLIPVisionConfig,     "chinese_clip_vision_mode...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `config_text`

Occurrences: 3

Context: ...ation     >>> config_vision = ViTConfig()     >>> config_text = BertConfig()      >>> config = VisionTextDualEn...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `config_vision`

Occurrences: 3

Context: ...Initializing a BERT and ViT configuration     >>> config_vision = ViTConfig()     >>> config_text = BertConfig() ...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...edConfig from ...utils import logging from ..auto.configuration_auto import AutoConfig from ..chinese_clip.configurati...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `configuration_chinese_clip`

Occurrences: 1

Context: ...ration_auto import AutoConfig from ..chinese_clip.configuration_chinese_clip import ChineseCLIPVisionConfig from ..clip.config...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `configuration_clip`

Occurrences: 1

Context: ...e_clip import ChineseCLIPVisionConfig from ..clip.configuration_clip import CLIPVisionConfig from ..siglip.configurati...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `configuration_siglip`

Occurrences: 1

Context: ...ration_clip import CLIPVisionConfig from ..siglip.configuration_siglip import SiglipVisionConfig   logger = logging.get_...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...onTextDualEncoder model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `for_model`

Occurrences: 2

Context: ...else:             self.vision_config = AutoConfig.for_model(vision_model_type, **vision_config)             i...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ... vision_text_config = VisionTextDualEncoderConfig.from_pretrained("vit-bert")     >>> model = VisionTextDualEncoder...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `from_vision_text_configs`

Occurrences: 2

Context: ...g()      >>> config = VisionTextDualEncoderConfig.from_vision_text_configs(config_vision, config_text, projection_dim=512)  ...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...glip import SiglipVisionConfig   logger = logging.get_logger(__name__)  VISION_MODEL_CONFIGS = {     "clip_vis...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `has_no_defaults_at_init`

Occurrences: 1

Context: ...nfig": AutoConfig, "text_config": AutoConfig}     has_no_defaults_at_init = True      def __init__(self, projection_dim=512...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto.configuration_auto import AutoConfig ...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `logit_scale`

Occurrences: 1

Context: ...to 2.6592):             The initial value of the *logit_scale* parameter. Default is used as per the original C...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `logit_scale_init_value`

Occurrences: 4

Context: ...ity of text and vision projection layers.         logit_scale_init_value (`float`, *optional*, defaults to 2.6592):       ...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...bert", config=vision_text_config)     ```"""      model_type = "vision-text-dual-encoder"     sub_configs = {"...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `pretrained`

Occurrences: 1

Context: ...t-bert")      >>> # loading model and config from pretrained folder     >>> vision_text_config = VisionTextDua...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `projection_dim`

Occurrences: 5

Context: ...Config`] for more information.      Args:         projection_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... model, including its configuration     >>> model.save_pretrained("vit-bert")      >>> # loading model and config f...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `siglip_vision_model`

Occurrences: 1

Context: ...clip_vision_model": ChineseCLIPVisionConfig,     "siglip_vision_model": SiglipVisionConfig, }   class VisionTextDualEnc...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...      model_type = "vision-text-dual-encoder"     sub_configs = {"vision_config": AutoConfig, "text_config": Au...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `text`

Occurrences: 4

Context: ...ding to the     specified arguments, defining the text model and vision model configs.      Configuratio...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `text_config`

Occurrences: 12

Context: ....vision_config     >>> config_text = model.config.text_config      >>> # Saving the model, including its config...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `text_model_type`

Occurrences: 2

Context: ...el_type = vision_config.pop("model_type")         text_model_type = text_config.pop("model_type")          vision_c...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ..."          return cls(vision_config=vision_config.to_dict(), text_config=text_config.to_dict(), **kwargs)  ...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ments.      Examples:      ```python     >>> from transformers import ViTConfig, BertConfig, VisionTextDualEncod...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `vision_config`

Occurrences: 19

Context: ...onfiguration     >>> config_vision = model.config.vision_config     >>> config_text = model.config.text_config   ...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `vision_config_class`

Occurrences: 3

Context: ...del_type = text_config.pop("model_type")          vision_config_class = VISION_MODEL_CONFIGS.get(vision_model_type)    ...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `vision_model_type`

Occurrences: 3

Context: ... text_config = kwargs.pop("text_config")          vision_model_type = vision_config.pop("model_type")         text_mo...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

### `vision_text_config`

Occurrences: 2

Context: ...g model and config from pretrained folder     >>> vision_text_config = VisionTextDualEncoderConfig.from_pretrained("vi...

[View in documentation](configuration_vision_text_dual_encoder.py_docs.md)

