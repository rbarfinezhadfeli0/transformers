# Keywords: configuration_qwen3_omni_moe.py

**File**: `src/transformers/models/qwen3_omni_moe/configuration_qwen3_omni_moe.py`
**Keywords extracted**: 156

---

## Keyword Index

### `AudioEncoder`

Occurrences: 2

Context: ...             The chunk for conv and flash attn in AudioEncoder.         output_dim (`int`, *optional*, defaults ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `LayerScale`

Occurrences: 1

Context: ... defaults to 0.01):             Initial value for LayerScale applied in transformer blocks, helping stabilize ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Optional`

Occurrences: 87

Context: ...limitations under the License. from typing import Optional  from ...configuration_utils import PreTrainedCon...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 27

Context: ...port Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_util...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeAudioEncoderConfig`

Occurrences: 7

Context: ...g   logger = logging.get_logger(__name__)   class Qwen3OmniMoeAudioEncoderConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeCode2WavConfig`

Occurrences: 8

Context: ...ker_id         super().__init__(**kwargs)   class Qwen3OmniMoeCode2WavConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeConfig`

Occurrences: 4

Context: ...ding_attention"] * self.num_hidden_layers   class Qwen3OmniMoeConfig(PreTrainedConfig):     """     This is the config...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerCodePredictorConfig`

Occurrences: 8

Context: ...     self.video_token_id = video_token_id   class Qwen3OmniMoeTalkerCodePredictorConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerCodePredictorModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Qwen3OmniMoeTalkerCodePredictorModel`]. It is used to instantiate a     Qwen3OmniMoeTa...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerConfig`

Occurrences: 8

Context: ...beddings,             **kwargs,         )   class Qwen3OmniMoeTalkerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerTextConfig`

Occurrences: 8

Context: ...   self.num_code_groups = num_code_groups   class Qwen3OmniMoeTalkerTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTalkerTextModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Qwen3OmniMoeTalkerTextModel`]. It is used to instantiate a     Qwen3OmniMoeTa...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTextConfig`

Occurrences: 6

Context: ...visual_indexes = deepstack_visual_indexes   class Qwen3OmniMoeTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeTextModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Qwen3OmniMoeTextModel`]. It is used to instantiate a     Qwen3OmniMoeTe...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerConfig`

Occurrences: 8

Context: ...on", "interleaved", "mrope_interleaved"})   class Qwen3OmniMoeThinkerConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeThinkerModel`

Occurrences: 2

Context: ...:      ```python     >>> from transformers import Qwen3OmniMoeThinkerModel, Qwen3OmniMoeThinkerConfig      >>> # Initializin...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `Qwen3OmniMoeVisionEncoderConfig`

Occurrences: 4

Context: ...mple_hidden_size = downsample_hidden_size   class Qwen3OmniMoeVisionEncoderConfig(PreTrainedConfig):     model_type = "qwen3_omni_m...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `RopeParameters`

Occurrences: 11

Context: ...ype_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...el_type = "qwen3_omni_moe_audio_encoder"      def __init__(         self,         num_mel_bins: Optional[int...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `accept_hidden_layer`

Occurrences: 4

Context: ...ch token in the codec-generated sequence.         accept_hidden_layer (`int`, *optional*, defaults to 18):             ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `activation_dropout`

Occurrences: 4

Context: ... `"silu"` and `"gelu_new"` are supported.         activation_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `activation_function`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         activation_function (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `assistant_token_id`

Occurrences: 3

Context: ...token_id=8948,         user_token_id=872,         assistant_token_id=77091,         **kwargs,     ):         if thinke...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `attention_bias`

Occurrences: 16

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `attention_dropout`

Occurrences: 20

Context: ...s in the embeddings, encoder, and pooler.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ..._embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         "norm": (["hidden_...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `attribute_map`

Occurrences: 2

Context: ... "qwen3_omni_moe_thinker"     # Override parent's attribute_map as we use audio_token_id directly, not audio_toke...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `audio_config`

Occurrences: 10

Context: ...Config`] for more information.      Args:         audio_config (`dict`, *optional*):             The config dict...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `audio_start_token_id`

