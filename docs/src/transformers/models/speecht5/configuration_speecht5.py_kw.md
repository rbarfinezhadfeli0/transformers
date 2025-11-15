# Keywords: configuration_speecht5.py

**File**: `src/transformers/models/speecht5/configuration_speecht5.py`
**Keywords extracted**: 98

---

## Keyword Index

### `HiFi`

Occurrences: 1

Context: ...Model`]. It is used to instantiate     a SpeechT5 HiFi-GAN vocoder model according to the specified argu...

[View in documentation](configuration_speecht5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... The Fairseq Authors, Microsoft Research, and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_speecht5.py_docs.md)

### `LayerDrop`

Occurrences: 4

Context: ...t`, *optional*, defaults to 0.1):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_speecht5.py_docs.md)

### `PreTrainedConfig`

Occurrences: 7

Context: ...port operator  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_speecht5.py_docs.md)

### `SpecAugment`

Occurrences: 3

Context: ...efaults to `True`):             Whether to apply *SpecAugment* data augmentation to the outputs of the speech e...

[View in documentation](configuration_speecht5.py_docs.md)

### `SpeechT5Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class SpeechT5Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_speecht5.py_docs.md)

### `SpeechT5HifiGan`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import SpeechT5HifiGan, SpeechT5HifiGanConfig      >>> # Initializing a ...

[View in documentation](configuration_speecht5.py_docs.md)

### `SpeechT5HifiGanConfig`

Occurrences: 4

Context: ...reduce(operator.mul, self.conv_stride, 1)   class SpeechT5HifiGanConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_speecht5.py_docs.md)

### `SpeechT5Model`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`SpeechT5Model`]. It is used to instantiate a     SpeechT5 model...

