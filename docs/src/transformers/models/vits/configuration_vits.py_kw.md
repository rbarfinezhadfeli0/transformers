# Keywords: configuration_vits.py

**File**: `src/transformers/models/vits/configuration_vits.py`
**Keywords extracted**: 62

---

## Keyword Index

### `HiFi`

Occurrences: 5

Context: ...            The number of input channels into the HiFi-GAN upsampling network.         upsample_rates (`...

[View in documentation](configuration_vits.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2023 The Kakao Enterprise Authors and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_vits.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...t`, *optional*, defaults to 0.1):             The LayerDrop probability for the encoder. See the [LayerDrop p...

[View in documentation](configuration_vits.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_vits.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ..._sizes) != len(upsample_rates):             raise ValueError(                 f"The length of `upsample_kernel...

[View in documentation](configuration_vits.py_docs.md)

### `VitsConfig`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class VitsConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_vits.py_docs.md)

### `VitsModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`VitsModel`]. It is used to instantiate a VITS     model acc...

[View in documentation](configuration_vits.py_docs.md)

### `WaveNet`

Occurrences: 5

Context: ...*optional*, defaults to 4):             Number of WaveNet layers used by the prior encoder flow model.     ...

[View in documentation](configuration_vits.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...nfig     ```"""      model_type = "vits"      def __init__(         self,         vocab_size=38,         hid...

[View in documentation](configuration_vits.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_vits.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...ted layers in the embeddings and encoder.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_vits.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... License. """VITS model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_vits.py_docs.md)

### `depth_separable_channels`

Occurrences: 4

Context: ... slope used by the leaky ReLU activation.         depth_separable_channels (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_vits.py_docs.md)

### `depth_separable_num_layers`

Occurrences: 4

Context: ...els to use in each depth-separable block.         depth_separable_num_layers (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_vits.py_docs.md)

### `duration_predictor_dropout`

Occurrences: 4

Context: ...ers used in the duration predictor model.         duration_predictor_dropout (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_vits.py_docs.md)

### `duration_predictor_filter_channels`

Occurrences: 4

Context: ...ges used by the duration predictor model.         duration_predictor_filter_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_vits.py_docs.md)

### `duration_predictor_flow_bins`

Occurrences: 4

Context: ...ers to use in each depth-separable block.         duration_predictor_flow_bins (`int`, *optional*, defaults to 10):             ...

[View in documentation](configuration_vits.py_docs.md)

### `duration_predictor_kernel_size`

Occurrences: 4

Context: ...the duration predictor             model.         duration_predictor_kernel_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](configuration_vits.py_docs.md)

### `duration_predictor_num_flows`

Occurrences: 4

Context: ...t ratio for the duration predictor model.         duration_predictor_num_flows (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_vits.py_docs.md)

### `duration_predictor_tail_bound`

Occurrences: 4

Context: ...l spline in the duration predictor model.         duration_predictor_tail_bound (`float`, *optional*, defaults to 5.0):          ...

[View in documentation](configuration_vits.py_docs.md)

### `ffn_dim`

Occurrences: 4

Context: ...ection layers in the Transformer encoder.         ffn_dim (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_vits.py_docs.md)

### `ffn_kernel_size`

Occurrences: 4

Context: ...1909.11556)             for more details.         ffn_kernel_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](configuration_vits.py_docs.md)

### `flow_size`

Occurrences: 4

Context: ...rward network in the Transformer encoder.         flow_size (`int`, *optional*, defaults to 192):            ...

[View in documentation](configuration_vits.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` are supported.         hidden_dropout (`float`,...

[View in documentation](configuration_vits.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class VitsConfig(PreTrainedConfig):  ...

[View in documentation](configuration_vits.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...frequency bins in the target spectrogram.         hidden_act (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_vits.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ... `"selu"` and `"gelu_new"` are supported.         hidden_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_vits.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...d to the forward method of [`VitsModel`].         hidden_size (`int`, *optional*, defaults to 192):            ...

[View in documentation](configuration_vits.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...vations inside the fully connected layer.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_vits.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed to the forward method of [`VitsModel`].  ...

[View in documentation](configuration_vits.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_vits.py_docs.md)

### `leaky_relu_slope`

Occurrences: 4

Context: ...ulti-receptive field fusion (MRF) module.         leaky_relu_slope (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_vits.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class V...

[View in documentation](configuration_vits.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "vits"      def __init__(         self,        ...

[View in documentation](configuration_vits.py_docs.md)

### `noise_scale`

Occurrences: 4

Context: ...er values give faster synthesised speech.         noise_scale (`float`, *optional*, defaults to 0.667):        ...

[View in documentation](configuration_vits.py_docs.md)

### `noise_scale_duration`

Occurrences: 4

Context: ...e more variation in the predicted speech.         noise_scale_duration (`float`, *optional*, defaults to 0.8):          ...

[View in documentation](configuration_vits.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 2):             N...

[View in documentation](configuration_vits.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...imensionality of the text encoder layers.         num_hidden_layers (`int`, *optional*, defaults to 6):             N...

[View in documentation](configuration_vits.py_docs.md)

### `num_speakers`

Occurrences: 4

Context: ...module or the regular duration predictor.         num_speakers (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_vits.py_docs.md)

### `posterior_encoder_num_wavenet_layers`

Occurrences: 4

Context: ...ers used by the prior encoder flow model.         posterior_encoder_num_wavenet_layers (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_vits.py_docs.md)

### `prior_encoder_num_flows`

Occurrences: 4

Context: ...ers used in the duration predictor model.         prior_encoder_num_flows (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_vits.py_docs.md)

### `prior_encoder_num_wavenet_layers`

Occurrences: 4

Context: ...ges used by the prior encoder flow model.         prior_encoder_num_wavenet_layers (`int`, *optional*, defaults to 4):             N...

[View in documentation](configuration_vits.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 4

Context: ...ulti-receptive field fusion (MRF) module.         resblock_dilation_sizes (`tuple[tuple[int]]` or `list[list[int]]`, *optio...

[View in documentation](configuration_vits.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 4

Context: ...          the length of `upsample_rates`.         resblock_kernel_sizes (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_vits.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...ore variation in the predicted durations.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](configuration_vits.py_docs.md)

### `speaker_embedding_size`

Occurrences: 4

Context: ...peakers if this is a multi-speaker model.         speaker_embedding_size (`int`, *optional*, defaults to 0):             N...

[View in documentation](configuration_vits.py_docs.md)

### `speaking_rate`

Occurrences: 4

Context: ...The dropout ratio for the WaveNet layers.         speaking_rate (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_vits.py_docs.md)

### `spectrogram_bins`

Occurrences: 4

Context: ...       Dimensionality of the flow layers.         spectrogram_bins (`int`, *optional*, defaults to 513):            ...

[View in documentation](configuration_vits.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...z (Hz).      Example:      ```python     >>> from transformers import VitsModel, VitsConfig      >>> # Initializ...

[View in documentation](configuration_vits.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_vits.py_docs.md)

### `upsample_initial_channel`

Occurrences: 4

Context: ...dings. Is zero for single-speaker models.         upsample_initial_channel (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_vits.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 9

Context: ...ayers and has to match the length of             `upsample_kernel_sizes`.         upsample_kernel_sizes (`tuple[int]` or ...

[View in documentation](configuration_vits.py_docs.md)

### `upsample_rates`

Occurrences: 9

Context: ...els into the HiFi-GAN upsampling network.         upsample_rates (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_vits.py_docs.md)

### `use_bias`

Occurrences: 4

Context: ...ention layers of the Transformer encoder.         use_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vits.py_docs.md)

### `use_stochastic_duration_prediction`

Occurrences: 4

Context: ...n used by the layer normalization layers.         use_stochastic_duration_prediction (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_vits.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 38):             ...

[View in documentation](configuration_vits.py_docs.md)

### `wavenet_dilation_rate`

Occurrences: 4

Context: ...olution layers used in the WaveNet model.         wavenet_dilation_rate (`int`, *optional*, defaults to 1):             D...

[View in documentation](configuration_vits.py_docs.md)

### `wavenet_dropout`

Occurrences: 4

Context: ...utional layers used in the WaveNet model.         wavenet_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_vits.py_docs.md)

### `wavenet_kernel_size`

Occurrences: 4

Context: ...yers used by the posterior encoder model.         wavenet_kernel_size (`int`, *optional*, defaults to 5):             K...

[View in documentation](configuration_vits.py_docs.md)

### `window_size`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         window_size (`int`, *optional*, defaults to 4):             W...

[View in documentation](configuration_vits.py_docs.md)

