# Keywords: configuration_hubert.py

**File**: `src/transformers/models/hubert/configuration_hubert.py`
**Keywords extracted**: 66

---

## Keyword Index

### `HubertConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class HubertConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_hubert.py_docs.md)

### `HubertForSequenceClassification`

Occurrences: 1

Context: ... relevant when using an             instance of [`HubertForSequenceClassification`].         classifier_proj_size (`int`, *optional...

[View in documentation](configuration_hubert.py_docs.md)

### `HubertModel`

Occurrences: 5

Context: ...iguration class to store the configuration of a [`HubertModel`]. It is used to instantiate an     Hubert model ...

[View in documentation](configuration_hubert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The Fairseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_hubert.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.1):             The LayerDrop probability. See the [LayerDrop paper](see https:...

[View in documentation](configuration_hubert.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...defaults to `True`):             Whether to apply LayerNorm to the output of the feature encoder.         fea...

[View in documentation](configuration_hubert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port operator  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_hubert.py_docs.md)

### `SpecAugment`

Occurrences: 3

Context: ...efaults to `True`):             Whether to apply *SpecAugment* data augmentation to the outputs of the feature ...

[View in documentation](configuration_hubert.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...feat_extract_layers)         ):             raise ValueError(                 "Configuration for convolutional...

[View in documentation](configuration_hubert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ig     ```"""      model_type = "hubert"      def __init__(         self,         vocab_size=32,         hid...

[View in documentation](configuration_hubert.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         activation_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_hubert.py_docs.md)

### `apply_spec_augment`

Occurrences: 6

Context: ...ing layer norm after the attention layer.         apply_spec_augment (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_hubert.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...vations inside the fully connected layer.         attention_dropout(`float`, *optional*, defaults to 0.1):           ...

[View in documentation](configuration_hubert.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...er_proj_size=256,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         **kwargs,     ...

[View in documentation](configuration_hubert.py_docs.md)

### `classifier_proj_size`

Occurrences: 4

Context: ...e of [`HubertForSequenceClassification`].         classifier_proj_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_hubert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ion"""  import functools import operator  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_hubert.py_docs.md)

### `conv_bias`

Occurrences: 4

Context: ...tch the length of             *conv_dim*.         conv_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_hubert.py_docs.md)

### `conv_dim`

Occurrences: 12

Context: ... `"selu"` and `"gelu_new"` are supported.         conv_dim (`tuple[int]`, *optional*, defaults to `(512, 512...

[View in documentation](configuration_hubert.py_docs.md)

### `conv_kernel`

Occurrences: 9

Context: ...nd has to match the length of *conv_dim*.         conv_kernel (`tuple[int]`, *optional*, defaults to `(10, 3, 3...

[View in documentation](configuration_hubert.py_docs.md)

### `conv_pos`

Occurrences: 1

Context: ...ether to use batch norm instead of weight norm in conv_pos         do_stable_layer_norm (`bool`, *optional*,...

[View in documentation](configuration_hubert.py_docs.md)

### `conv_pos_batch_norm`

Occurrences: 4

Context: ...onvolutional positional embeddings layer.         conv_pos_batch_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_hubert.py_docs.md)

### `conv_stride`

Occurrences: 10

Context: ...es the number of 1D convolutional layers.         conv_stride (`tuple[int]`, *optional*, defaults to `(5, 2, 2,...

[View in documentation](configuration_hubert.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 4

Context: ...feature_length < mask_feature_min_masks''         ctc_loss_reduction (`str`, *optional*, defaults to `"sum"`):        ...

[View in documentation](configuration_hubert.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 4

Context: ...            instance of [`HubertForCTC`].         ctc_zero_infinity (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_hubert.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 6

Context: ...h norm instead of weight norm in conv_pos         do_stable_layer_norm (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_hubert.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         **kwargs,     ):         super().__ini...

[View in documentation](configuration_hubert.py_docs.md)

### `feat_extract_activation`

Occurrences: 4

Context: ...orm to the output of the feature encoder.         feat_extract_activation (`str, `optional`, defaults to `"gelu"`):        ...

[View in documentation](configuration_hubert.py_docs.md)

### `feat_extract_norm`

Occurrences: 4

Context: ...n used by the layer normalization layers.         feat_extract_norm (`str`, *optional*, defaults to `"group"`):      ...

[View in documentation](configuration_hubert.py_docs.md)

### `feat_proj_dropout`

Occurrences: 4

Context: ... all 1D             convolutional layers.         feat_proj_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_hubert.py_docs.md)

### `feat_proj_layer_norm`

Occurrences: 4

Context: ...bility for output of the feature encoder.         feat_proj_layer_norm (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_hubert.py_docs.md)

### `feature_axis`

Occurrences: 2

Context: ...sking procedure generates ''mask_feature_prob*len(feature_axis)/mask_time_length'' independent masks over       ...

[View in documentation](configuration_hubert.py_docs.md)

### `final_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         final_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_hubert.py_docs.md)

### `functools`

Occurrences: 2

Context: ...License. """Hubert model configuration"""  import functools import operator  from ...configuration_utils impo...

[View in documentation](configuration_hubert.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout(`float`, ...

[View in documentation](configuration_hubert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class HubertConfig(PreTrainedConfig):...

[View in documentation](configuration_hubert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_hubert.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout(`float`, *optional*, defaults to 0.1):           ...

[View in documentation](configuration_hubert.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...to the forward method of [`HubertModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_hubert.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...1909.11556) for more             details.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_hubert.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`HubertModel`]. Vocabulary ...

[View in documentation](configuration_hubert.py_docs.md)

### `inputs_to_logits_ratio`

Occurrences: 1

Context: ...finity = ctc_zero_infinity      @property     def inputs_to_logits_ratio(self):         return functools.reduce(operator.m...

[View in documentation](configuration_hubert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_hubert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_hubert.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class H...

[View in documentation](configuration_hubert.py_docs.md)

### `mask_feature_length`

Occurrences: 8

Context: ...           The minimum number of masks of length `mask_feature_length` generated along the time axis, each time step,  ...

[View in documentation](configuration_hubert.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 5

Context: ...th of vector span along the feature axis.         mask_feature_min_masks (`int`, *optional*, defaults to 0),:             ...

[View in documentation](configuration_hubert.py_docs.md)

### `mask_feature_prob`

Occurrences: 9

Context: ...s, each time step,             irrespectively of `mask_feature_prob`. Only relevant if ''mask_time_prob*len(time_axis...

[View in documentation](configuration_hubert.py_docs.md)

### `mask_time_length`

Occurrences: 8

Context: ...ocedure generates ''mask_time_prob*len(time_axis)/mask_time_length'' independent masks over the axis. If            ...

[View in documentation](configuration_hubert.py_docs.md)

### `mask_time_min_masks`

Occurrences: 5

Context: ...ength of vector span along the time axis.         mask_time_min_masks (`int`, *optional*, defaults to 2),:             ...

[View in documentation](configuration_hubert.py_docs.md)

### `mask_time_prob`

Occurrences: 7

Context: ...ttps://huggingface.co/papers/1904.08779).         mask_time_prob (`float`, *optional*, defaults to 0.05):         ...

[View in documentation](configuration_hubert.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "hubert"      def __init__(         self,      ...

[View in documentation](configuration_hubert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_hubert.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 4

Context: ... positional             embeddings layer.         num_conv_pos_embedding_groups (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_hubert.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 4

Context: ... the 1D convolutional layers have a bias.         num_conv_pos_embeddings (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_hubert.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 4

Context: ...pos_batch_norm = conv_pos_batch_norm         self.num_feat_extract_layers = len(self.conv_dim)         self.num_hidden_laye...

[View in documentation](configuration_hubert.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_hubert.py_docs.md)

### `operator`

Occurrences: 2

Context: ...t model configuration"""  import functools import operator  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_hubert.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...=False,         classifier_proj_size=256,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2...

[View in documentation](configuration_hubert.py_docs.md)

### `prob_vector_start`

Occurrences: 2

Context: ...e             masked, *mask_time_prob* should be `prob_vector_start*mask_time_length`. Note that overlap may decrease...

[View in documentation](configuration_hubert.py_docs.md)

### `time_axis`

Occurrences: 2

Context: ...         procedure generates ''mask_time_prob*len(time_axis)/mask_time_length'' independent masks over the ax...

[View in documentation](configuration_hubert.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...cation.      Example:      ```python     >>> from transformers import HubertModel, HubertConfig      >>> # Initi...

[View in documentation](configuration_hubert.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_hubert.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 4

Context: ...instance             of [`HubertForCTC`].         use_weighted_layer_sum (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_hubert.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_hubert.py_docs.md)

