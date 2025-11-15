# Keywords: configuration_jukebox.py

**File**: `src/transformers/models/deprecated/jukebox/configuration_jukebox.py`
**Keywords extracted**: 104

---

## Keyword Index

### `CLIPConfig`

Occurrences: 1

Context: ...# get the text config dict if we are loading from CLIPConfig         if config_dict.get("model_type") == "juke...

[View in documentation](configuration_jukebox.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2022 The OpenAI Team Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](configuration_jukebox.py_docs.md)

### `JukeboxAttention`

Occurrences: 1

Context: ...`[blocks, seq_len //             blocks]` in the `JukeboxAttention` layer.         conv_res_scale (`int`, *optional*...

[View in documentation](configuration_jukebox.py_docs.md)

### `JukeboxConfig`

Occurrences: 5

Context: ... get the prior config dict if we are loading from JukeboxConfig         if config_dict.get("model_type") == "juke...

[View in documentation](configuration_jukebox.py_docs.md)

### `JukeboxDecoderConvBock`

Occurrences: 2

Context: ...ional*, defaults to 3):             Depth of the `JukeboxDecoderConvBock` used to upsample the previously sampled audio in...

[View in documentation](configuration_jukebox.py_docs.md)

### `JukeboxModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`JukeboxModel`].      Configuration objects inherit from [`PreT...

[View in documentation](configuration_jukebox.py_docs.md)

### `JukeboxMusicTokenConditioner`

Occurrences: 4

Context: ... the previously sampled audio in the             `JukeboxMusicTokenConditioner`.         res_conv_width (`int`, *optional*, defa...

[View in documentation](configuration_jukebox.py_docs.md)

### `JukeboxPrior`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`JukeboxPrior`]. It is used to instantiate a         `JukeboxPr...

[View in documentation](configuration_jukebox.py_docs.md)

### `JukeboxPriorConfig`

Occurrences: 8

Context: ...ed by encoder_decoder model with lyrics }   class JukeboxPriorConfig(PreTrainedConfig):     """         This is the co...

[View in documentation](configuration_jukebox.py_docs.md)

### `JukeboxRangeEmbedding`

Occurrences: 1

Context: ...*, defaults to 64):             Dimensions of the JukeboxRangeEmbedding layer which is equivalent to traditional position...

[View in documentation](configuration_jukebox.py_docs.md)

### `JukeboxResnet`

Occurrences: 1

Context: ...*):             Dilation cycle value used in the `JukeboxResnet`. If an int is used, each new Conv1 block will ha...

[View in documentation](configuration_jukebox.py_docs.md)

### `JukeboxVQVAEConfig`

Occurrences: 6

Context: ...different music tokens. Should be similar to the `JukeboxVQVAEConfig.nb_discrete_codes`.         n_ctx (`int`, *option...

[View in documentation](configuration_jukebox.py_docs.md)

### `PathLike`

Occurrences: 2

Context: ...cls, pretrained_model_name_or_path: Union[str, os.PathLike], level=0, **kwargs):         config_dict, kwargs...

[View in documentation](configuration_jukebox.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ...import Union  from ....configuration_utils import PreTrainedConfig from ....utils import logging   logger = logging....

[View in documentation](configuration_jukebox.py_docs.md)

### `Union`

Occurrences: 3

Context: ...ox configuration"""  import os from typing import Union  from ....configuration_utils import PreTrainedCo...

[View in documentation](configuration_jukebox.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...  "num_attention_heads": "n_head",     }      def __init__(         self,         act_fn="quick_gelu",      ...

[View in documentation](configuration_jukebox.py_docs.md)

### `act_fn`

Occurrences: 8

Context: ...nfig`] for more information.        Args:         act_fn (`str`, *optional*, defaults to `"quick_gelu"`): ...

[View in documentation](configuration_jukebox.py_docs.md)

### `alignment_head`

Occurrences: 4

Context: ...gelu"`):             Activation function.         alignment_head (`int`, *optional*, defaults to 2):             H...

[View in documentation](configuration_jukebox.py_docs.md)

### `alignment_layer`

Occurrences: 4

Context: ... the lyric to audio             alignment         alignment_layer (`int`, *optional*, defaults to 68):             ...

[View in documentation](configuration_jukebox.py_docs.md)

### `attention_multiplier`

Occurrences: 4

Context: ... the             lyric to audio alignment         attention_multiplier (`float`, *optional*, defaults to 0.25):         ...