[View in documentation](configuration_speecht5.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...feat_extract_layers)         ):             raise ValueError(                 "Configuration for convolutional...

[View in documentation](configuration_speecht5.py_docs.md)

### `__init__`

Occurrences: 4

Context: ..., "num_hidden_layers": "encoder_layers"}      def __init__(         self,         vocab_size=81,         hid...

[View in documentation](configuration_speecht5.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `apply_spec_augment`

Occurrences: 6

Context: ...onvolutional positional embeddings layer.         apply_spec_augment (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_speecht5.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...onfig     ```"""      model_type = "speecht5"     attribute_map = {"num_attention_heads": "encoder_attention_head...

[View in documentation](configuration_speecht5.py_docs.md)

### `bos_token_id`

Occurrences: 3

Context: ...ture_min_masks=0,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         decoder_start_...

[View in documentation](configuration_speecht5.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...ion"""  import functools import operator  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_speecht5.py_docs.md)

### `conv_bias`

Occurrences: 4

Context: ...tch the length of             *conv_dim*.         conv_bias (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_speecht5.py_docs.md)

### `conv_dim`

Occurrences: 12

Context: ... `"selu"` and `"gelu_new"` are supported.         conv_dim (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_speecht5.py_docs.md)

### `conv_kernel`

Occurrences: 9

Context: ...tch the length of             *conv_dim*.         conv_kernel (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_speecht5.py_docs.md)

### `conv_stride`

Occurrences: 10

Context: ...es the number of 1D convolutional layers.         conv_stride (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_speecht5.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...):             Scale embeddings by diving by sqrt(d_model).         feat_extract_norm (`str`, *optional*, d...

[View in documentation](configuration_speecht5.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer decoder.         decoder_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_speecht5.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_speecht5.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...orward) layer in the Transformer decoder.         decoder_layerdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...1909.11556)             for more details.         decoder_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_speecht5.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...  bos_token_id=0,         eos_token_id=2,         decoder_start_token_id=2,         num_mel_bins=80,         speech_decode...

[View in documentation](configuration_speecht5.py_docs.md)

### `encoder_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         encoder_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_speecht5.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         encoder_ffn_dim (`int`, *optional*, defaults to 3072):           ...

[View in documentation](configuration_speecht5.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...orward) layer in the Transformer encoder.         encoder_layerdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ... the encoder layers and the pooler layer.         encoder_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](configuration_speecht5.py_docs.md)

### `encoder_max_relative_position`

Occurrences: 4

Context: ... that this model might ever be used with.         encoder_max_relative_position (`int`, *optional*, defaults to 160):            ...

[View in documentation](configuration_speecht5.py_docs.md)

### `eos_token_id`

Occurrences: 3

Context: ...  pad_token_id=1,         bos_token_id=0,         eos_token_id=2,         decoder_start_token_id=2,         num_...

[View in documentation](configuration_speecht5.py_docs.md)

### `feat_extract_activation`

Occurrences: 4

Context: ...for output of the speech encoder pre-net.         feat_extract_activation (`str, `optional`, defaults to `"gelu"`):        ...

[View in documentation](configuration_speecht5.py_docs.md)

### `feat_extract_norm`

Occurrences: 4

Context: ...le embeddings by diving by sqrt(d_model).         feat_extract_norm (`str`, *optional*, defaults to `"group"`):      ...

[View in documentation](configuration_speecht5.py_docs.md)

### `feat_proj_dropout`

Occurrences: 4

Context: ... all 1D             convolutional layers.         feat_proj_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `feature_axis`

Occurrences: 2

Context: ...sking procedure generates ''mask_feature_prob*len(feature_axis)/mask_time_length'' independent masks over       ...

[View in documentation](configuration_speecht5.py_docs.md)

### `functools`

Occurrences: 2

Context: ...cense. """SpeechT5 model configuration"""  import functools import operator  from ...configuration_utils impo...

[View in documentation](configuration_speecht5.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         positional_dropout (`flo...

[View in documentation](configuration_speecht5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class SpeechT5Config(PreTrainedConfig...

[View in documentation](configuration_speecht5.py_docs.md)

### `guided_attention_loss_num_heads`

Occurrences: 4

Context: ...ention loss while training the TTS model.         guided_attention_loss_num_heads (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_speecht5.py_docs.md)

### `guided_attention_loss_scale`

Occurrences: 4

Context: ...dard deviation for guided attention loss.         guided_attention_loss_scale (`float`, *optional*, defaults to 10.0):         ...

[View in documentation](configuration_speecht5.py_docs.md)

### `guided_attention_loss_sigma`

Occurrences: 4

Context: ... loss to all             attention heads.         guided_attention_loss_sigma (`float`, *optional*, defaults to 0.4):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...1909.11556)             for more details.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](configuration_speecht5.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ...ty for the text position encoding layers.         hidden_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... the forward method of [`SpeechT5Model`].         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_speecht5.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...vations inside the fully connected layer.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_speecht5.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by             the `inputs_ids` passed to the forward method of [`SpeechT5Model`...

[View in documentation](configuration_speecht5.py_docs.md)

### `inputs_to_logits_ratio`

Occurrences: 1

Context: ...oken_id,             **kwargs,         )      def inputs_to_logits_ratio(self):         return functools.reduce(operator.m...

[View in documentation](configuration_speecht5.py_docs.md)

### `is_encoder_decoder`

Occurrences: 5

Context: ..._loss_scale=10.0,         use_cache=True,         is_encoder_decoder=True,         **kwargs,     ):         self.vocab...

[View in documentation](configuration_speecht5.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-5):         ...

[View in documentation](configuration_speecht5.py_docs.md)

### `leaky_relu_slope`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         leaky_relu_slope (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_speecht5.py_docs.md)

### `mask_feature_length`

Occurrences: 8

Context: ...           The minimum number of masks of length `mask_feature_length` generated along the time axis, each time step,  ...

[View in documentation](configuration_speecht5.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 5

Context: ...th of vector span along the feature axis.         mask_feature_min_masks (`int`, *optional*, defaults to 0),:             ...

[View in documentation](configuration_speecht5.py_docs.md)

### `mask_feature_prob`

Occurrences: 9

Context: ...s, each time step,             irrespectively of `mask_feature_prob`. Only relevant if ''mask_time_prob*len(time_axis...

[View in documentation](configuration_speecht5.py_docs.md)

### `mask_time_length`

Occurrences: 8

Context: ...ocedure generates ''mask_time_prob*len(time_axis)/mask_time_length'' independent masks over the axis. If            ...

[View in documentation](configuration_speecht5.py_docs.md)

### `mask_time_min_masks`

Occurrences: 5

Context: ...ength of vector span along the time axis.         mask_time_min_masks (`int`, *optional*, defaults to 2),:             ...

[View in documentation](configuration_speecht5.py_docs.md)

### `mask_time_prob`

Occurrences: 7

Context: ...ttps://huggingface.co/papers/1904.08779).         mask_time_prob (`float`, *optional*, defaults to 0.05):         ...

[View in documentation](configuration_speecht5.py_docs.md)

### `max_speech_positions`

Occurrences: 4

Context: ...ion factor for the speech decoder inputs.         max_speech_positions (`int`, *optional*, defaults to 4000):           ...

[View in documentation](configuration_speecht5.py_docs.md)

### `max_text_positions`

Occurrences: 4

Context: ... that this model might ever be used with.         max_text_positions (`int`, *optional*, defaults to 450):            ...

[View in documentation](configuration_speecht5.py_docs.md)

### `model_in_dim`

Occurrences: 4

Context: ...Config`] for more information.      Args:         model_in_dim (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_speecht5.py_docs.md)

### `model_type`

Occurrences: 2

Context: ... >>> configuration = model.config     ```"""      model_type = "speecht5"     attribute_map = {"num_attention_...

[View in documentation](configuration_speecht5.py_docs.md)

### `normalize_before`

Occurrences: 4

Context: ... slope used by the leaky ReLU activation.         normalize_before (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_speecht5.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...    model_type = "speecht5"     attribute_map = {"num_attention_heads": "encoder_attention_heads", "num_hidden_layers":...

[View in documentation](configuration_speecht5.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 4

Context: ... positional             embeddings layer.         num_conv_pos_embedding_groups (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_speecht5.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 4

Context: ... the 1D convolutional layers have a bias.         num_conv_pos_embeddings (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_speecht5.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 4

Context: ...oups = num_conv_pos_embedding_groups         self.num_feat_extract_layers = len(self.conv_dim)          if (             (l...

[View in documentation](configuration_speecht5.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...num_attention_heads": "encoder_attention_heads", "num_hidden_layers": "encoder_layers"}      def __init__(         se...

[View in documentation](configuration_speecht5.py_docs.md)

### `num_mel_bins`

Occurrences: 4

Context: ...feature_length < mask_feature_min_masks''         num_mel_bins (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_speecht5.py_docs.md)

### `operator`

Occurrences: 2

Context: ...5 model configuration"""  import functools import operator  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_speecht5.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...gth=10,         mask_feature_min_masks=0,         pad_token_id=1,         bos_token_id=0,         eos_token_id=2...

[View in documentation](configuration_speecht5.py_docs.md)

### `positional_dropout`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         positional_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `prob_vector_start`

Occurrences: 2

Context: ...e             masked, *mask_time_prob* should be `prob_vector_start*mask_time_length`. Note that overlap may decrease...

[View in documentation](configuration_speecht5.py_docs.md)

### `reduction_factor`

Occurrences: 4

Context: ...y for the speech decoder post-net layers.         reduction_factor (`int`, *optional*, defaults to 2):             S...

[View in documentation](configuration_speecht5.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 4

Context: ...ve field             fusion (MRF) module.         resblock_dilation_sizes (`tuple[tuple[int]]` or `list[list[int]]`, *optio...

[View in documentation](configuration_speecht5.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 4

Context: ...e length of             *upsample_rates*.         resblock_kernel_sizes (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_speecht5.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...cy bins in the input log-mel spectrogram.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...n used by the layer normalization layers.         scale_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_speecht5.py_docs.md)

### `speaker_embedding_dim`

Occurrences: 4

Context: ...ty for the speech decoder pre-net layers.         speaker_embedding_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_speecht5.py_docs.md)

### `speech_decoder_postnet_dropout`

Occurrences: 4

Context: ... channels in the speech decoder post-net.         speech_decoder_postnet_dropout (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `speech_decoder_postnet_kernel`

Occurrences: 4

Context: ...he layers in the speech decoder post-net.         speech_decoder_postnet_kernel (`int`, *optional*, defaults to 5):             N...

[View in documentation](configuration_speecht5.py_docs.md)

### `speech_decoder_postnet_layers`

Occurrences: 4

Context: ...ality of the *XVector* embedding vectors.         speech_decoder_postnet_layers (`int`, *optional*, defaults to 5):             N...

[View in documentation](configuration_speecht5.py_docs.md)

### `speech_decoder_postnet_units`

Occurrences: 4

Context: ...of layers in the speech decoder post-net.         speech_decoder_postnet_units (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_speecht5.py_docs.md)

### `speech_decoder_prenet_dropout`

Occurrences: 4

Context: ...the layers in the speech decoder pre-net.         speech_decoder_prenet_dropout (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_speecht5.py_docs.md)

### `speech_decoder_prenet_layers`

Occurrences: 4

Context: ... used in the [`SpeechT5Processor`] class.         speech_decoder_prenet_layers (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_speecht5.py_docs.md)

### `speech_decoder_prenet_units`

Occurrences: 4

Context: ... of layers in the speech decoder pre-net.         speech_decoder_prenet_units (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_speecht5.py_docs.md)

### `time_axis`

Occurrences: 2

Context: ...         procedure generates ''mask_time_prob*len(time_axis)/mask_time_length'' independent masks over the ax...

[View in documentation](configuration_speecht5.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...odels).      Example:      ```python     >>> from transformers import SpeechT5Model, SpeechT5Config      >>> # I...

[View in documentation](configuration_speecht5.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_speecht5.py_docs.md)

### `upsample_initial_channel`

Occurrences: 4

Context: ...ll be generated, expressed in hertz (Hz).         upsample_initial_channel (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_speecht5.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 6

Context: ...ayers and has to match the length of             *upsample_kernel_sizes*.         upsample_kernel_sizes (`tuple[int]` or ...

[View in documentation](configuration_speecht5.py_docs.md)

### `upsample_rates`

Occurrences: 6

Context: ...put channels into the upsampling network.         upsample_rates (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_speecht5.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...ed attention loss (also known as lambda).         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_speecht5.py_docs.md)

### `use_guided_attention_loss`

Occurrences: 4

Context: ...lative position embedding in the encoder.         use_guided_attention_loss (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_speecht5.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 81):             ...

[View in documentation](configuration_speecht5.py_docs.md)

