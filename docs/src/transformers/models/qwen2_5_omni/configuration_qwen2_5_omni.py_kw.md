# Keywords: configuration_qwen2_5_omni.py

**File**: `src/transformers/models/qwen2_5_omni/configuration_qwen2_5_omni.py`
**Keywords extracted**: 154

---

## Keyword Index

### `AudioEncoder`

Occurrences: 2

Context: ...             The chunk for conv and flash attn in AudioEncoder.         output_dim (`int`, *optional*, defaults ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `PreTrainedConfig`

Occurrences: 24

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniAudioEncoderConfig`

Occurrences: 13

Context: ...elf.initializer_range = initializer_range   class Qwen2_5OmniAudioEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniBigVGANConfig`

Occurrences: 3

Context: ...(self)         super().__init__(**kwargs)   class Qwen2_5OmniBigVGANConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniConfig`

Occurrences: 4

Context: ...onfig)         super().__init__(**kwargs)   class Qwen2_5OmniConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniDiTConfig`

Occurrences: 3

Context: ...embeddings=tie_word_embeddings, **kwargs)   class Qwen2_5OmniDiTConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniTalkerConfig`

Occurrences: 6

Context: ...onfig          super().__init__(**kwargs)   class Qwen2_5OmniTalkerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniTalkerForConditionalGeneration`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`Qwen2_5OmniTalkerForConditionalGeneration`]. It is used to instantiate an     Qwen2.5-Omni-...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniTextConfig`

Occurrences: 6

Context: ...ndow         self.output_dim = output_dim   class Qwen2_5OmniTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniThinkerConfig`

Occurrences: 12

Context: ...mport Qwen2_5OmniThinkerForConditionalGeneration, Qwen2_5OmniThinkerConfig, Qwen2_5OmniAudioEncoderConfig, Qwen2_5OmniVision...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniThinkerForConditionalGeneration`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`Qwen2_5OmniThinkerForConditionalGeneration`]. It is used to instantiate an     Qwen2.5-Omni-...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniToken2WavConfig`

Occurrences: 7

