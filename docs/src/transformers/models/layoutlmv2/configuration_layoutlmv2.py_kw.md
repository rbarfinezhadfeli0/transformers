# Keywords: configuration_layoutlmv2.py

**File**: `src/transformers/models/layoutlmv2/configuration_layoutlmv2.py`
**Keywords extracted**: 44

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `LayoutLMv2Config`

Occurrences: 4

Context: ...ctron2_available():     import detectron2   class LayoutLMv2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import is_detectron2_available, log...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   ```"""      model_type = "layoutlmv2"      def __init__(         self,         vocab_size=30522,         ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `build_resnet_fpn_backbone`

Occurrences: 1

Context: ...120, 58.395],             "MODEL.BACKBONE.NAME": "build_resnet_fpn_backbone",             "MODEL.FPN.IN_FEATURES": ["res2", "...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...se. """LayoutLMv2 model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import is_d...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `convert_sync_batchnorm`

Occurrences: 3

Context: ...l_2d_pos=256,         rel_2d_pos_bins=64,         convert_sync_batchnorm=True,         image_feature_pool_shape=[7, 7, 256...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `coordinate_size`

Occurrences: 4

Context: ... shape of the average-pooled feature map.         coordinate_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `detectron2`

Occurrences: 2

Context: ...pendency if is_detectron2_available():     import detectron2   class LayoutLMv2Config(PreTrainedConfig):     r...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `fast_qkv`

Occurrences: 4

Context: ... be used in the self-attention mechanism.         fast_qkv (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `get_cfg`

Occurrences: 1

Context: ...f):         detectron2_config = detectron2.config.get_cfg()         for k, v in self.detectron2_config_args...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `get_default_detectron2_config`

Occurrences: 2

Context: ...s if detectron2_config_args is not None else self.get_default_detectron2_config()         )      @classmethod     def get_default...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `get_detectron2_config`

Occurrences: 1

Context: ...RESNETS.STRIDE_IN_1X1": False,         }      def get_detectron2_config(self):         detectron2_config = detectron2.con...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._detectron2_available, logging   logger = logging.get_logger(__name__)   # soft dependency if is_detectron2_av...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 4

Context: ...nsion of the width and height embeddings.         has_relative_attention_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `has_spatial_attention_bias`

Occurrences: 4

Context: ...ion bias in the self-attention mechanism.         has_spatial_attention_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `has_visual_segment_embedding`

Occurrences: 4

Context: ...ion bias in the self-attention mechanism.         has_visual_segment_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...youtLMv2Model`] or [`TFLayoutLMv2Model`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `image_feature_pool_shape`

Occurrences: 4

Context: ...ion bins in the self-attention mechanism.         image_feature_pool_shape (`list[int]`, *optional*, defaults to [7, 7, 256]...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...l`] or             [`TFLayoutLMv2Model`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed when calling [`LayoutLMv2Model`] or [`TFL...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `is_detectron2_available`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import is_detectron2_available, logging   logger = logging.get_logger(__name__) ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         max_position_embeddings (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `max_rel_pos`

Occurrences: 4

Context: ...         large just in case (e.g., 1024).         max_rel_pos (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "layoutlmv2"      def __init__(         self,  ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...range=0.02,         layer_norm_eps=1e-12,         pad_token_id=0,         max_2d_position_embeddings=1024,      ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `rel_pos_bins`

Occurrences: 4

Context: ... be used in the self-attention mechanism.         rel_pos_bins (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `shape_size`

Occurrences: 4

Context: ...  Dimension of the coordinate embeddings.         shape_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `to_set`

Occurrences: 4

Context: ...            attributes = k.split(".")             to_set = detectron2_config             for attribute in ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...ts to 2):             The vocabulary size of the `token_type_ids` passed when calling [`LayoutLMv2Model`] or      ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...values.      Example:      ```python     >>> from transformers import LayoutLMv2Config, LayoutLMv2Model      >>>...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `type_vocab_size`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         type_vocab_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_layoutlmv2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 30522):          ...

[View in documentation](configuration_layoutlmv2.py_docs.md)

