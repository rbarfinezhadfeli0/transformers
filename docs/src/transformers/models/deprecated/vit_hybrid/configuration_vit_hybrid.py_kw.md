# Keywords: configuration_vit_hybrid.py

**File**: `src/transformers/models/deprecated/vit_hybrid/configuration_vit_hybrid.py`
**Keywords extracted**: 45

---

## Keyword Index

### `AutoBackbone`

Occurrences: 1

Context: ...*):             Keyword arguments to be passed to AutoBackbone when loading from a checkpoint             e.g. `...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `BitConfig`

Occurrences: 2

Context: ...ion_auto import CONFIG_MAPPING from ...bit import BitConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 2

Context: ...rt logging from ...auto.configuration_auto import CONFIG_MAPPING from ...bit import BitConfig   logger = logging.g...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `PreTrainedConfig`

Occurrences: 5

Context: ...iguration"""  from ....configuration_utils import PreTrainedConfig from ....utils import logging from ...auto.config...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...    if use_pretrained_backbone:             raise ValueError("Pretrained backbones are not supported yet.")   ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `ViTHybridConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class ViTHybridConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   ```"""      model_type = "vit-hybrid"      def __init__(         self,         backbone_config=None,     ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `backbone_config`

Occurrences: 22

Context: ...Config`] for more information.      Args:         backbone_config (`Union[dict[str, Any], PreTrainedConfig]`, *opti...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `backbone_config_class`

Occurrences: 3

Context: ... "model_type" in backbone_config:                 backbone_config_class = CONFIG_MAPPING[backbone_config["model_type"]]  ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `backbone_featmap_shape`

Occurrences: 4

Context: ...            The number of input channels.         backbone_featmap_shape (`list[int]`, *optional*, defaults to `[1, 1024, ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `backbone_kwargs`

Occurrences: 7

Context: ...rom the transformers             library.         backbone_kwargs (`dict`, *optional*):             Keyword argumen...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `configuration_auto`

Occurrences: 1

Context: ...Config from ....utils import logging from ...auto.configuration_auto import CONFIG_MAPPING from ...bit import BitConfi...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...e. """ViT Hybrid model configuration"""  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `embedding_dynamic_padding`

Occurrences: 1

Context: ...     "out_features": ["stage3"],                 "embedding_dynamic_padding": True,             }          if backbone_kwargs...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...G from ...bit import BitConfig   logger = logging.get_logger(__name__)   class ViTHybridConfig(PreTrainedConfi...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `global_padding`

Occurrences: 1

Context: ...             backbone_config = {                 "global_padding": "same",                 "layer_type": "bottlene...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...be specified if `backbone_config` is set.         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ...       "global_padding": "same",                 "layer_type": "bottleneck",                 "depths": [3, 4, ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging from ...auto.configuration_auto import CONFIG_MAP...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `model_type`

Occurrences: 4

Context: ... >>> configuration = model.config     ```"""      model_type = "vit-hybrid"      def __init__(         self,  ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...            "depths": [3, 4, 9],                 "out_features": ["stage3"],                 "embedding_dynamic_...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `out_indices`

Occurrences: 1

Context: ...hen loading from a checkpoint             e.g. `{'out_indices': (0, 1, 2, 3)}`. Cannot be specified if `backbon...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...hape of the feature maps of the backbone.         qkv_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...  self.qkv_bias = qkv_bias      @property     def sub_configs(self):         return (             {"backbone_co...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...corresponding pretrained weights from the timm or transformers library. If `use_pretrained_backbone`            ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 7

Context: ...bone to use when `backbone_config` is `None`. If `use_pretrained_backbone` is `True`, this             will load the corres...

[View in documentation](configuration_vit_hybrid.py_docs.md)

### `use_timm_backbone`

Occurrences: 4

Context: ... use pretrained weights for the backbone.         use_timm_backbone (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_vit_hybrid.py_docs.md)