Context: ..._sizes         super().__init__(**kwargs)   class Qwen2_5OmniToken2WavConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniToken2WavModel`

Occurrences: 2

Context: ...iguration class to store the configuration of a [`Qwen2_5OmniToken2WavModel`].     It is used to instantiate the Qwen2.5-Omni...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `Qwen2_5OmniVisionEncoderConfig`

Occurrences: 12

Context: ...g   logger = logging.get_logger(__name__)   class Qwen2_5OmniVisionEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `QwenOmni`

Occurrences: 2

Context: ...ts to 152064):             Vocabulary size of the QwenOmni model. Defines the number of different tokens tha...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `RopeParameters`

Occurrences: 9

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `SqueezeExcitationBlock`

Occurrences: 2

Context: ...          The number of attention channels in the SqueezeExcitationBlock.         enc_res2net_scale (`int`, *optional*, de...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...r"     base_config_key = "vision_config"      def __init__(         self,         depth=32,         hidden_s...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `attention_dropout`

Occurrences: 12

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `attribute_map`

Occurrences: 2

Context: ...`"""      model_type = "qwen2_5_omni_thinker"     attribute_map = {         "image_token_id": "image_token_index"...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `audio_config`

Occurrences: 16

Context: ...ializing a Qwen2_5OmniAudioEncoder config     >>> audio_config = Qwen2_5OmniAudioEncoderConfig()      >>> # Init...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `audio_end_token_id`

Occurrences: 8

Context: ...t token index to encode the audio prompt.         audio_end_token_id (`int`, *optional*, defaults to 151648):         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `audio_start_token_id`

Occurrences: 8

Context: ...nds of the chunk of audio and video data.         audio_start_token_id (`int`, *optional*, defaults to 151647):         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `audio_token_id`

Occurrences: 2

Context: ...  "video_token_id": "video_token_index",         "audio_token_id": "audio_token_index",     }     sub_configs = { ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `audio_token_index`

Occurrences: 10

Context: ...e config dictionary of the text backbone.         audio_token_index (`int`, *optional*, defaults to 151646):         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...   model_type = "qwen2_5_omni_vision_encoder"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `base_model_pp_plan`

Occurrences: 1

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `base_model_tp_plan`

Occurrences: 1

Context: ...parallel plan for base model `Qwen25OmniText`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `bigvgan_config`

Occurrences: 9

Context: ...ponsible for generating mel-spectrograms.         bigvgan_config ([`BigVGAN_Args`], *optional*):             Confi...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `block_size`

Occurrences: 3

Context: ...e,         max_position_embeddings=32768,         block_size=24,         look_ahead_layers=[10],         look_...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...ten named feed-forward) layer in encoder.         d_model (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `dit_config`

Occurrences: 9

Context: ...Config`] for more information.      Args:         dit_config ([`DiT_Args`], *optional*):             Configura...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ....*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {    ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `emb_dim`

Occurrences: 4

Context: ...dforward layer in each transformer block.         emb_dim (`int`, *optional*, defaults to 512):            ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `embedding_size`

Occurrences: 4

Context: ... token index to encode the end of vision.         embedding_size (`int`, *optional*, defaults to 3584):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `enable_audio_output`

Occurrences: 4

Context: ...ration of the underlying codec sub-model.         enable_audio_output (`bool`, *optional*, defaults to `True`): Whether...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `enc_attention_channels`

Occurrences: 4

Context: ... dilations for each layer in the encoder.         enc_attention_channels (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `enc_channels`

Occurrences: 4

Context: ...     The dimension of the encoder output.         enc_channels (`list[int]`, *optional*, defaults to `[256, 256,...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `enc_dilations`

Occurrences: 4

Context: ...rnel sizes for each layer in the encoder.         enc_dilations (`list[int]`, *optional*, defaults to `[1, 2, 3, ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `enc_dim`

Occurrences: 4

Context: ...ion of the pre-trained speaker embedding.         enc_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `enc_emb_dim`

Occurrences: 4

Context: ...dropout rate for the transformer blocks.          enc_emb_dim (`int`, *optional*, defaults to 192):            ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `enc_kernel_sizes`

Occurrences: 4

Context: ...each TDNN/SERes2Net layer in the encoder.         enc_kernel_sizes (`list[int]`, *optional*, defaults to `[5, 3, 3, ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `enc_se_channels`

Occurrences: 4

Context: ...cale of the Res2Net block in the encoder.         enc_se_channels (`int`, *optional*, defaults to 64):             ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `encoder_attention_heads`

Occurrences: 4

Context: ...2):             Number of encoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         encoder_ffn_dim (`int`, *optional*, defaults to 5120):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...            `Qwen2_5OmniProcessor` class.         encoder_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `ff_mult`

Occurrences: 5

Context: ...ttention heads in each transformer block.         ff_mult (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `full_attention`

Occurrences: 2

Context: ...i >= self.max_window_layers                 else "full_attention"                 for i in range(self.num_hidden_l...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `fullatt_block_indexes`

Occurrences: 3

Context: ...w_size=112,         out_hidden_size=3584,         fullatt_block_indexes=[7, 15, 23, 31],         initializer_range=0.02, ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `gate_proj`

Occurrences: 1

Context: ...lf_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "col...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         activation_dropout (`flo...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class Qwen2_5OmniVisionEncoderConfig(...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `get_text_config`

Occurrences: 2

Context: ...tput          super().__init__(**kwargs)      def get_text_config(self, *args, **kwargs):         """         Retur...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...lon used by the rms normalization layers.         head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `hidden_act`

Occurrences: 12

Context: ...           The size of the hidden layers.         hidden_act (`str`, *optional*, defaults to `"quick_gelu"`): ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...   Number of layers (depth) in the model.         hidden_size (`int`, *optional*, defaults to 3584):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `hidden_states`

Occurrences: 4

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...=rope_theta)         rope_config_validation(self, ignore_keys={"mrope_section"})   class Qwen2_5OmniThinkerConf...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `image_token_id`

Occurrences: 2

Context: ...n2_5_omni_thinker"     attribute_map = {         "image_token_id": "image_token_index",         "video_token_id": ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `image_token_index`

Occurrences: 10

Context: ...o token index to encode the audio prompt.         image_token_index (`int`, *optional*, defaults to 151655):         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...attention heads for each attention layer.         in_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `initializer_range`

Occurrences: 19

