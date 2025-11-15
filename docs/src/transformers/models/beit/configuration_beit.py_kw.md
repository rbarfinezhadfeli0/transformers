# Keywords: configuration_beit.py

**File**: `src/transformers/models/beit/configuration_beit.py`
**Keywords extracted**: 53

---

## Keyword Index

### `BackboneConfigMixin`

Occurrences: 2

Context: ...TrainedConfig from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   cla...

[View in documentation](configuration_beit.py_docs.md)

### `BeitBackbone`

Occurrences: 2

Context: ... FPN as part of the backbone. Only relevant for [`BeitBackbone`].         reshape_hidden_states (`bool`, *option...

[View in documentation](configuration_beit.py_docs.md)

### `BeitConfig`

Occurrences: 4

Context: ...et_aligned_output_features_output_indices   class BeitConfig(BackboneConfigMixin, PreTrainedConfig):     r""" ...

[View in documentation](configuration_beit.py_docs.md)

### `BeitModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`BeitModel`]. It is used to instantiate an BEiT     model ac...

[View in documentation](configuration_beit.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...ion, use `out_indices` instead.",                 FutureWarning,             )             out_indices = kwargs.p...

[View in documentation](configuration_beit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_beit.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...port warnings  from ...configuration_utils import PreTrainedConfig from ...utils.backbone_utils import BackboneConfi...

[View in documentation](configuration_beit.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "beit"      def __init__(         self,         vocab_size=8192,         h...

[View in documentation](configuration_beit.py_docs.md)

### `add_fpn`

Occurrences: 4

Context: ...s defined in the `stage_names` attribute.         add_fpn (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_beit.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_probs_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_beit.py_docs.md)

### `auxiliary_channels`

Occurrences: 4

Context: ...cross-entropy loss of the auxiliary head.         auxiliary_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_beit.py_docs.md)

### `auxiliary_concat_input`

Occurrences: 4

Context: ...onal layers to use in the auxiliary head.         auxiliary_concat_input (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_beit.py_docs.md)

### `auxiliary_loss_weight`

Occurrences: 4

Context: ...to use an auxiliary head during training.         auxiliary_loss_weight (`float`, *optional*, defaults to 0.4):          ...

[View in documentation](configuration_beit.py_docs.md)

### `auxiliary_num_convs`

Occurrences: 4

Context: ...of channels to use in the auxiliary head.         auxiliary_num_convs (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_beit.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...ation_utils import PreTrainedConfig from ...utils.backbone_utils import BackboneConfigMixin, get_aligned_output_fe...

[View in documentation](configuration_beit.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...reshape the feature maps to 4D tensors of shape `(batch_size, hidden_size, height, width)` in             case...

[View in documentation](configuration_beit.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... model configuration"""  import warnings  from ...configuration_utils import PreTrainedConfig from ...utils.backbone_ut...

[View in documentation](configuration_beit.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ... for large. Set 0 to disable layer scale.         drop_path_rate (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_beit.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`fl...

[View in documentation](configuration_beit.py_docs.md)

### `get_aligned_output_features_output_indices`

Occurrences: 2

Context: ....utils.backbone_utils import BackboneConfigMixin, get_aligned_output_features_output_indices   class BeitConfig(BackboneConfigMixin, PreTraine...

[View in documentation](configuration_beit.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_beit.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_beit.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ... be used during             pre-training.         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_beit.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 224):            ...

[View in documentation](configuration_beit.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_beit.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_beit.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_beit.py_docs.md)

### `layer_scale_init_value`

Occurrences: 4

Context: ...self-attention layers of the Transformer.         layer_scale_init_value (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_beit.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "beit"      def __init__(         self,        ...

[View in documentation](configuration_beit.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_beit.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_beit.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_beit.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...ction of the semantic segmentation model.         out_features (`list[str]`, *optional*):             If used as...

[View in documentation](configuration_beit.py_docs.md)

### `out_indices`

Occurrences: 8

Context: ... on how many stages the model has). If unset and `out_indices` is set, will default to the             correspo...

[View in documentation](configuration_beit.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_beit.py_docs.md)

### `pool_scales`

Occurrences: 4

Context: ... before applying the classification head.         pool_scales (`tuple[int]`, *optional*, defaults to `[1, 2, 3,...

[View in documentation](configuration_beit.py_docs.md)

### `reshape_hidden_states`

Occurrences: 4

Context: ...bone. Only relevant for [`BeitBackbone`].         reshape_hidden_states (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_beit.py_docs.md)

### `segmentation_indices`

Occurrences: 3

Context: ...     # handle backwards compatibility         if "segmentation_indices" in kwargs:             warnings.warn(           ...

[View in documentation](configuration_beit.py_docs.md)

### `semantic_loss_ignore_index`

Occurrences: 4

Context: ...he input before the classification layer.         semantic_loss_ignore_index (`int`, *optional*, defaults to 255):            ...

[View in documentation](configuration_beit.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ... be 3D tensors of shape `(batch_size,             seq_len, hidden_size)`. Only relevant for [`BeitBackbone`...

[View in documentation](configuration_beit.py_docs.md)

### `stage_names`

Occurrences: 5

Context: ... in the             same order as defined in the `stage_names` attribute.         out_indices (`list[int]`, *op...

[View in documentation](configuration_beit.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...bone`].      Example:      ```python     >>> from transformers import BeitConfig, BeitModel      >>> # Initializ...

[View in documentation](configuration_beit.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_beit.py_docs.md)

### `use_absolute_position_embeddings`

Occurrences: 4

Context: ...e a mask token for masked image modeling.         use_absolute_position_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_beit.py_docs.md)

### `use_auxiliary_head`

Occurrences: 4

Context: ...d Module applied on the last feature map.         use_auxiliary_head (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_beit.py_docs.md)

### `use_mask_token`

Occurrences: 4

Context: ...            The number of input channels.         use_mask_token (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_beit.py_docs.md)

### `use_mean_pooling`

Occurrences: 4

Context: ...ied in the main path of residual layers).         use_mean_pooling (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_beit.py_docs.md)

### `use_relative_position_bias`

Occurrences: 4

Context: ... BERT-style absolute position embeddings.         use_relative_position_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_beit.py_docs.md)

### `use_shared_relative_position_bias`

Occurrences: 4

Context: ... embeddings in the self-attention layers.         use_shared_relative_position_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_beit.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...tch16-224-pt22k) architecture.      Args:         vocab_size (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_beit.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...e License. """BEiT model configuration"""  import warnings  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_beit.py_docs.md)

