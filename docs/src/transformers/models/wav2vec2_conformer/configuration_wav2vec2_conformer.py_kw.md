# Keywords: configuration_wav2vec2_conformer.py

**File**: `src/transformers/models/wav2vec2_conformer/configuration_wav2vec2_conformer.py`
**Keywords extracted**: 83

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2022 The Fairseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.1):             The LayerDrop probability. See the [LayerDrop paper](see https:...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...port operator  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `SequenceClassification`

Occurrences: 1

Context: ...ze = output_hidden_size or hidden_size          # SequenceClassification-specific parameter. Feel free to ignore for other...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `SpecAugment`

Occurrences: 3

Context: ...efaults to `True`):             Whether to apply *SpecAugment* data augmentation to the outputs of the feature ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `SpeechEncoderDecoder`

Occurrences: 1

Context: ...   useful for warm-starting Wav2Vec2Conformer for SpeechEncoderDecoder models.         adapter_kernel_size (`int`, *opti...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...feat_extract_layers)         ):             raise ValueError(                 "Configuration for convolutional...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `Wav2Vec2ConformerConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class Wav2Vec2ConformerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."      model_type = "wav2vec2-conformer"      def __init__(         self,         vocab_size=None,         h...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         activation_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `adapter_kernel_size`

Occurrences: 4

Context: ...onformer for SpeechEncoderDecoder models.         adapter_kernel_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `adapter_stride`

Occurrences: 4

Context: .... Only relevant if `add_adapter is True`.         adapter_stride (`int`, *optional*, defaults to 2):             S...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `add_adapter`

Occurrences: 8

Context: ...ality of the *XVector* embedding vectors.         add_adapter (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `apply_spec_augment`

Occurrences: 6

Context: ...onvolutional positional embeddings layer.         apply_spec_augment (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...vations inside the fully connected layer.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...r_output_dim=512,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         add_adapter=Fa...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `classifier_proj_size`

Occurrences: 4

Context: ...Vec2ConformerForSequenceClassification`].         classifier_proj_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `codevector_dim`

Occurrences: 4

Context: ...egative samples for the contrastive loss.         codevector_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ion"""  import functools import operator  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `conformer_conv_dropout`

Occurrences: 4

Context: ...l depthwise 1D layer in Conformer blocks.         conformer_conv_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `contrastive_logits_temperature`

Occurrences: 4

Context: ...oups for product codevector quantization.         contrastive_logits_temperature (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `conv_bias`

Occurrences: 4

Context: ...tch the length of             *conv_dim*.         conv_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `conv_depthwise_kernel_size`

Occurrences: 4

Context: ...fines the maximum source input positions.         conv_depthwise_kernel_size (`int`, *optional*, defaults to 31):             ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `conv_dim`

Occurrences: 12

Context: ...ity for quantized feature encoder states.         conv_dim (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `conv_kernel`

Occurrences: 9

Context: ...nd has to match the length of *conv_dim*.         conv_kernel (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `conv_stride`

Occurrences: 10

Context: ...es the number of 1D convolutional layers.         conv_stride (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 4

Context: ...of the codebook diversity loss component.         ctc_loss_reduction (`str`, *optional*, defaults to `"sum"`):        ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 4

Context: ... instance of [`Wav2Vec2ConformerForCTC`].         ctc_zero_infinity (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `diversity_loss_weight`

Occurrences: 4

Context: ...e quantized and the transformer features.         diversity_loss_weight (`int`, *optional*, defaults to 0.1):            ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=0,         bos_token_id=1,         eos_token_id=2,         add_adapter=False,         adapter_ker...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `feat_extract_activation`

Occurrences: 4

Context: ...bility for output of the feature encoder.         feat_extract_activation (`str, `optional`, defaults to `"gelu"`):        ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `feat_extract_norm`

Occurrences: 4

Context: ...n used by the layer normalization layers.         feat_extract_norm (`str`, *optional*, defaults to `"group"`):      ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `feat_proj_dropout`

Occurrences: 4

Context: ... all 1D             convolutional layers.         feat_proj_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `feat_quantizer_dropout`

Occurrences: 5

Context: ... `"selu"` and `"gelu_new"` are supported.         feat_quantizer_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `feature_axis`

Occurrences: 2

Context: ...sking procedure generates ''mask_feature_prob*len(feature_axis)/mask_time_length'' independent masks over       ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `final_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         final_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `functools`

Occurrences: 2

Context: ..."Wav2Vec2Conformer model configuration"""  import functools import operator  from ...configuration_utils impo...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout (`float`,...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class Wav2Vec2ConformerConfig(PreTrai...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...    method of [`Wav2Vec2ConformerModel`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...1909.11556) for more             details.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be             represented by the `inputs_ids` passed when calling [`Wav2Vec2ConformerModel`]. ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `inputs_to_logits_ratio`

Occurrences: 1

Context: ...t_dim = xvector_output_dim      @property     def inputs_to_logits_ratio(self):         return functools.reduce(operator.m...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-12):        ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class W...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `mask_feature_length`

Occurrences: 8

Context: ...           The minimum number of masks of length `mask_feature_length` generated along the time axis, each time step,  ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 5

Context: ...th of vector span along the feature axis.         mask_feature_min_masks (`int`, *optional*, defaults to 0),:             ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `mask_feature_prob`

Occurrences: 9

Context: ...s, each time step,             irrespectively of `mask_feature_prob`. Only relevant if ''mask_time_prob*len(time_axis...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `mask_time_length`

Occurrences: 8

Context: ...ocedure generates ''mask_time_prob*len(time_axis)/mask_time_length'' independent masks over the axis. If            ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `mask_time_min_masks`

Occurrences: 5

Context: ...ength of vector span along the time axis.         mask_time_min_masks (`int`, *optional*, defaults to 2),:             ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `mask_time_prob`

Occurrences: 7

Context: ...ttps://huggingface.co/papers/1904.08779).         mask_time_prob (`float`, *optional*, defaults to 0.05):         ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `max_source_positions`

Occurrences: 4

Context: ..., defines the size of the embedding base.         max_source_positions (`int`, *optional*, defaults to 5000):           ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "wav2vec2-conformer"      def __init__(        ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `num_adapter_layers`

Occurrences: 4

Context: .... Only relevant if `add_adapter is True`.         num_adapter_layers (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `num_codevector_groups`

Occurrences: 4

Context: ...es in each quantization codebook (group).         num_codevector_groups (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `num_codevectors_per_group`

Occurrences: 4

Context: ...feature_length < mask_feature_min_masks''         num_codevectors_per_group (`int`, *optional*, defaults to 320):            ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 4

Context: ... positional             embeddings layer.         num_conv_pos_embedding_groups (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 4

Context: ... the 1D convolutional layers have a bias.         num_conv_pos_embeddings (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 4

Context: ...oups = num_conv_pos_embedding_groups         self.num_feat_extract_layers = len(self.conv_dim)         self.num_hidden_laye...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `num_negatives`

Occurrences: 4

Context: ...ure encoder that's used by the quantizer.         num_negatives (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `operator`

Occurrences: 2

Context: ...r model configuration"""  import functools import operator  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `output_hidden_size`

Occurrences: 4

Context: ...ant if `add_adapter is             True`.         output_hidden_size (`int`, *optional*):             Dimensionality o...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...3, 1, 1),         xvector_output_dim=512,         pad_token_id=0,         bos_token_id=1,         eos_token_id=2...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `position_embeddings_type`

Occurrences: 4

Context: ...ant             if `add_adapter is True`.         position_embeddings_type (`str`, *optional*, defaults to `"relative"`):   ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `prob_vector_start`

Occurrences: 2

Context: ...e             masked, *mask_time_prob* should be `prob_vector_start*mask_time_length`. Note that overlap may decrease...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `proj_codevector_dim`

Occurrences: 4

Context: ...onality of the quantized feature vectors.         proj_codevector_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `rotary_embedding_base`

Occurrences: 4

Context: ...o relative position embedding is applied.         rotary_embedding_base (`int`, *optional*, defaults to 10000):          ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `tdnn_dilation`

Occurrences: 5

Context: ...l* has to match the length of *tdnn_dim*.         tdnn_dilation (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `tdnn_dim`

Occurrences: 7

Context: ...re token mean-pooling for classification.         tdnn_dim (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `tdnn_kernel`

Occurrences: 5

Context: ...dim* defines the number of *TDNN* layers.         tdnn_kernel (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `time_axis`

Occurrences: 2

Context: ...         procedure generates ''mask_time_prob*len(time_axis)/mask_time_length'' independent masks over the ax...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...blocks.      Example:      ```python     >>> from transformers import Wav2Vec2ConformerConfig, Wav2Vec2Conformer...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 4

Context: ...          of [`Wav2Vec2ConformerForCTC`].         use_weighted_layer_sum (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*):             Vocabulary size ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

### `xvector_output_dim`

Occurrences: 4

Context: ...n* has to match the length of *tdnn_dim*.         xvector_output_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_wav2vec2_conformer.py_docs.md)

