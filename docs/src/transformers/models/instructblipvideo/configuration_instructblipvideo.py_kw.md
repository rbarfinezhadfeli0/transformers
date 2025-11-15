# Keywords: configuration_instructblipvideo.py

**File**: `src/transformers/models/instructblipvideo/configuration_instructblipvideo.py`
**Keywords extracted**: 58

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class I...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...S from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name_...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2024 HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `InstructBlipVideo`

Occurrences: 5

Context: ...deoVisionModel`]. It is used to     instantiate a InstructBlipVideo vision encoder according to the specified argumen...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `InstructBlipVideoConfig`

Occurrences: 8

Context: ...encoder_hidden_size = encoder_hidden_size   class InstructBlipVideoConfig(PreTrainedConfig):     r"""     [`InstructBlipVid...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `InstructBlipVideoForConditionalGeneration`

Occurrences: 4

Context: ...ation class to store the configuration of a     [`InstructBlipVideoForConditionalGeneration`]. It is used to instantiate a Instructblipvideo ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `InstructBlipVideoQFormerConfig`

Occurrences: 12

Context: ...dden_act         self.qkv_bias = qkv_bias   class InstructBlipVideoQFormerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `InstructBlipVideoVisionConfig`

Occurrences: 13

Context: ...g   logger = logging.get_logger(__name__)   class InstructBlipVideoVisionConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `InstructBlipVideoVisionModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`InstructBlipVideoVisionModel`]. It is used to     instantiate a InstructBlipVi...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `MODEL_FOR_CAUSAL_LM_MAPPING_NAMES`

Occurrences: 2

Context: ...edConfig from ...models.auto.modeling_auto import MODEL_FOR_CAUSAL_LM_MAPPING_NAMES from ...utils import logging from ..auto import C...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `PreTrainedConfig`

Occurrences: 12

Context: ...the License.   from ...configuration_utils import PreTrainedConfig from ...models.auto.modeling_auto import MODEL_FO...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=1408,         ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ... ```"""      model_type = "instructblipvideo"     attribute_map = {         "video_token_id": "video_token_index"...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...model_type = "instructblipvideo_vision_model"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ns and # limitations under the License.   from ...configuration_utils import PreTrainedConfig from ...models.auto.model...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `cross_attention_frequency`

Occurrences: 4

Context: ...     Token id used for padding sequences.         cross_attention_frequency (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `encoder_hidden_size`

Occurrences: 5

Context: ...ross-attention to the Transformer layers.         encoder_hidden_size (`int`, *optional*, defaults to 1408):           ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"gelu"` are supported. to 1e-5): The epsilon u...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort CONFIG_MAPPING, AutoConfig   logger = logging.get_logger(__name__)   class InstructBlipVideoVisionConfig(P...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1408):           ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...in MODEL_FOR_CAUSAL_LM_MAPPING_NAMES         self.initializer_factor = 1.0         self.initializer_range = 0.02      ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `initializer_range`

Occurrences: 9

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 1e-10):        ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling the model.         hidden_si...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `instructblipvideo_qformer`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "instructblipvideo_qformer"     base_config_key = "qformer_config"      def ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `instructblipvideo_vision_model`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "instructblipvideo_vision_model"     base_config_key = "vision_config"      def _...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 6144):           ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `layer_norm_eps`

Occurrences: 8

Context: ...e layer             normalization layers.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `logging`

Occurrences: 2

Context: ..._FOR_CAUSAL_LM_MAPPING_NAMES from ...utils import logging from ..auto import CONFIG_MAPPING, AutoConfig   l...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `model_type`

Occurrences: 5

Context: ... >>> configuration = model.config     ```"""      model_type = "instructblipvideo_vision_model"     base_confi...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...utils import PreTrainedConfig from ...models.auto.modeling_auto import MODEL_FOR_CAUSAL_LM_MAPPING_NAMES from ......

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `modular_instructblipvideo`

Occurrences: 2

Context: ...ed from src/transformers/models/instructblipvideo/modular_instructblipvideo.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 39):             ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `num_query_tokens`

Occurrences: 4

Context: ...d to initialize any [`PreTrainedConfig`].         num_query_tokens (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...n used by the layer normalization layers.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `qformer_config`

Occurrences: 16

Context: ...instructblipvideo_qformer"     base_config_key = "qformer_config"      def __init__(         self,         vocab_s...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... "video_token_id": "video_token_index",     }     sub_configs = {         "text_config": AutoConfig,         "q...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `text_config`

Occurrences: 16

Context: ...alize [`InstructBlipVideoQFormerConfig`].         text_config (`dict`, *optional*):             Dictionary of c...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `text_model_type`

Occurrences: 2

Context: ...  elif isinstance(text_config, dict):             text_model_type = text_config.get("model_type", "opt")           ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/instructblipvideo/modular_instructblipvide...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ...1e-10):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         qkv...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `use_decoder_only_language_model`

Occurrences: 1

Context: ...ize = self.vision_config.hidden_size         self.use_decoder_only_language_model = self.text_config.model_type in MODEL_FOR_CAUSAL...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `video_token_id`

Occurrences: 1

Context: ...instructblipvideo"     attribute_map = {         "video_token_id": "video_token_index",     }     sub_configs = { ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `video_token_index`

Occurrences: 5

Context: ...y tokens passed through the Transformer.          video_token_index (`int`, *optional*):             Token index of s...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `vision_config`

Occurrences: 16

Context: ...uctblipvideo_vision_model"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](configuration_instructblipvideo.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...h interleaved cross-attention.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_instructblipvideo.py_docs.md)

