# Keywords: configuration_eomt.py

**File**: `src/transformers/models/eomt/configuration_eomt.py`
**Keywords extracted**: 38

---

## Keyword Index

### `EomtConfig`

Occurrences: 4

Context: ...nfiguration_utils import PreTrainedConfig   class EomtConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_eomt.py_docs.md)

### `EomtForUniversalSegmentation`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`EomtForUniversalSegmentation`]. It is used to instantiate an EoMT model     ac...

[View in documentation](configuration_eomt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...025 Mobile Perception Systems Lab at TU/e and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_eomt.py_docs.md)

### `LayerScale`

Occurrences: 1

Context: ...faults to 1.0):             Initial value for the LayerScale parameter.         drop_path_rate (`float`, *opti...

[View in documentation](configuration_eomt.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... the License.  from ...configuration_utils import PreTrainedConfig   class EomtConfig(PreTrainedConfig):     r"""   ...

[View in documentation](configuration_eomt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "eomt"      def __init__(         self,         hidden_size=1024,         ...

[View in documentation](configuration_eomt.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...used in the decoder or segmentation head.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_eomt.py_docs.md)

### `class_weight`

Occurrences: 4

Context: ... class in panoptic/instance segmentation.         class_weight (`float`, *optional*, defaults to 2.0):          ...

[View in documentation](configuration_eomt.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ons and # limitations under the License.  from ...configuration_utils import PreTrainedConfig   class EomtConfig(PreTra...

[View in documentation](configuration_eomt.py_docs.md)

### `dice_weight`

Occurrences: 4

Context: ...         Loss weight for mask prediction.         dice_weight (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](configuration_eomt.py_docs.md)

### `drop_path_rate`

Occurrences: 4

Context: ...itial value for the LayerScale parameter.         drop_path_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_eomt.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...hidden dimensionality to the hidden size.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_eomt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...tion (function or string) in the encoder.         hidden_dropout_prob (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_eomt.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_eomt.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...n used by the layer normalization layers.         image_size (`int`, *optional*, defaults to 640):            ...

[View in documentation](configuration_eomt.py_docs.md)

### `importance_sample_ratio`

Occurrences: 4

Context: ...used in point sampling for mask training.         importance_sample_ratio (`float`, *optional*, defaults to 0.75):         ...

[View in documentation](configuration_eomt.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ted layers in the embeddings and encoder.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_eomt.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_eomt.py_docs.md)

### `layerscale_value`

Occurrences: 4

Context: ...            The number of input channels.         layerscale_value (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_eomt.py_docs.md)

### `mask_weight`

Occurrences: 4

Context: ...  Loss weight for classification targets.         mask_weight (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](configuration_eomt.py_docs.md)

### `mlp_ratio`

Occurrences: 4

Context: ... attention heads in each attention layer.         mlp_ratio (`int`, *optional*, defaults to 4):             R...

[View in documentation](configuration_eomt.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...fig     >>> config = model.config     ```"""      model_type = "eomt"      def __init__(         self,        ...

[View in documentation](configuration_eomt.py_docs.md)

### `modular_eomt`

Occurrences: 2

Context: ...cally generated from src/transformers/models/eomt/modular_eomt.py. #               Do NOT edit this file manuall...

[View in documentation](configuration_eomt.py_docs.md)

### `no_object_weight`

Occurrences: 4

Context: ...ure blocks or stages in the architecture.         no_object_weight (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_eomt.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_eomt.py_docs.md)

### `num_blocks`

Occurrences: 4

Context: ...se the SwiGLU feedforward neural network.         num_blocks (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_eomt.py_docs.md)

### `num_channels`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         num_channels (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_eomt.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...nsionality of the hidden representations.         num_hidden_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_eomt.py_docs.md)

### `num_queries`

Occurrences: 4

Context: ...mple based on importance during training.         num_queries (`int`, *optional*, defaults to 200):            ...

[View in documentation](configuration_eomt.py_docs.md)

### `num_register_tokens`

Occurrences: 4

Context: ...ber of object queries in the Transformer.         num_register_tokens (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_eomt.py_docs.md)

### `num_upscale_blocks`

Occurrences: 4

Context: ...th rate (drop path) used during training.         num_upscale_blocks (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_eomt.py_docs.md)

### `oversample_ratio`

Occurrences: 4

Context: ...or mask loss computation during training.         oversample_ratio (`float`, *optional*, defaults to 3.0):          ...

[View in documentation](configuration_eomt.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...he size (resolution) of each input image.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_eomt.py_docs.md)

### `train_num_points`

Occurrences: 4

Context: ... Loss weight for the dice loss component.         train_num_points (`int`, *optional*, defaults to 12544):          ...

[View in documentation](configuration_eomt.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...   This file was automatically generated from src/transformers/models/eomt/modular_eomt.py. #               Do N...

[View in documentation](configuration_eomt.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_eomt.py_docs.md)

### `use_swiglu_ffn`

Occurrences: 4

Context: ...ility applied after attention projection.         use_swiglu_ffn (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_eomt.py_docs.md)