Occurrences: 8

Context: ... The increment of position id per second.         audio_start_token_id (`int`, *optional*, defaults to 151647):         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `audio_token_id`

Occurrences: 9

Context: ...e config dictionary of the text backbone.         audio_token_id (`int`, *optional*, defaults to 151646):         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `audio_token_index`

Occurrences: 1

Context: ...ribute_map as we use audio_token_id directly, not audio_token_index     attribute_map = {}     sub_configs = {       ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ... model_type = "qwen3_omni_moe_vision_encoder"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `base_model_pp_plan`

Occurrences: 3

Context: ...   "layers.*.mlp.down_proj": "rowwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inp...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `base_model_tp_plan`

Occurrences: 3

Context: ...rallel plan for base model `Qwen3OmniMoeText`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `code_predictor_config`

Occurrences: 14

Context: ...Config`] for more information.      Args:         code_predictor_config (`dict`, *optional*):             A dictionary of...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `codebook_size`

Occurrences: 4

Context: ...Config`] for more information.      Args:         codebook_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `codec_bos_id`

Occurrences: 4

Context: ...g token ID used in codec input sequences.         codec_bos_id (`int`, *optional*, defaults to 4197):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `codec_eos_token_id`

Occurrences: 4

Context: ... latent planning before audio generation.         codec_eos_token_id (`int`, *optional*, defaults to 4198):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `codec_nothink_id`

Occurrences: 4

Context: ...ed tokens during think-and-speak process.         codec_nothink_id (`int`, *optional*, defaults to 4203):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `codec_pad_id`

Occurrences: 4

Context: ...D marking the end of a thinking sequence.         codec_pad_id (`int`, *optional*, defaults to 4196):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `codec_think_bos_id`

Occurrences: 4

Context: ...nking step is required during generation.         codec_think_bos_id (`int`, *optional*, defaults to 4204):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `codec_think_eos_id`

Occurrences: 4

Context: ...ing the beginning of a thinking sequence.         codec_think_eos_id (`int`, *optional*, defaults to 4205):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...the License. from typing import Optional  from ...configuration_utils import PreTrainedConfig, layer_type_validation fr...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `conv_chunksize`

Occurrences: 3

Context: ...     n_window_infer: Optional[int] = 400,         conv_chunksize: Optional[int] = 500,         downsample_hidden_s...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...ten named feed-forward) layer in encoder.         d_model (`int`, *optional*, defaults to 1280):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `decoder_dim`

Occurrences: 4

Context: ...sively upsample feature maps to waveform.         decoder_dim (`int`, *optional*, defaults to 1536):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 10

Context: ...ut ratio for the attention probabilities.         decoder_sparse_step (`int`, *optional*, defaults to 1):             T...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `deepstack_visual_indexes`

Occurrences: 3

Context: ...84,         num_position_embeddings=2304,         deepstack_visual_indexes=[8, 16, 24],         initializer_range=0.02,     ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `down_proj`

Occurrences: 5

Context: ...proj": "colwise",         "layers.*.mlp.experts.*.down_proj": "rowwise",         "layers.*.mlp.gate_proj": "c...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `downsample_hidden_size`

Occurrences: 3

Context: ...     conv_chunksize: Optional[int] = 500,         downsample_hidden_size: Optional[int] = 480,         **kwargs,     ):   ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...wwise",     }     base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "la...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `enable_audio_output`

Occurrences: 4

Context: ...ion of the underlying code2wav sub-model.         enable_audio_output (`bool`, *optional*, defaults to `True`): Whether...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `encoder_attention_heads`

Occurrences: 4

Context: ...2):             Number of encoder layers.         encoder_attention_heads (`int`, *optional*, defaults to 20):             ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 4

Context: ...tention layer in the Transformer encoder.         encoder_ffn_dim (`int`, *optional*, defaults to 5120):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `encoder_layers`

Occurrences: 5