Context: ...   fullatt_block_indexes=[7, 15, 23, 31],         initializer_range=0.02,         **kwargs,     ):         super().__...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Qwen2VLModel`]         hid...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `intermediate_size`

Occurrences: 11

Context: ...den_size=3584,         hidden_act="silu",         intermediate_size=3420,         num_heads=16,         in_channels=3...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...all models). Only             relevant if `config.is_decoder=True`.         use_sliding_window (`bool`, *optio...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `key_value`

Occurrences: 2

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ... ```"""      model_type = "qwen2_5_omni_text"     keys_to_ignore_at_inference = ["past_key_values"]      # Default tensor paral...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `layer_type_validation`

Occurrences: 3

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `layer_types`

Occurrences: 14

Context: ... will use SWA (Sliding Window Attention).         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class Q...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `look_ahead_layers`

Occurrences: 3

Context: ..._embeddings=32768,         block_size=24,         look_ahead_layers=[10],         look_backward_layers=[0, 20],      ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `look_backward_layers`

Occurrences: 3

Context: ..._size=24,         look_ahead_layers=[10],         look_backward_layers=[0, 20],         repeats=2,         num_embeds=81...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `max_position_embeddings`

Occurrences: 13

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `max_source_positions`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         max_source_positions (`int`, *optional*, defaults to 1500):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `max_window_layers`

Occurrences: 12

Context: ...If not specified, will default to `4096`.         max_window_layers (`int`, *optional*, defaults to 28):             ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `mel_dim`

Occurrences: 9

Context: ...number of unique embeddings in the codec.         mel_dim (`int`, *optional*, defaults to 80):             ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ... `"quick_gelu"` and others as applicable.         mlp_ratio (`float`, *optional*, defaults to 4):            ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `model_type`

Occurrences: 9

Context: ... >>> configuration = model.config     ```"""      model_type = "qwen2_5_omni_vision_encoder"     base_config_k...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section"})   class Qwen2_5OmniThinkerConfig(PreTrainedCon...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `n_window`

Occurrences: 4

Context: ... that this model might ever be used with.         n_window (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `num_attention_heads`

Occurrences: 16

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 28):             ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `num_embeds`

Occurrences: 4

Context: ... times the codec embeddings are repeated.         num_embeds (`int`, *optional*, defaults to 8193):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...LP (Multi-Layer Perceptron) hidden layer.         num_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `num_hidden_layers`

Occurrences: 17

Context: ...ivation_dropout = activation_dropout         self.num_hidden_layers = encoder_layers         self.initializer_range =...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `num_key_value_heads`

