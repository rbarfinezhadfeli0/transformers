# Keywords: configuration_fastspeech2_conformer.py

**File**: `src/transformers/models/fastspeech2_conformer/configuration_fastspeech2_conformer.py`
**Keywords extracted**: 102

---

## Keyword Index

### `FastSpeech2ConformerConfig`

Occurrences: 9

Context: ...g   logger = logging.get_logger(__name__)   class FastSpeech2ConformerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerHifiGan`

Occurrences: 4

Context: ...:      ```python     >>> from transformers import FastSpeech2ConformerHifiGan, FastSpeech2ConformerHifiGanConfig      >>> # Ini...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerHifiGanConfig`

Occurrences: 8

Context: ..._decoder,             **kwargs,         )   class FastSpeech2ConformerHifiGanConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`FastSpeech2ConformerModel`]. It is used to     instantiate a FastSpeech2Con...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerWithHifiGanConfig`

Occurrences: 4

Context: ...before         super().__init__(**kwargs)   class FastSpeech2ConformerWithHifiGanConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `HiFi`

Occurrences: 1

Context: ...is used to     instantiate a FastSpeech2Conformer HiFi-GAN vocoder model according to the specified argu...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...former model configuration"""  from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...wise_conv_kernel_size % 2 == 0:             raise ValueError(                 f"positionwise_conv_kernel_size ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...n_heads": "encoder_num_attention_heads"}      def __init__(         self,         hidden_size=384,         v...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `attention_dropout_rate`

Occurrences: 2

Context: ... "kernel_size": encoder_kernel_size,             "attention_dropout_rate": encoder_attention_dropout_rate,             "dr...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...nformer"     base_config_key = "model_config"     attribute_map = {"num_hidden_layers": "encoder_layers", "num_at...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ..."""      model_type = "fastspeech2_conformer"     base_config_key = "model_config"     attribute_map = {"num_hidden...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `concat_after`

Occurrences: 2

Context: ...e_before": encoder_normalize_before,             "concat_after": encoder_concat_after,         }         self.de...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...guration"""  from typing import Optional  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `convolution_bias`

Occurrences: 4

Context: ... whether the model is an encoder-decoder.         convolution_bias (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `decoder_attention_dropout_rate`

Occurrences: 3

Context: ...e positional dropout rate in the decoder.         decoder_attention_dropout_rate (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `decoder_concat_after`

Occurrences: 3

Context: ...ther to concatenate after encoder layers.         decoder_concat_after (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `decoder_config`

Occurrences: 1

Context: ...er": encoder_concat_after,         }         self.decoder_config = {             "num_attention_heads": decoder_nu...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `decoder_dropout_rate`

Occurrences: 3

Context: ...he attention dropout rate in the encoder.         decoder_dropout_rate (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `decoder_kernel_size`

Occurrences: 6

Context: ...     The kernel size used in the encoder.         decoder_kernel_size (`int`, *optional*, defaults to 31):             ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `decoder_layers`

Occurrences: 3

Context: ...units in the linear layer of the encoder.         decoder_layers (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `decoder_linear_units`

Occurrences: 3

Context: ...number of attention heads in the decoder.         decoder_linear_units (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `decoder_normalize_before`

Occurrences: 3

Context: ...ether to normalize before encoder layers.         decoder_normalize_before (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `decoder_num_attention_heads`

Occurrences: 5

Context: ...     The number of layers in the decoder.         decoder_num_attention_heads (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `decoder_positional_dropout_rate`

Occurrences: 3

Context: ...         The dropout rate in the decoder.         decoder_positional_dropout_rate (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `dropout_rate`

Occurrences: 2

Context: ...te": encoder_attention_dropout_rate,             "dropout_rate": encoder_dropout_rate,             "positional_d...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `duration_predictor_channels`

Occurrences: 4

Context: ...mber of layers in the duration predictor.         duration_predictor_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `duration_predictor_dropout_rate`

Occurrences: 4

Context: ...he attention dropout rate in the decoder.         duration_predictor_dropout_rate (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `duration_predictor_kernel_size`

Occurrences: 7

Context: ...er of channels in the duration predictor.         duration_predictor_kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `duration_predictor_layers`

Occurrences: 4

Context: ...     The kernel size used in the decoder.         duration_predictor_layers (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `encoder_attention_dropout_rate`

Occurrences: 3

Context: ...e positional dropout rate in the encoder.         encoder_attention_dropout_rate (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `encoder_concat_after`

Occurrences: 3

Context: ...ether to normalize before decoder layers.         encoder_concat_after (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `encoder_config`

Occurrences: 1

Context: ...    self.num_mel_bins = num_mel_bins         self.encoder_config = {             "num_attention_heads": encoder_nu...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `encoder_dropout_rate`

Occurrences: 3

Context: ... stop gradients from the pitch predictor.         encoder_dropout_rate (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `encoder_kernel_size`

Occurrences: 6

Context: ...utional neural networks in the conformer.         encoder_kernel_size (`int`, *optional*, defaults to 7):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `encoder_layers`

Occurrences: 6

Context: ...number of attention heads in the encoder.         encoder_layers (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `encoder_linear_units`

Occurrences: 3

Context: ...     The number of layers in the encoder.         encoder_linear_units (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `encoder_normalize_before`

Occurrences: 3

Context: ...n kernel used in the position-wise layer.         encoder_normalize_before (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `encoder_num_attention_heads`

Occurrences: 8

Context: ...r of mel filters used in the filter bank.         encoder_num_attention_heads (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `encoder_positional_dropout_rate`

Occurrences: 3

Context: ...         The dropout rate in the encoder.         encoder_positional_dropout_rate (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `energy_embed_dropout`

Occurrences: 4

Context: ...rnel size used in the energy embed layer.         energy_embed_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `energy_embed_kernel_size`

Occurrences: 7

Context: ...The dropout rate in the energy predictor.         energy_embed_kernel_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `energy_predictor_channels`

Occurrences: 4

Context: ...number of layers in the energy predictor.         energy_predictor_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `energy_predictor_dropout`

Occurrences: 4

Context: ...kernel size used in the energy predictor.         energy_predictor_dropout (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `energy_predictor_kernel_size`

Occurrences: 7

Context: ...mber of channels in the energy predictor.         energy_predictor_kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `energy_predictor_layers`

Occurrences: 4

Context: ...rnel size used in the duration predictor.         energy_predictor_layers (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class FastSpeech2ConformerConfig(PreT...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `hidden_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 384):            ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ulti-receptive field fusion (MRF) module.         initializer_range (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 6

Context: ..._embedding will be provided as the input.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...           "layers": encoder_layers,             "kernel_size": encoder_kernel_size,             "attention_dro...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `leaky_relu_slope`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         leaky_relu_slope (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `linear_units`

Occurrences: 2

Context: ...e": encoder_positional_dropout_rate,             "linear_units": encoder_linear_units,             "normalize_be...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class F...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `max_source_positions`

Occurrences: 4

Context: ...opout rate in the speech decoder postnet.         max_source_positions (`int`, *optional*, defaults to 5000):           ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `model_config`

Occurrences: 12

Context: ... = "fastspeech2_conformer"     base_config_key = "model_config"     attribute_map = {"num_hidden_layers": "encod...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `model_in_dim`

Occurrences: 4

Context: ...Config`] for more information.      Args:         model_in_dim (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... >>> configuration = model.config     ```"""      model_type = "fastspeech2_conformer"     base_config_key = "...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `normalize_before`

Occurrences: 6

Context: ...linear_units": encoder_linear_units,             "normalize_before": encoder_normalize_before,             "concat_a...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...te_map = {"num_hidden_layers": "encoder_layers", "num_attention_heads": "encoder_num_attention_heads"}      def __init_...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...config_key = "model_config"     attribute_map = {"num_hidden_layers": "encoder_layers", "num_attention_heads": "encod...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `num_languages`

Occurrences: 4

Context: ...e             speaker id embedding layer.         num_languages (`int`, *optional*):             Number of langua...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `num_mel_bins`

Occurrences: 4

Context: ...:             The size of the vocabulary.         num_mel_bins (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `num_speakers`

Occurrences: 4

Context: ...her to use weighted masking in the model.         num_speakers (`int`, *optional*):             Number of speake...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `pitch_embed_dropout`

Occurrences: 4

Context: ...ernel size used in the pitch embed layer.         pitch_embed_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `pitch_embed_kernel_size`

Occurrences: 7

Context: ... The dropout rate in the pitch predictor.         pitch_embed_kernel_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `pitch_predictor_channels`

Occurrences: 4

Context: ... number of layers in the pitch predictor.         pitch_predictor_channels (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `pitch_predictor_dropout`

Occurrences: 4

Context: ... kernel size used in the pitch predictor.         pitch_predictor_dropout (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `pitch_predictor_kernel_size`

Occurrences: 7

Context: ...umber of channels in the pitch predictor.         pitch_predictor_kernel_size (`int`, *optional*, defaults to 5):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `pitch_predictor_layers`

Occurrences: 4

Context: ...stop gradients from the energy predictor.         pitch_predictor_layers (`int`, *optional*, defaults to 5):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `positional_dropout_rate`

Occurrences: 2

Context: ...dropout_rate": encoder_dropout_rate,             "positional_dropout_rate": encoder_positional_dropout_rate,             "l...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `positionwise_conv_kernel_size`

Occurrences: 7

Context: ...ze in the post-net of the speech decoder.         positionwise_conv_kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `reduction_factor`

Occurrences: 4

Context: ...ther to concatenate after decoder layers.         reduction_factor (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 4

Context: ...ve field             fusion (MRF) module.         resblock_dilation_sizes (`tuple[tuple[int]]` or `list[list[int]]`, *optio...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 4

Context: ...e length of             *upsample_rates*.         resblock_kernel_sizes (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `speaker_embed_dim`

Occurrences: 4

Context: ...             language id embedding layer.         speaker_embed_dim (`int`, *optional*):             Speaker embeddin...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `speaker_embedding`

Occurrences: 1

Context: ...r embedding dimension. If set to > 0, assume that speaker_embedding will be provided as the input.         is_encoder...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `speaking_speed`

Occurrences: 4

Context: ...y which the speech frame rate is reduced.         speaking_speed (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `speech_decoder_postnet_dropout`

Occurrences: 4

Context: ...e dropout rate in the duration predictor.         speech_decoder_postnet_dropout (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `speech_decoder_postnet_kernel`

Occurrences: 4

Context: ...he post-net layers of the speech decoder.         speech_decoder_postnet_kernel (`int`, *optional*, defaults to 5):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `speech_decoder_postnet_layers`

Occurrences: 4

Context: ...units in the linear layer of the decoder.         speech_decoder_postnet_layers (`int`, *optional*, defaults to 5):             T...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `speech_decoder_postnet_units`

Occurrences: 4

Context: ...rs in the post-net of the speech decoder.         speech_decoder_postnet_units (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `stop_gradient_from_energy_predictor`

Occurrences: 4

Context: ...e dropout rate in the energy embed layer.         stop_gradient_from_energy_predictor (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `stop_gradient_from_pitch_predictor`

Occurrences: 4

Context: ...he dropout rate in the pitch embed layer.         stop_gradient_from_pitch_predictor (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...l_type = "fastspeech2_conformer_with_hifigan"     sub_configs = {"model_config": FastSpeech2ConformerConfig, "v...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...astSpeech2ConformerWithHifiGanConfig(model_config.to_dict(), vocoder_config.to_dict())      >>> # Initializ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...module.      Example:      ```python     >>> from transformers import FastSpeech2ConformerModel, FastSpeech2Conf...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.01):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lea...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `typing`

Occurrences: 3

Context: ...FastSpeech2Conformer model configuration"""  from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `upsample_initial_channel`

Occurrences: 4

Context: ...cy bins in the input log-mel spectrogram.         upsample_initial_channel (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 6

Context: ...ayers and has to match the length of             *upsample_kernel_sizes*.         upsample_kernel_sizes (`tuple[int]` or ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `upsample_rates`

Occurrences: 6

Context: ...put channels into the upsampling network.         upsample_rates (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `use_cnn_in_conformer`

Occurrences: 4

Context: ...er to use macaron style in the conformer.         use_cnn_in_conformer (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `use_macaron_style_in_conformer`

Occurrences: 4

Context: ...        The speed of the speech produced.         use_macaron_style_in_conformer (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `use_masking`

Occurrences: 6

Context: ...fines the maximum source input positions.         use_masking (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `use_weighted_masking`

Occurrences: 6

Context: ...fies whether to use masking in the model.         use_weighted_masking (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... The dimensionality of the hidden layers.         vocab_size (`int`, *optional*, defaults to 78):             ...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

### `vocoder_config`

Occurrences: 12

Context: ...    model_type = "hifigan"     base_config_key = "vocoder_config"      def __init__(         self,         model_i...

[View in documentation](configuration_fastspeech2_conformer.py_docs.md)

