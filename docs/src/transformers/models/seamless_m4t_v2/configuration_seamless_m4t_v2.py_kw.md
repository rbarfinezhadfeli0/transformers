# Keywords: configuration_seamless_m4t_v2.py

**File**: `src/transformers/models/seamless_m4t_v2/configuration_seamless_m4t_v2.py`
**Keywords extracted**: 82

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `LayerDrop`

Occurrences: 6

Context: ...`, *optional*, defaults to 0.05):             The LayerDrop probability for the encoders. See the [LayerDrop ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ...figuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logging   logger = logging.g...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2Config`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class SeamlessM4Tv2Config(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2Model`

Occurrences: 7

Context: ...guration class to store the configuration of a [`~SeamlessM4Tv2Model`]. It is used to instantiate     an SeamlessM4Tv2...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...`"""      model_type = "seamless_m4t_v2"      def __init__(         self,         vocab_size=256102,        ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ...out probability for all attention layers.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...1909.11556)             for more details.         activation_function (`str` or `function`, *optional*, defaults to `"r...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `adaptor_dropout`

Occurrences: 4

Context: .... Only relevant if `add_adapter is True`.         adaptor_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `adaptor_kernel_size`

Occurrences: 4

Context: ...ios with [`SeamlessM4TFeatureExtractor`].         adaptor_kernel_size (`int`, *optional*, defaults to 8):             K...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `adaptor_stride`

Occurrences: 4

Context: .... Only relevant if `add_adapter is True`.         adaptor_stride (`int`, *optional*, defaults to 8):             S...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `add_adapter`

Occurrences: 7

Context: ...ity for all layers in the speech encoder.         add_adapter (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...embeddings, encoder, decoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: .... Only applied to the text-decoder model.         bos_token_id (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `char_inputs_ids`

Occurrences: 1

Context: ...okens that             can be represented by the `char_inputs_ids` passed when calling the Text-To-Units sub-model ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `char_vocab_size`

Occurrences: 4

Context: ...h`] or [`~SeamlessM4Tv2ForTextToSpeech`].         char_vocab_size (`int`, *optional*, defaults to 10943):          ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ... """SeamlessM4Tv2 model configuration"""  from ...configuration_utils import PreTrainedConfig from ...utils import logg...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `conv_depthwise_kernel_size`

Occurrences: 4

Context: ...ttps://huggingface.co/papers/1803.02155).         conv_depthwise_kernel_size (`int`, *optional*, defaults to 31):             ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...):             Scale embeddings by diving by sqrt(d_model).          > Text encoder and text decoder specif...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `decoder_attention_heads`

Occurrences: 5

Context: ...d) layer in the Transformer text decoder.         decoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 4

Context: ...n layers in the Transformer text decoder.         decoder_ffn_dim (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `decoder_layerdrop`

Occurrences: 4

Context: ...1909.11556)             for more details.         decoder_layerdrop (`float`, *optional*, defaults to 0.05):         ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `decoder_layers`

Occurrences: 5

Context: ...on layer in the Transformer text encoder.         decoder_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...on layer in the Transformer text decoder.         decoder_start_token_id (`int`, *optional*, defaults to 3):             I...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `encoder_attention_heads`

Occurrences: 4

Context: ...d) layer in the Transformer text encoder.         encoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...n layers in the Transformer text encoder.         encoder_ffn_dim (`int`, *optional*, defaults to 8192):           ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `encoder_layerdrop`

Occurrences: 4

Context: ...del is used as an encoder/decoder or not.         encoder_layerdrop (`float`, *optional*, defaults to 0.05):         ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `encoder_layers`

Occurrences: 4

Context: ...der and text decoder specific parameters          encoder_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: .... Only applied to the text-decoder model.         eos_token_id (`int`, *optional*, defaults to 3):             T...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `feature_projection_input_dim`

Occurrences: 4

Context: ...e.co/papers/1909.11556) for more details.         feature_projection_input_dim (`int`, *optional*, defaults to 160):            ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `gelu_new`

Occurrences: 2

Context: ...    `"gelu"`, `"relu"`, `"selu"`, `"swish"` and `"gelu_new"` are supported.         dropout (`float`, *optio...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...g from ...utils import logging   logger = logging.get_logger(__name__)   class SeamlessM4Tv2Config(PreTrainedC...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...   > Parameters shared across sub-models          hidden_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...intermediate" layers in the architecture.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `inputs_ids`

Occurrences: 3

Context: ...okens             that can be represented by the `inputs_ids` passed when calling [`~SeamlessM4Tv2Model`],    ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...just in case (e.g., 512 or 1024 or 2048).         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `lang_embed_dim`

Occurrences: 4

Context: ...gan vocoder. Applies to the vocoder only.         lang_embed_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         layer_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `leaky_relu_slope`

Occurrences: 4

Context: ...MRF) module. Applies to the vocoder only.         leaky_relu_slope (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `left_max_position_embeddings`

Occurrences: 4

Context: ...ocks. Only applied to the speech encoder.         left_max_position_embeddings (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `logging`

Occurrences: 2

Context: ...tils import PreTrainedConfig from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `max_new_tokens`

Occurrences: 4

Context: ...             applied in the text decoder.         max_new_tokens (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...lues attentions (not used by all models).         max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      model_type = "seamless_m4t_v2"      def __init__(         se...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `num_adapter_layers`

Occurrences: 4

Context: ...ity for all layers in the speech adapter.         num_adapter_layers (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ing         # for proper config init         self.num_attention_heads = decoder_attention_heads         self.num_hidden...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...tion_heads = decoder_attention_heads         self.num_hidden_layers = decoder_layers          # text|unit encoder|dec...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `overall_config`

Occurrences: 1

Context: ...oder_offset=4,         **kwargs,     ):         # overall_config         self.vocab_size = vocab_size         self...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...oring the number of tokens in the prompt.         pad_token_id (`int`, *optional*, defaults to 0):             T...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `position_embeddings_type`

Occurrences: 4

Context: ...ant if `add_adapter is             True`.         position_embeddings_type (`str`, *optional*, defaults to `"relative_key"`)...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `relative_key`

Occurrences: 4

Context: ...embeddings_type (`str`, *optional*, defaults to `"relative_key"`):             Can be specified to `relative_key...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 4

Context: ...MRF) module. Applies to the vocoder only.         resblock_dilation_sizes (`tuple[tuple[int]]` or `list[list[int]]`, *optio...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 4

Context: ...mple_rates*. Applies to the vocoder only.         resblock_kernel_sizes (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `right_max_position_embeddings`

Occurrences: 4

Context: ...ft clipping value for relative positions.         right_max_position_embeddings (`int`, *optional*, defaults to 8):             T...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...  > Hifi-Gan Vocoder specific parameters          sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...y for all activation layers in the model.         scale_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `speech_encoder`

Occurrences: 2

Context: ...bos_token_id=2,         eos_token_id=3,         # speech_encoder         speech_encoder_layers=24,         speech_...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `speech_encoder_attention_heads`

Occurrences: 4

Context: ...layers in the Transformer speech encoder.         speech_encoder_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `speech_encoder_chunk_size`

Occurrences: 4

Context: ...ht clipping value for relative positions.         speech_encoder_chunk_size (`int`, *optional*, defaults to 20000): The size ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `speech_encoder_dropout`

Occurrences: 4

Context: ...`"swish"` and `"gelu_new"` are supported.         speech_encoder_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `speech_encoder_hidden_act`

Occurrences: 4

Context: ... layer in the Transformer speech encoder.         speech_encoder_hidden_act (`str` or `function`, *optional*, defaults to `"s...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `speech_encoder_intermediate_size`

Occurrences: 4

Context: ... layer in the Transformer speech encoder.         speech_encoder_intermediate_size (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `speech_encoder_layerdrop`

Occurrences: 4

Context: ...apter layer on top of the speech encoder.         speech_encoder_layerdrop (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `speech_encoder_layers`

Occurrences: 4

Context: ...    > Speech encoder specific parameters          speech_encoder_layers (`int`, *optional*, defaults to 24):             ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `speech_encoder_left_chunk_num`

Occurrences: 4

Context: ...20000): The size of each attention chunk.         speech_encoder_left_chunk_num (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `spkr_embed_dim`

Occurrences: 4

Context: ...gan vocoder. Applies to the vocoder only.         spkr_embed_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... to the vocoder only.      ```python     >>> from transformers import SeamlessM4Tv2Model, SeamlessM4Tv2Config   ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         lay...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `unit_embed_dim`

Occurrences: 4

Context: ...h`] or [`~SeamlessM4Tv2ForTextToSpeech`].         unit_embed_dim (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `unit_hifi_gan_vocab_size`

Occurrences: 4

Context: ... Applies to the vocoder             only.         unit_hifi_gan_vocab_size (`int`, *optional*, defaults to 10000):          ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `upsample_initial_channel`

Occurrences: 4

Context: ...ll be generated, expressed in hertz (Hz).         upsample_initial_channel (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 6

Context: ...ayers and has to match the length of             *upsample_kernel_sizes*. Applies to the vocoder only.         upsample_k...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `upsample_rates`

Occurrences: 6

Context: ...ing network. Applies to the vocoder only.         upsample_rates (`tuple[int]` or `list[int]`, *optional*, default...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...n used by the layer normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `var_pred_dropout`

Occurrences: 4

Context: ...n predictor. Applies to the vocoder only.         var_pred_dropout (`float`, *optional*, defaults to 0.5):          ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `variance_predictor_kernel_size`

Occurrences: 4

Context: ...ber of speakers supported by the vocoder.         variance_predictor_kernel_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 256102):         ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `vocoder_num_langs`

Occurrences: 4

Context: ...gan vocoder. Applies to the vocoder only.         vocoder_num_langs (`int`, *optional*, defaults to 36):             ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `vocoder_num_spkrs`

Occurrences: 4

Context: ... Might be different from `t2u_num_langs`.         vocoder_num_spkrs (`int`, *optional*, defaults to 200):            ...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

### `vocoder_offset`

Occurrences: 4

Context: ...n predictor. Applies to the vocoder only.         vocoder_offset (`int`, *optional*, defaults to 4):             O...

[View in documentation](configuration_seamless_m4t_v2.py_docs.md)