[View in documentation](configuration_jukebox.py_docs.md)

### `attention_pattern`

Occurrences: 4

Context: ...    0.25*width of the model will be used.         attention_pattern (`str`, *optional*, defaults to `"enc_dec_with_ly...

[View in documentation](configuration_jukebox.py_docs.md)

### `attn_dropout`

Occurrences: 4

Context: ...attention pattern to use for the decoder/         attn_dropout (`int`, *optional*, defaults to 0):             D...

[View in documentation](configuration_jukebox.py_docs.md)

### `attn_res_scale`

Occurrences: 4

Context: ...t-attention layer dropout in the decoder.         attn_res_scale (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_jukebox.py_docs.md)

### `attribute_map`

Occurrences: 1

Context: ...ng.     """      model_type = "jukebox_prior"     attribute_map = {         "max_position_embeddings": "n_positio...

[View in documentation](configuration_jukebox.py_docs.md)

### `block_attn`

Occurrences: 26

Context: ....get_logger(__name__)   _LARGE_ATTENTION = [     "block_attn",     "transpose_block_attn",     "prev_block_att...

[View in documentation](configuration_jukebox.py_docs.md)

### `config_dict`

Occurrences: 16

Context: ...on[str, os.PathLike], level=0, **kwargs):         config_dict, kwargs = cls.get_config_dict(pretrained_model_na...

[View in documentation](configuration_jukebox.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ..."""  import os from typing import Union  from ....configuration_utils import PreTrainedConfig from ....utils import log...

[View in documentation](configuration_jukebox.py_docs.md)

### `conv_input_shape`

Occurrences: 4

Context: ....02):             Commit loss multiplier.         conv_input_shape (`int`, *optional*, defaults to 1):             N...

[View in documentation](configuration_jukebox.py_docs.md)

### `conv_res_scale`

Occurrences: 8

Context: ...blocks]` in the `JukeboxAttention` layer.         conv_res_scale (`int`, *optional*):             Whether or not t...

[View in documentation](configuration_jukebox.py_docs.md)

### `cross_attention`

Occurrences: 7

Context: ...ranspose_block_attn",     "prev_block_attn",     "cross_attention",     "block_attn",     "transpose_block_attn",  ...

[View in documentation](configuration_jukebox.py_docs.md)

### `dense_attention`

Occurrences: 1

Context: ...attn", "prev_block_attn"] _FullDenseAttention = ["dense_attention"] _PrimePrimeDenseAttention = ["prime_attn", "pri...

[View in documentation](configuration_jukebox.py_docs.md)

### `dense_attn`

Occurrences: 1

Context: ...imeDenseAttention = ["prime_attn", "prime_attn", "dense_attn"]   def full_dense_attention(layer):     return _...

[View in documentation](configuration_jukebox.py_docs.md)

### `dilation_growth_rate`

Occurrences: 1

Context: ...   Resnet dilation growth rate used in the VQVAE (dilation_growth_rate ** depth)         res_downs_t (`List[int]`, *opti...

[View in documentation](configuration_jukebox.py_docs.md)

### `emb_dropout`

Occurrences: 4

Context: ...f layers of the transformer architecture.         emb_dropout (`int`, *optional*, defaults to 0):             E...

[View in documentation](configuration_jukebox.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...residuals of the `JukeboxResConv1DBlock`.         embed_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_jukebox.py_docs.md)

### `enc_dec_with_lyrics`

Occurrences: 5

Context: ...r):     return _LARGE_ATTENTION[layer % 79]   def enc_dec_with_lyrics(layer):     if layer % 16 == 15:         return _...

[View in documentation](configuration_jukebox.py_docs.md)

### `encoder_config`

Occurrences: 6

Context: ...edding dropout used in the lyric decoder.         encoder_config (`JukeboxPriorConfig`, *optional*) :             ...

[View in documentation](configuration_jukebox.py_docs.md)

### `encoder_decoder`

Occurrences: 1

Context: ...dec_with_lyrics": enc_dec_with_lyrics,  # Used by encoder_decoder model with lyrics }   class JukeboxPriorConfig(Pr...

[View in documentation](configuration_jukebox.py_docs.md)

### `encoder_loss_fraction`

Occurrences: 4

Context: ...der which models the prior on the lyrics.         encoder_loss_fraction (`float`, *optional*, defaults to 0.4):          ...

[View in documentation](configuration_jukebox.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ... yield errors."             )          return cls.from_dict(config_dict, **kwargs)   class JukeboxVQVAEConfig...

[View in documentation](configuration_jukebox.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...elf.zero_out = zero_out      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path: Union[str, os...

[View in documentation](configuration_jukebox.py_docs.md)

### `full_dense_attention`

Occurrences: 3

Context: ... ["prime_attn", "prime_attn", "dense_attn"]   def full_dense_attention(layer):     return _FullDenseAttention[0]   def r...

[View in documentation](configuration_jukebox.py_docs.md)

### `get_config_dict`

Occurrences: 2

Context: ...l=0, **kwargs):         config_dict, kwargs = cls.get_config_dict(pretrained_model_name_or_path, **kwargs)         ...

[View in documentation](configuration_jukebox.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from ....utils import logging   logger = logging.get_logger(__name__)   _LARGE_ATTENTION = [     "block_attn"...

[View in documentation](configuration_jukebox.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ... to 1):             Multiplier used to scale the `hidden_dim` of the `JukeboxResConv1DBlock`.         res_dila...

[View in documentation](configuration_jukebox.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ... used in front of the lyric encoder loss.         hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_jukebox.py_docs.md)

### `hop_fraction`

Occurrences: 6

Context: ...edding dimension of the codebook vectors.         hop_fraction (`List[int]`, *optional*, defaults to `[0.125, 0....

[View in documentation](configuration_jukebox.py_docs.md)

### `init_scale`

Occurrences: 8

Context: ...Hidden dimension of the attention layers.         init_scale (`float`, *optional*, defaults to 0.2):          ...

[View in documentation](configuration_jukebox.py_docs.md)

### `is_encoder_decoder`

Occurrences: 4

Context: ...tialization scales for the prior modules.         is_encoder_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_jukebox.py_docs.md)

### `jukebox_prior`

Occurrences: 1

Context: ...hts when initializing.     """      model_type = "jukebox_prior"     attribute_map = {         "max_position_embe...

[View in documentation](configuration_jukebox.py_docs.md)

### `jukebox_vqvae`

Occurrences: 1

Context: ...hts when initializing.     """      model_type = "jukebox_vqvae"      def __init__(         self,         act_fn=...

[View in documentation](configuration_jukebox.py_docs.md)

### `large_separated_enc_dec_w_lyrics`

Occurrences: 3

Context: ...n _RawColumnPreviousRowAttention[layer % 3]   def large_separated_enc_dec_w_lyrics(layer):     return _LARGE_ATTENTION[layer % 79]  ...

[View in documentation](configuration_jukebox.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ils import PreTrainedConfig from ....utils import logging   logger = logging.get_logger(__name__)   _LARGE_...

[View in documentation](configuration_jukebox.py_docs.md)

### `lyric_vocab_size`

Occurrences: 3

Context: ...ale=0.2,         is_encoder_decoder=True,         lyric_vocab_size=80,         mask=False,         max_duration=600,...

[View in documentation](configuration_jukebox.py_docs.md)

### `max_duration`

Occurrences: 8

Context: ... the previous positions in the attention.         max_duration (`int`, *optional*, defaults to 600):            ...

[View in documentation](configuration_jukebox.py_docs.md)

### `max_nb_genres`

Occurrences: 8

Context: ...uration of the generated song in seconds.         max_nb_genres (`int`, *optional*, defaults to 1):             M...

[View in documentation](configuration_jukebox.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ... = "jukebox_prior"     attribute_map = {         "max_position_embeddings": "n_positions",         "num_attention_heads": "...

[View in documentation](configuration_jukebox.py_docs.md)

### `merged_decoder`

Occurrences: 4

Context: ... that can be used to condition the model.         merged_decoder (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_jukebox.py_docs.md)

### `metadata_conditioning`

Occurrences: 8

Context: ...             encoder-decoder architecture         metadata_conditioning (`bool`, *optional*, defaults to `True)`:        ...

[View in documentation](configuration_jukebox.py_docs.md)

### `metadata_dims`

Occurrences: 4

Context: ...ndition on the artist and genre metadata.         metadata_dims (`List[int]`, *optional*, defaults to `[604, 7898...

[View in documentation](configuration_jukebox.py_docs.md)

### `min_duration`

Occurrences: 8

Context: ...g layers of the prior             models.         min_duration (`int`, *optional*, defaults to 0):             M...

[View in documentation](configuration_jukebox.py_docs.md)

### `mlp_multiplier`

Occurrences: 4

Context: ...ted audio on which the model was trained.         mlp_multiplier (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](configuration_jukebox.py_docs.md)

### `model_type`

Occurrences: 17

Context: ...nvolution weights when initializing.     """      model_type = "jukebox_prior"     attribute_map = {         "...

[View in documentation](configuration_jukebox.py_docs.md)

### `music_vocab_size`

Occurrences: 4

Context: ...th of             the model will be used.         music_vocab_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_jukebox.py_docs.md)

### `n_ctx`

Occurrences: 5

Context: ...e `JukeboxVQVAEConfig.nb_discrete_codes`.         n_ctx (`int`, *optional*, defaults to 6144):           ...

[View in documentation](configuration_jukebox.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...": "n_positions",         "num_attention_heads": "n_head",     }      def __init__(         self,         ...

[View in documentation](configuration_jukebox.py_docs.md)

### `n_heads`

Occurrences: 4

Context: ...when             generating music tokens.         n_heads (`int`, *optional*, defaults to 2):              ...

[View in documentation](configuration_jukebox.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...ibute_map = {         "max_position_embeddings": "n_positions",         "num_attention_heads": "n_head",     } ...

[View in documentation](configuration_jukebox.py_docs.md)

### `nb_discrete_codes`

Occurrences: 5

Context: ...ens. Should be similar to the `JukeboxVQVAEConfig.nb_discrete_codes`.         n_ctx (`int`, *optional*, defaults to 6...

[View in documentation](configuration_jukebox.py_docs.md)

### `nb_priors`

Occurrences: 5

Context: ... The original architecture uses 3 priors.         nb_priors (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_jukebox.py_docs.md)

### `nb_relevant_lyric_tokens`

Occurrences: 5

Context: ...an encoder-decoder model. In case it is not, and `nb_relevant_lyric_tokens` is             greater than 0, the `encoder` arg...

[View in documentation](configuration_jukebox.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...max_position_embeddings": "n_positions",         "num_attention_heads": "n_head",     }      def __init__(         self...

[View in documentation](configuration_jukebox.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...ue is to None and should not be modified.         num_layers (`int`, *optional*, defaults to 72):             ...

[View in documentation](configuration_jukebox.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 4

Context: ...ut      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path: Union[str, os.PathLike], level=0, **kwargs):    ...

[View in documentation](configuration_jukebox.py_docs.md)

### `prev_block_attn`

Occurrences: 25

Context: ...   "block_attn",     "transpose_block_attn",     "prev_block_attn",     "block_attn",     "transpose_block_attn",  ...

[View in documentation](configuration_jukebox.py_docs.md)

### `prime_attn`

Occurrences: 2

Context: ...["dense_attention"] _PrimePrimeDenseAttention = ["prime_attn", "prime_attn", "dense_attn"]   def full_dense_at...

[View in documentation](configuration_jukebox.py_docs.md)

### `prior_config`

Occurrences: 6

Context: ...            prior_configs = [JukeboxPriorConfig(**prior_config) for prior_config in prior_config_list]         e...

[View in documentation](configuration_jukebox.py_docs.md)

### `prior_config_list`

Occurrences: 7

Context: ...nfiguration for the `JukeboxVQVAE` model.         prior_config_list (`List[JukeboxPriorConfig]`, *optional*):        ...

[View in documentation](configuration_jukebox.py_docs.md)

### `prior_configs`

Occurrences: 6

Context: ...instance(prior_config_list[0], dict):             prior_configs = [JukeboxPriorConfig(**prior_config) for prior_c...

[View in documentation](configuration_jukebox.py_docs.md)

### `prior_idx`

Occurrences: 3

Context: ...e:             prior_configs = []             for prior_idx in range(nb_priors):                 prior_config...

[View in documentation](configuration_jukebox.py_docs.md)

### `quick_gelu`

Occurrences: 2

Context: ...         act_fn (`str`, *optional*, defaults to `"quick_gelu"`):             Activation function.         alig...

[View in documentation](configuration_jukebox.py_docs.md)

### `raw_column_previous_row_attention`

Occurrences: 3

Context: ...n(layer):     return _FullDenseAttention[0]   def raw_column_previous_row_attention(layer):     return _RawColumnPreviousRowAttention...

[View in documentation](configuration_jukebox.py_docs.md)

### `res_conv_depth`

Occurrences: 9

Context: ...ampling a single window of length `n_ctx`         res_conv_depth (`int`, *optional*, defaults to 3):             D...

[View in documentation](configuration_jukebox.py_docs.md)

### `res_conv_width`

Occurrences: 9

Context: ...          `JukeboxMusicTokenConditioner`.         res_conv_width (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_jukebox.py_docs.md)

### `res_convolution_multiplier`

Occurrences: 8

Context: ...          `JukeboxMusicTokenConditioner`.         res_convolution_multiplier (`int`, *optional*, defaults to 1):             M...

[View in documentation](configuration_jukebox.py_docs.md)

### `res_dilation_cycle`

Occurrences: 9

Context: ...dden_dim` of the `JukeboxResConv1DBlock`.         res_dilation_cycle (`int`, *optional*):             Dilation cycle u...

[View in documentation](configuration_jukebox.py_docs.md)

### `res_dilation_growth_rate`

Occurrences: 8

Context: ...tioned on upper level             tokens.         res_dilation_growth_rate (`int`, *optional*, defaults to 1):             D...

[View in documentation](configuration_jukebox.py_docs.md)

### `res_downs_t`

Occurrences: 8

Context: ...ock of the `JukeboxMusicTokenConditioner`         res_downs_t (`List[int]`, *optional*, defaults to `[3, 2, 2]`...

[View in documentation](configuration_jukebox.py_docs.md)

### `res_strides_t`

Occurrences: 8

Context: ...es used in the audio conditioning network         res_strides_t (`List[int]`, *optional*, defaults to `[2, 2, 2]`...

[View in documentation](configuration_jukebox.py_docs.md)

### `resid_dropout`

Occurrences: 4

Context: ...ng used in the audio conditioning network         resid_dropout (`int`, *optional*, defaults to 0):             R...

[View in documentation](configuration_jukebox.py_docs.md)

### `sample_length`

Occurrences: 4

Context: ...or each level of the hierarchical VQ-VAE.         sample_length (`int`, *optional*, defaults to 1058304):        ...

[View in documentation](configuration_jukebox.py_docs.md)

### `sampling_rate`

Occurrences: 8

Context: ...al dropout used in the attention pattern.         sampling_rate (`int`, *optional*, defaults to 44100):          ...

[View in documentation](configuration_jukebox.py_docs.md)

### `separated_enc_dec`

Occurrences: 1

Context: ...arge_separated_enc_dec_w_lyrics,  # Used by large separated_enc_dec model with lyrics     "enc_dec_with_lyrics": enc_...

[View in documentation](configuration_jukebox.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...ks used in the `block_attn`. A sequence of length seq_len is factored as `[blocks, seq_len //             b...

[View in documentation](configuration_jukebox.py_docs.md)

### `summary_spread_attention`

Occurrences: 1

Context: ...nt`, *optional*):             Spread used in the `summary_spread_attention` pattern         timing_dims (`int`, *optional*, ...

[View in documentation](configuration_jukebox.py_docs.md)

### `timing_dims`

Occurrences: 9

Context: ...in the `summary_spread_attention` pattern         timing_dims (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_jukebox.py_docs.md)

### `to_dict`

Occurrences: 5

Context: ...ning          super().__init__(**kwargs)      def to_dict(self):         # Override the default to_dict to ...

[View in documentation](configuration_jukebox.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ration.      Example:      ```python     >>> from transformers import JukeboxModel, JukeboxConfig      >>> # Ini...

[View in documentation](configuration_jukebox.py_docs.md)

### `transpose_block_attn`

Occurrences: 25

Context: ...__)   _LARGE_ATTENTION = [     "block_attn",     "transpose_block_attn",     "prev_block_attn",     "block_attn",     "t...

[View in documentation](configuration_jukebox.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """Jukebox configuration"""  import os from typing import Union  from ....configuration_utils import...

[View in documentation](configuration_jukebox.py_docs.md)

### `vqvae_config`

Occurrences: 12

Context: ..."jukebox":             config_dict = config_dict["vqvae_config"]          if "model_type" in config_dict and has...

[View in documentation](configuration_jukebox.py_docs.md)

### `zero_out`

Occurrences: 8

Context: ...       Dimension of the timing embedding.         zero_out (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_jukebox.py_docs.md)

