# Keywords: configuration_vision_encoder_decoder.py

**File**: `src/transformers/models/vision_encoder_decoder/configuration_vision_encoder_decoder.py`
**Keywords extracted**: 35

---

## Keyword Index

### `AutoConfig`

Occurrences: 5

Context: ...ort logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `BertConfig`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import BertConfig, ViTConfig, VisionEncoderDecoderConfig, VisionEnc...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `PreTrainedConfig`

Occurrences: 9

Context: ... the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logging from ..auto.configur...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...rgs or "decoder" not in kwargs:             raise ValueError(                 f"A configuration of type {self....

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `VisionEncoderDecoderConfig`

Occurrences: 8

Context: ...g   logger = logging.get_logger(__name__)   class VisionEncoderDecoderConfig(PreTrainedConfig):     r"""     [`VisionEncoderDe...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 4

Context: ...ation class to store the configuration of a     [`VisionEncoderDecoderModel`]. It is used to instantiate a Vision-Encoder-Tex...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig}     has_no_defaults_at_init = True      def __init__(self, **kwargs):         super().__init__(**kwarg...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `add_cross_attention`

Occurrences: 3

Context: ..._decoder.is_decoder = True     >>> config_decoder.add_cross_attention = True      >>> # Saving the model, including its...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `config_decoder`

Occurrences: 5

Context: ...tion     >>> config_encoder = ViTConfig()     >>> config_decoder = BertConfig()      >>> config = VisionEncoderDec...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `config_encoder`

Occurrences: 3

Context: ...ializing a ViT & BERT style configuration     >>> config_encoder = ViTConfig()     >>> config_decoder = BertConfig...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...edConfig from ...utils import logging from ..auto.configuration_auto import AutoConfig   logger = logging.get_logger(_...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `decoder_config`

Occurrences: 8

Context: ...l_type = encoder_config.pop("model_type")         decoder_config = kwargs.pop("decoder")         decoder_model_typ...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `decoder_model_type`

Occurrences: 2

Context: ...   decoder_config = kwargs.pop("decoder")         decoder_model_type = decoder_config.pop("model_type")          self....

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `encoder_config`

Occurrences: 5

Context: ...passed, but only {kwargs}"             )          encoder_config = kwargs.pop("encoder")         encoder_model_typ...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `encoder_decoder_config`

Occurrences: 2

Context: ...g model and config from pretrained folder     >>> encoder_decoder_config = VisionEncoderDecoderConfig.from_pretrained("my-...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `encoder_model_type`

Occurrences: 2

Context: ...   encoder_config = kwargs.pop("encoder")         encoder_model_type = encoder_config.pop("model_type")         decode...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `for_model`

Occurrences: 2

Context: ...("model_type")          self.encoder = AutoConfig.for_model(encoder_model_type, **encoder_config)         sel...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `from_encoder_decoder_configs`

Occurrences: 2

Context: ...ig()      >>> config = VisionEncoderDecoderConfig.from_encoder_decoder_configs(config_encoder, config_decoder)      >>> # Initia...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...coder_decoder_config = VisionEncoderDecoderConfig.from_pretrained("my-model")     >>> model = VisionEncoderDecoderM...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_auto import AutoConfig   logger = logging.get_logger(__name__)   class VisionEncoderDecoderConfig(PreT...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `has_no_defaults_at_init`

Occurrences: 1

Context: ..."encoder": AutoConfig, "decoder": AutoConfig}     has_no_defaults_at_init = True      def __init__(self, **kwargs):        ...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...ecoder config to causal lm     >>> config_decoder.is_decoder = True     >>> config_decoder.add_cross_attention...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...ecoder_model_type, **decoder_config)         self.is_encoder_decoder = True      @classmethod     def from_encoder_dec...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging from ..auto.configuration_auto import AutoConfig ...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...", config=encoder_decoder_config)     ```"""      model_type = "vision-encoder-decoder"     sub_configs = {"en...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `pretrained`

Occurrences: 1

Context: ...-model")      >>> # loading model and config from pretrained folder     >>> encoder_decoder_config = VisionEnc...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ... model, including its configuration     >>> model.save_pretrained("my-model")      >>> # loading model and config f...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...""      model_type = "vision-encoder-decoder"     sub_configs = {"encoder": AutoConfig, "decoder": AutoConfig} ...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...= True          return cls(encoder=encoder_config.to_dict(), decoder=decoder_config.to_dict(), **kwargs)   ...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...onfig.      Examples:      ```python     >>> from transformers import BertConfig, ViTConfig, VisionEncoderDecode...

[View in documentation](configuration_vision_encoder_decoder.py_docs.md)