Context: ...           `Qwen3OmniMoeProcessor` class.         encoder_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...i >= self.max_window_layers                 else "full_attention"                 for i in range(self.num_hidden_l...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `gate_proj`

Occurrences: 5

Context: ...proj": "rowwise",         "layers.*.mlp.experts.*.gate_proj": "colwise",         "layers.*.mlp.experts.*.up_p...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"silu"` and `"gelu_new"` are supported.         activation_dropout (`flo...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...27,         hidden_size=1152,         hidden_act="gelu_pytorch_tanh",         intermediate_size=4304,         num_hea...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s from ...utils import logging   logger = logging.get_logger(__name__)   class Qwen3OmniMoeAudioEncoderConfig(...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `get_text_config`

Occurrences: 2

Context: ...en_id         super().__init__(**kwargs)      def get_text_config(self, decoder=False) -> "PreTrainedConfig":      ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...t is not specified, will default to `32`.         head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `hidden_act`

Occurrences: 19

Context: ...      depth=27,         hidden_size=1152,         hidden_act="gelu_pytorch_tanh",         intermediate_size=43...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ...__init__(         self,         depth=27,         hidden_size=1152,         hidden_act="gelu_pytorch_tanh",    ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `hidden_states`

Occurrences: 12

Context: ...t_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attention_mask"], ["hidden_states"]),         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...s,         )         rope_config_validation(self, ignore_keys={"mrope_section", "interleaved", "mrope_interleav...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `im_end_token_id`

Occurrences: 3

Context: ...t=True,         im_start_token_id=151644,         im_end_token_id=151645,         tts_pad_token_id=151671,         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `im_start_token_id`

Occurrences: 3

Context: ...g=None,         enable_audio_output=True,         im_start_token_id=151644,         im_end_token_id=151645,         t...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `image_token_id`

Occurrences: 8

Context: ...udio token id to encode the audio prompt.         image_token_id (`int`, *optional*, defaults to 151655):         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...rmediate_size=4304,         num_heads=16,         in_channels=3,         patch_size=16,         spatial_merge_s...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `initializer_range`

Occurrences: 23

Context: ...le embeddings by diving by sqrt(d_model).         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...base_model_pp_plan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidde...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 3

Context: ...lan = {         "embed_tokens": (["input_ids"], ["inputs_embeds"]),         "layers": (["hidden_states", "attenti...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `inputs_ids`

Occurrences: 3

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Qwen3OmniMoeTextModel`]   ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `intermediate_size`

Occurrences: 19

Context: ...,         hidden_act="gelu_pytorch_tanh",         intermediate_size=4304,         num_heads=16,         in_channels=3...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...n.q_proj": "colwise",         "layers.*.self_attn.k_proj": "colwise",         "layers.*.self_attn.v_proj":...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `key_value`

Occurrences: 3

Context: ...defaults to 4):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 3

Context: ...``"""      model_type = "qwen3_omni_moe_text"     keys_to_ignore_at_inference = ["past_key_values"]      # Default tensor paral...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `layer_scale_initial_scale`

Occurrences: 4

Context: ...pports `"silu"`, `"relu"`, `"gelu"`, etc.         layer_scale_initial_scale (`float`, *optional*, defaults to 0.01):         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `layer_type_validation`

Occurrences: 2

Context: ...m ...configuration_utils import PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `layer_types`

Occurrences: 8

Context: ... will use SWA (Sliding Window Attention).         layer_types (`list`, *optional*):             Attention patte...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `logging`

Occurrences: 2

Context: ...ion, standardize_rope_params from ...utils import logging   logger = logging.get_logger(__name__)   class Q...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 20

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 32768):          ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `max_source_positions`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         max_source_positions (`int`, *optional*, defaults to 1500):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `max_window_layers`

Occurrences: 3

Context: ...If not specified, will default to `4096`.         max_window_layers (`int`, *optional*, defaults to 28):             ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `mlp_only_layers`

Occurrences: 12

Context: ...  The aux loss factor for the total loss.         mlp_only_layers (`list[int]`, *optional*, defaults to `[]`):     ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `model_type`

Occurrences: 7

Context: ... >>> configuration = model.config     ```"""      model_type = "qwen3_omni_moe_audio_encoder"      def __init_...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...t PreTrainedConfig, layer_type_validation from ...modeling_rope_utils import RopeParameters, rope_config_validation, st...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 8

Context: ...          The frequency of the MoE layer.         moe_intermediate_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `mrope_interleaved`

Occurrences: 1

Context: ...lf, ignore_keys={"mrope_section", "interleaved", "mrope_interleaved"})   class Qwen3OmniMoeThinkerConfig(PreTrainedCo...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `mrope_section`

Occurrences: 1

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section", "interleaved", "mrope_interleaved"})   class Qw...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `n_window`

Occurrences: 4

Context: ... that this model might ever be used with.         n_window (`int`, *optional*, defaults to 100):            ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `n_window_infer`

Occurrences: 3

Context: ...        output_dim: Optional[int] = 3584,         n_window_infer: Optional[int] = 400,         conv_chunksize: Opt...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 8

Context: ...8):             Number of routed experts.         norm_topk_prob (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 20

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `num_code_groups`

Occurrences: 8

Context: ...    attention_dropout: Optional[int] = 0,         num_code_groups: Optional[int] = 32,         **kwargs,     ):    ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `num_experts`

Occurrences: 8

Context: ...:             Number of selected experts.         num_experts (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 8

Context: ...  Intermediate size of the routed expert.         num_experts_per_tok (`int`, *optional*, defaults to 8):             N...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...ch_tanh",         intermediate_size=4304,         num_heads=16,         in_channels=3,         patch_size=16,...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 20

Context: ...ivation_dropout = activation_dropout         self.num_hidden_layers = encoder_layers         self.initializer_range =...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 24

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 4):             T...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...         The list contains layer index, from 0 to num_layers-1 if we have num_layers layers             If `ml...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `num_mel_bins`

Occurrences: 4

Context: ...Config`] for more information.      Args:         num_mel_bins (`int`, *optional*, defaults to 128):            ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `num_position_embeddings`

Occurrences: 3

Context: ...tch_size=2,         out_hidden_size=3584,         num_position_embeddings=2304,         deepstack_visual_indexes=[8, 16, 24...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `num_quantizers`

Occurrences: 4

Context: ...mer blocks in the autoregressive decoder.         num_quantizers (`int`, *optional*, defaults to 16):             ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...n.v_proj": "colwise",         "layers.*.self_attn.o_proj": "rowwise",         "layers.*.mlp.experts.*.gate...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `out_hidden_size`

Occurrences: 3

Context: ...ge_size=2,         temporal_patch_size=2,         out_hidden_size=3584,         num_position_embeddings=2304,      ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ... for conv and flash attn in AudioEncoder.         output_dim (`int`, *optional*, defaults to 3584):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `output_router_logits`

Occurrences: 8

Context: ...ther to normalize the topk probabilities.         output_router_logits (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...mni_moe_text"     keys_to_ignore_at_inference = ["past_key_values"]      # Default tensor parallel plan for base mo...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `patch_size`

Occurrences: 3

Context: ...     num_heads=16,         in_channels=3,         patch_size=16,         spatial_merge_size=2,         tempora...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `position_id_per_seconds`

Occurrences: 8

Context: ...ideo token id to encode the video prompt.         position_id_per_seconds (`int`, *optional*, defaults to 25):             ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ase_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k_proj":...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 16

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `rope_config_validation`

Occurrences: 6

Context: ...rom ...modeling_rope_utils import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import log...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `rope_parameters`

Occurrences: 20

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `rope_scaling`

Occurrences: 16

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `rope_theta`

Occurrences: 20

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 8

Context: ...ng load balancing loss and router z-loss.         router_aux_loss_coef (`float`, *optional*, defaults to 0.001):        ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `scale_embedding`

Occurrences: 4

Context: ...vations inside the fully connected layer.         scale_embedding (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `self_attn`

Occurrences: 12

Context: ...ext`     base_model_tp_plan = {         "layers.*.self_attn.q_proj": "colwise",         "layers.*.self_attn.k...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `sliding_attention`

Occurrences: 2

Context: ...            self.layer_types = [                 "sliding_attention"                 if self.sliding_window is not No...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `sliding_window`

Occurrences: 17

Context: ... Whether to use sliding window attention.         sliding_window (`int`, *optional*, defaults to 4096):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `spatial_merge_size`

Occurrences: 3

Context: ...    in_channels=3,         patch_size=16,         spatial_merge_size=2,         temporal_patch_size=2,         out_hid...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `speaker_id`

Occurrences: 4

Context: ...n audio generation segment in the output.         speaker_id (`dict`, *optional*):             Speaker name to...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `standardize_rope_params`

Occurrences: 5

Context: ...ls import RopeParameters, rope_config_validation, standardize_rope_params from ...utils import logging   logger = logging.g...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `sub_configs`

Occurrences: 3

Context: ... not audio_token_index     attribute_map = {}     sub_configs = {         "audio_config": Qwen3OmniMoeAudioEnco...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `system_token_id`

Occurrences: 3

Context: ...=151672,         tts_eos_token_id=151673,         system_token_id=8948,         user_token_id=872,         assistan...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `talker_config`

Occurrences: 8

Context: ...tion of the underlying thinker sub-model.         talker_config (`dict`, *optional*): Configuration of the underl...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `temporal_patch_size`

Occurrences: 3

Context: ...ch_size=16,         spatial_merge_size=2,         temporal_patch_size=2,         out_hidden_size=3584,         num_posi...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `text_config`

Occurrences: 23

Context: ...config dictionary of the vision backbone.         text_config (`dict`, *optional*):             The config dict...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `thinker_config`

Occurrences: 9

Context: ...Config`] for more information.      Args:         thinker_config (`dict`, *optional*): Configuration of the underl...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `thinker_hidden_size`

Occurrences: 5

Context: ...ding to multi-codebook VQ representation.         thinker_hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `tie_word_embeddings`

Occurrences: 12

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...   This file was automatically generated from src/transformers/models/qwen3_omni_moe/modular_qwen3_omni_moe.py. ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 5

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         max...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `tts_bos_token_id`

Occurrences: 3

Context: ...=151645,         tts_pad_token_id=151671,         tts_bos_token_id=151672,         tts_eos_token_id=151673,         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `tts_eos_token_id`

Occurrences: 3

Context: ...=151671,         tts_bos_token_id=151672,         tts_eos_token_id=151673,         system_token_id=8948,         use...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `tts_pad_token_id`

Occurrences: 3

Context: ...d=151644,         im_end_token_id=151645,         tts_pad_token_id=151671,         tts_bos_token_id=151672,         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional  from ...configuration_utils impo...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `up_proj`

Occurrences: 5

Context: ...proj": "colwise",         "layers.*.mlp.experts.*.up_proj": "colwise",         "layers.*.mlp.experts.*.down...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `upsample_rates`

Occurrences: 4

Context: ...er for fine-grained audio reconstruction.         upsample_rates (`Tuple[int]`, *optional*, defaults to `(8, 5, 4,...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `upsampling_ratios`

Occurrences: 4

Context: ...ed in the final waveform synthesis stage.         upsampling_ratios (`Tuple[int]`, *optional*, defaults to `(2, 2)`):...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `use_sliding_window`

Occurrences: 3

Context: ... projection layers during self-attention.         use_sliding_window (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `user_token_id`

Occurrences: 7

Context: ...tart token id to encode the audio prompt.         user_token_id (`int`, *optional*, defaults to 872):            ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...n.k_proj": "colwise",         "layers.*.self_attn.v_proj": "colwise",         "layers.*.self_attn.o_proj":...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `video_token_id`

Occurrences: 8

Context: ...mage token id to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 151656):         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `vision_config`

Occurrences: 11

Context: ...3_omni_moe_vision_encoder"     base_config_key = "vision_config"      def __init__(         self,         depth=2...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `vision_start_token_id`

Occurrences: 4

Context: ... token ID used to represent video inputs.         vision_start_token_id (`int`, *optional*, defaults to 151652):         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...onfig`] for more information.       Args:         vocab_size (`int`, *optional*, defaults to 151936):         ...

[View in documentation](configuration_qwen3_omni_moe.py_docs.md)