Occurrences: 16

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `num_mel_bins`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_mel_bins (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `out_hidden_size`

Occurrences: 3

Context: ...al_patch_size=2,         window_size=112,         out_hidden_size=3584,         fullatt_block_indexes=[7, 15, 23, 3...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ... for conv and flash attn in AudioEncoder.         output_dim (`int`, *optional*, defaults to 3584):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ..._5_omni_text"     keys_to_ignore_at_inference = ["past_key_values"]      # Default tensor parallel plan for base mo...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...3):             Number of input channels.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `position_id_per_seconds`

Occurrences: 8

Context: ...o token index to encode the video prompt.         position_id_per_seconds (`int`, *optional*, defaults to 25):             ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `quick_gelu`

Occurrences: 2

Context: ...     hidden_act (`str`, *optional*, defaults to `"quick_gelu"`):             The non-linear activation functio...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 4

Context: ... of kernel sizes for each residual block.         resblock_dilation_sizes (`list[list[int]]`, *optional*, defaults to `[[1,...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 4

Context: ...channels in the initial upsampling layer.         resblock_kernel_sizes (`list[int]`, *optional*, defaults to `[3, 7, 11]...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `rms_norm_eps`

Occurrences: 8

Context: ... that this model might ever be used with.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `rope_config_validation`

Occurrences: 4

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `rope_parameters`

Occurrences: 14

Context: ...ut ratio for the attention probabilities.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `rope_scaling`

Occurrences: 12

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `rope_theta`

Occurrences: 14

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...vations inside the fully connected layer.         scale_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `seconds_per_chunk`

Occurrences: 8

Context: ... The increment of position id per second.         seconds_per_chunk (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...ext`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...            self.layer_types = [                 "sliding_attention"                 if self.sliding_window is not No...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `sliding_window`

Occurrences: 10

Context: ... Whether to use sliding window attention.         sliding_window (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `spatial_merge_size`

Occurrences: 8

Context: ... of the patches extracted from the input.         spatial_merge_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `standardize_rope_params`

Occurrences: 4

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `sub_configs`

Occurrences: 3

Context: ... "audio_token_id": "audio_token_index",     }     sub_configs = {         "audio_config": Qwen2_5OmniAudioEncod...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `talker_config`

Occurrences: 10

Context: ...tion of the underlying thinker sub-model.         talker_config (`dict`, *optional*): Configuration of the underl...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `temporal_patch_size`

Occurrences: 4

Context: ...size used for merging spatial dimensions.         temporal_patch_size (`int`, *optional*, defaults to 2):             T...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `text_config`

Occurrences: 14

Context: ...config dictionary of the vision backbone.         text_config (`dict`, *optional*):             The config dict...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `thinker_config`

Occurrences: 11

Context: ...Config`] for more information.      Args:         thinker_config (`dict`, *optional*): Configuration of the underl...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `tie_word_embeddings`

Occurrences: 7

Context: ...        use_cache: Optional[bool] = True,         tie_word_embeddings: Optional[bool] = False,         rope_parameters:...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...   This file was automatically generated from src/transformers/models/qwen2_5_omni/modular_qwen2_5_omni.py. #   ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 4

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         max...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `tts_codec_end_token_id`

Occurrences: 4

Context: ...n index to encode the start of tts codec.         tts_codec_end_token_id (`int`, *optional*, defaults to 8294):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `tts_codec_mask_token_id`

Occurrences: 4

Context: ...ken index to encode the pad of tts codec.         tts_codec_mask_token_id (`int`, *optional*, defaults to 8296):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `tts_codec_pad_token_id`

Occurrences: 4

Context: ...ken index to encode the end of tts codec.         tts_codec_pad_token_id (`int`, *optional*, defaults to 8292):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `tts_codec_start_token_id`

Occurrences: 4

Context: ...oken index to encode the pad of tts text.         tts_codec_start_token_id (`int`, *optional*, defaults to 8293):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `tts_text_end_token_id`

Occurrences: 4

Context: ...en index to encode the start of tts text.         tts_text_end_token_id (`int`, *optional*, defaults to 151861):         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `tts_text_pad_token_id`

Occurrences: 4

Context: ...oken index to encode the end of tts text.         tts_text_pad_token_id (`int`, *optional*, defaults to 151859):         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `tts_text_start_token_id`

Occurrences: 4

Context: ...ids` passed when calling [`Qwen2VLModel`]         tts_text_start_token_id (`int`, *optional*, defaults to 151860):         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ....mlp.gate_proj": "colwise",         "layers.*.mlp.up_proj": "colwise",         "layers.*.mlp.down_proj": "r...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `upsample_initial_channel`

Occurrences: 4

Context: ...    The dimension of the mel-spectrogram.         upsample_initial_channel (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 4

Context: ...sampling rates for each upsampling layer.         upsample_kernel_sizes (`list[int]`, *optional*, defaults to `[11, 7, 4,...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `upsample_rates`

Occurrences: 5

Context: ...f dilation sizes for each residual block.         upsample_rates (`list[int]`, *optional*, defaults to `[5, 3, 2, ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `use_cache`

Occurrences: 8

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `use_sliding_window`

Occurrences: 10

Context: ...    relevant if `config.is_decoder=True`.         use_sliding_window (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `user_token_id`

Occurrences: 4

Context: ...d token index to encode the audio prompt.         user_token_id (`int, *optional*, defaults to 872):             ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `video_token_id`

Occurrences: 2

Context: ...  "image_token_id": "image_token_index",         "video_token_id": "video_token_index",         "audio_token_id": ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `video_token_index`

Occurrences: 10

Context: ...e token index to encode the image prompt.         video_token_index (`int`, *optional*, defaults to 151656):         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `vision_config`

Occurrences: 15

Context: ...en2_5_omni_vision_encoder"     base_config_key = "vision_config"      def __init__(         self,         depth=3...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `vision_end_token_id`

Occurrences: 4

Context: ...oken index to encode the start of vision.         vision_end_token_id (`int`, *optional*, defaults to 151653):         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `vision_start_token_id`

Occurrences: 4

Context: ...en index to encode the mask of tts codec.         vision_start_token_id (`int`, *optional*, defaults to 151652):         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 152064):         ...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

### `window_size`

Occurrences: 3

Context: ...ge_size=2,         temporal_patch_size=2,         window_size=112,         out_hidden_size=3584,         fullat...

[View in documentation](configuration_qwen2_5_omni.py_docs.md)

