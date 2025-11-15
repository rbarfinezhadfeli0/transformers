# Keywords: modular_edgetam_video.py

**File**: `src/transformers/models/edgetam_video/modular_edgetam_video.py`
**Keywords extracted**: 306

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...import OutputRecorder  from ...activations import ACT2FN from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_edgetam_video.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 4

Context: ...lashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...py...

[View in documentation](modular_edgetam_video.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...o_docstring, ) from ..auto import CONFIG_MAPPING, AutoConfig from ..sam2_video.configuration_sam2_video import...

[View in documentation](modular_edgetam_video.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 2

Context: ...import (     auto_docstring, ) from ..auto import CONFIG_MAPPING, AutoConfig from ..sam2_video.configuration_sam2_...

[View in documentation](modular_edgetam_video.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...License.  import math from collections.abc import Callable from typing import Optional  import torch import ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamConfig`

Occurrences: 1

Context: ... model.config      >>> # We can also initialize a EdgeTamConfig from a EdgeTamVisionConfig, EdgeTamPromptEncoderC...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamMaskDecoderConfig`

Occurrences: 2

Context: ...ary of configuration options used to initialize [`EdgeTamMaskDecoderConfig`].         initializer_range (`float`, *optional*...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamPromptEncoderConfig`

Occurrences: 1

Context: ...alize a EdgeTamConfig from a EdgeTamVisionConfig, EdgeTamPromptEncoderConfig, and EdgeTamMaskDecoderConfig      >>> # Initiali...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoAttention`

Occurrences: 1

Context: ...s_sin", inv_freq.sin(), persistent=False)   class EdgeTamVideoAttention(Sam2VideoAttention):     pass   def apply_rotary_...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoConfig`

Occurrences: 18

Context: ...fig(Sam2VideoMaskDecoderConfig):     pass   class EdgeTamVideoConfig(Sam2VideoConfig):     r"""     [`EdgeTamVideoConf...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoFeedForward`

Occurrences: 1

Context: ...Encoder(Sam2VideoMemoryEncoder):     pass   class EdgeTamVideoFeedForward(Sam2VideoFeedForward):     pass   class EdgeTamVi...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoInferenceSession`

Occurrences: 4

Context: ...Model(Sam2VideoPreTrainedModel):     pass   class EdgeTamVideoInferenceSession(Sam2VideoInferenceSession):     pass   class Edge...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoLayerNorm`

Occurrences: 1

Context: ...user_hidden_act = memory_fuser_hidden_act   class EdgeTamVideoLayerNorm(Sam2VideoLayerNorm):     pass   class EdgeTamVide...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoMaskDecoderConfig`

Occurrences: 8

Context: ...g(Sam2VideoPromptEncoderConfig):     pass   class EdgeTamVideoMaskDecoderConfig(Sam2VideoMaskDecoderConfig):     pass   class Edg...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoMemoryAttention`

Occurrences: 1

Context: ...lf.dropout3(query)         return queries   class EdgeTamVideoMemoryAttention(Sam2VideoMemoryAttention):     def __init__(self,...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoMemoryAttentionLayer`

Occurrences: 1

Context: ...lf.dropout(self.act_fn(self.up_proj(x))))   class EdgeTamVideoMemoryAttentionLayer(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoMemoryAttentionMLP`

Occurrences: 2

Context: ...sion(Sam2VideoInferenceSession):     pass   class EdgeTamVideoMemoryAttentionMLP(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoMemoryEncoder`

Occurrences: 1

Context: ...   return super().forward(**super_kwargs)   class EdgeTamVideoMemoryEncoder(Sam2VideoMemoryEncoder):     pass   class EdgeTam...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoMemoryFuserCXBlock`

Occurrences: 1

Context: ...eoLayerNorm(Sam2VideoLayerNorm):     pass   class EdgeTamVideoMemoryFuserCXBlock(Sam2VideoMemoryFuserCXBlock):     pass   class Ed...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`EdgeTamVideoModel`]. It is used to instantiate a     EDGETAM model ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoPerceiverAttention`

Occurrences: 3

Context: ...en_states)))         return hidden_states   class EdgeTamVideoPerceiverAttention(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoPerceiverEncoderLayer`

Occurrences: 2

Context: ...)         return self.o_proj(attn_output)   class EdgeTamVideoPerceiverEncoderLayer(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoPerceiverMLP`

Occurrences: 3

Context: ...spose(0, 1)          return normed_output   class EdgeTamVideoPerceiverMLP(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoPerceiverResampler`

Occurrences: 2

Context: ...+ self_mlp_output          return latents   class EdgeTamVideoPerceiverResampler(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoPositionEmbeddingSine`

Occurrences: 2

Context: ...(Sam2VideoTwoWayAttentionBlock):     pass   class EdgeTamVideoPositionEmbeddingSine(Sam2VideoPositionEmbeddingSine):     # maxsize=2 ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoPreTrainedModel`

Occurrences: 2

Context: ...edForward(Sam2VideoFeedForward):     pass   class EdgeTamVideoPreTrainedModel(Sam2VideoPreTrainedModel):     pass   class EdgeT...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoPromptEncoderConfig`

Occurrences: 9

Context: ...onRotaryEmbedding,     rotate_pairwise, )   class EdgeTamVideoPromptEncoderConfig(Sam2VideoPromptEncoderConfig):     pass   class E...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoRoPECrossAttention`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class EdgeTamVideoRoPECrossAttention(nn.Module):     """Cross-attention with rotary po...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoRoPESelfAttention`

Occurrences: 2

Context: ...2)     return q_embed.type_as(q), k_embed   class EdgeTamVideoRoPESelfAttention(nn.Module):     """Self-attention with rotary pos...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoTwoWayAttentionBlock`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class EdgeTamVideoTwoWayAttentionBlock(Sam2VideoTwoWayAttentionBlock):     pass   class ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoVisionConfig`

Occurrences: 2

Context: ...      Args:         vision_config (Union[`dict`, `EdgeTamVideoVisionConfig`], *optional*):             Dictionary of configu...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoVisionEncoderOutput`

Occurrences: 1

Context: ...ck(Sam2VideoMemoryFuserCXBlock):     pass   class EdgeTamVideoVisionEncoderOutput(Sam2VideoVisionEncoderOutput):     pass   class E...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVideoVisionRotaryEmbedding`

Occurrences: 2

Context: ...t(Sam2VideoVisionEncoderOutput):     pass   class EdgeTamVideoVisionRotaryEmbedding(Sam2VideoVisionRotaryEmbedding):     def __init__...

[View in documentation](modular_edgetam_video.py_docs.md)

### `EdgeTamVisionConfig`

Occurrences: 3

Context: ...on     >>> from transformers import (     ...     EdgeTamVisionConfig,     ...     EdgeTamVideoPromptEncoderConfig,    ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...fig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_edgetam_video.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...Args:             current_vision_features (`torch.FloatTensor`):                 The current vision features us...

[View in documentation](modular_edgetam_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_edgetam_video.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...tentionMLP(config)          self.layer_norm1 = nn.LayerNorm(hidden_size)         self.layer_norm2 = nn.LayerN...

[View in documentation](modular_edgetam_video.py_docs.md)

### `MemDim`

Occurrences: 1

Context: ...ral_positional_encoding shape: (NumMaskMem, 1, 1, MemDim)             combined_memory_pos_embed = (       ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ormalize=True         )          self.layers = nn.ModuleList([EdgeTamVideoPerceiverEncoderLayer(config) for _ ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `NumMaskMem`

Occurrences: 1

Context: ... self.memory_temporal_positional_encoding shape: (NumMaskMem, 1, 1, MemDim)             combined_memory_pos_em...

[View in documentation](modular_edgetam_video.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...ollections.abc import Callable from typing import Optional  import torch import torch.nn as nn import torch....

[View in documentation](modular_edgetam_video.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...rtition, ) from transformers.utils.generic import OutputRecorder  from ...activations import ACT2FN from ...config...

[View in documentation](modular_edgetam_video.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... import ACT2FN from ...configuration_utils import PreTrainedConfig from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_edgetam_video.py_docs.md)

### `RoPE`

Occurrences: 12

Context: ... 16]`):             The key feature sizes for the RoPE positional encoding in memory attention.         ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `SeqLen`

Occurrences: 4

Context: ... if self.num_maskmem == 0:             # Permute (SeqLen, Batch, Channels) -> (Batch, Channels, SeqLen) th...

[View in documentation](modular_edgetam_video.py_docs.md)

### `Tensor`

Occurrences: 76

Context: ...n import torch.utils.checkpoint from torch import Tensor  from transformers.models.sam2.modeling_sam2 impo...

[View in documentation](modular_edgetam_video.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...TENTION_FUNCTIONS from ...processing_utils import Unpack from ...pytorch_utils import compile_compatible_m...

[View in documentation](modular_edgetam_video.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...itting         if dim % 4 != 0:             raise ValueError("Dimension must be divisible by 4 for axial RoPE"...

[View in documentation](modular_edgetam_video.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...g": EdgeTamVideoMaskDecoderConfig,     }      def __init__(         self,         vision_config=None,       ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `_build_memory_attention_inputs`

Occurrences: 2

Context: ...ampler(config)          self.post_init()      def _build_memory_attention_inputs(         self,         temporal_positions_and_pre...

[View in documentation](modular_edgetam_video.py_docs.md)

### `_encode_new_memory`

Occurrences: 1

Context: ...)         return conditioned_feature_map      def _encode_new_memory(         self,         current_vision_feats: torc...

[View in documentation](modular_edgetam_video.py_docs.md)

### `_forward_1d`

Occurrences: 2

Context: ...nts_1d > 0:             latents_1d, pos_1d = self._forward_1d(hidden_states, positional_encoding)             o...

[View in documentation](modular_edgetam_video.py_docs.md)

### `_forward_2d`

Occurrences: 2

Context: ...nts_2d > 0:             latents_2d, pos_2d = self._forward_2d(hidden_states)             output_latents.append(...

[View in documentation](modular_edgetam_video.py_docs.md)

### `_prepare_memory_conditioned_features`

Occurrences: 1

Context: ...ory_positional_embeddings_to_concatenate      def _prepare_memory_conditioned_features(         self,         inference_session: EdgeTam...

[View in documentation](modular_edgetam_video.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ...out(config.memory_attention_dropout)         self.act_fn = ACT2FN[config.memory_attention_mlp_hidden_act] ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `apply_rotary_pos_emb_2d_cross_attn`

Occurrences: 2

Context: ...turn q_embed.type_as(q), k_embed.type_as(k)   def apply_rotary_pos_emb_2d_cross_attn(     q: torch.Tensor,     k: torch.Tensor,     co...

[View in documentation](modular_edgetam_video.py_docs.md)

### `apply_rotary_pos_emb_2d_self_attn`

Occurrences: 2

Context: ...ideoAttention(Sam2VideoAttention):     pass   def apply_rotary_pos_emb_2d_self_attn(     q: torch.Tensor,     k: torch.Tensor,     co...

[View in documentation](modular_edgetam_video.py_docs.md)

### `attention`

Occurrences: 34

Context: ...g to the specified arguments, defining the memory attention, memory encoder, and image encoder     configs. I...

[View in documentation](modular_edgetam_video.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...rceiver_resampler_attention_head_dim         self.attention_dropout = config.perceiver_resampler_attention_dropout   ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `attention_interface`

Occurrences: 9

Context: ..._self_attn(query, key, cos=cos, sin=sin)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_edgetam_video.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...,             key,             value,             attention_mask=None,             dropout=0.0 if not self.trainin...

[View in documentation](modular_edgetam_video.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `attn_weights`

Occurrences: 4

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...tible_method_lru_cache from ...utils import (     auto_docstring, ) from ..auto import CONFIG_MAPPING, AutoConfig ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `backbone_feature_sizes`

Occurrences: 2

Context: ...ls = self.hidden_dim         height, width = self.backbone_feature_sizes[-1]         device = current_vision_features.devi...

[View in documentation](modular_edgetam_video.py_docs.md)

### `batch_size`

Occurrences: 33

Context: ...       return q_embed.type_as(q), k_excluded      batch_size, num_heads, k_seq_len, channels_per_head = k_for_...

[View in documentation](modular_edgetam_video.py_docs.md)

### `both`

Occurrences: 2

Context: ...2 because we need to cache the forward method for both memory encoder and perceiver resampler     @compi...

[View in documentation](modular_edgetam_video.py_docs.md)

### `channels_per_head`

Occurrences: 7

Context: ...k_excluded      batch_size, num_heads, k_seq_len, channels_per_head = k_for_rope.shape      # Handle temporal/spatial...

[View in documentation](modular_edgetam_video.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from typing import Optional  impo...

[View in documentation](modular_edgetam_video.py_docs.md)

### `combined_latents`

Occurrences: 2

Context: ...tput_positional_encodings.append(pos_2d)          combined_latents = torch.cat(output_latents, dim=1)          combi...

[View in documentation](modular_edgetam_video.py_docs.md)

### `combined_memory`

Occurrences: 2

Context: ... memories and their positional embeddings         combined_memory = torch.cat(memories_to_concatenate, dim=0)      ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `combined_memory_pos_embed`

Occurrences: 2

Context: ...ing shape: (NumMaskMem, 1, 1, MemDim)             combined_memory_pos_embed = (                 spatial_memory_pos_embed + se...

[View in documentation](modular_edgetam_video.py_docs.md)

### `combined_memory_positional_embeddings`

Occurrences: 2

Context: ...torch.cat(memories_to_concatenate, dim=0)         combined_memory_positional_embeddings = torch.cat(memory_positional_embeddings_to_conca...

[View in documentation](modular_edgetam_video.py_docs.md)

### `combined_positional_encoding`

Occurrences: 3

Context: ...tents = torch.cat(output_latents, dim=1)          combined_positional_encoding = None         if positional_encoding is not None...

[View in documentation](modular_edgetam_video.py_docs.md)

### `compile_compatible_method_lru_cache`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import compile_compatible_method_lru_cache from ...utils import (     auto_docstring, ) from...

[View in documentation](modular_edgetam_video.py_docs.md)

### `conditioned_feature_map`

Occurrences: 4

Context: ...e to (Batch, Channels, Height, Width)             conditioned_feature_map = conditioned_feature_map_flat.permute(1, 2, 0).v...

[View in documentation](modular_edgetam_video.py_docs.md)

### `conditioned_feature_map_flat`

Occurrences: 4

Context: ...s has shape (SeqLen, Batch, Channels)             conditioned_feature_map_flat = current_vision_features + self.no_memory_embedd...

[View in documentation](modular_edgetam_video.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...corder  from ...activations import ACT2FN from ...configuration_utils import PreTrainedConfig from ...modeling_flash_at...

[View in documentation](modular_edgetam_video.py_docs.md)

### `cos_k`

Occurrences: 9

Context: ...    cos: torch.Tensor,     sin: torch.Tensor,     cos_k: torch.Tensor,     sin_k: torch.Tensor,     num_k...

[View in documentation](modular_edgetam_video.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...Config):         super().__init__()          self.cross_attention = EdgeTamVideoPerceiverAttention(config)         ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `cross_attention_output`

Occurrences: 2

Context: ...t = self.layer_norm_input(input_features)         cross_attention_output = self.cross_attention(             query=normali...

[View in documentation](modular_edgetam_video.py_docs.md)

### `cross_attn_image`

Occurrences: 2

Context: ...dgeTamVideoRoPESelfAttention(config)         self.cross_attn_image = EdgeTamVideoRoPECrossAttention(config, kv_in_di...

[View in documentation](modular_edgetam_video.py_docs.md)

### `current_feature_map`

Occurrences: 2

Context: ...ight * Width for the last feature map             current_feature_map = current_vision_features.permute(1, 2, 0).view( ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `current_vision_feats`

Occurrences: 3

Context: ...    def _encode_new_memory(         self,         current_vision_feats: torch.Tensor,         pred_masks_high_res: torch...

[View in documentation](modular_edgetam_video.py_docs.md)

### `current_vision_features`

Occurrences: 12

Context: ...        )      def forward(         self,         current_vision_features: torch.Tensor,         memory: torch.Tensor,     ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `current_vision_position_embeddings`

Occurrences: 5

Context: ...rch.Tensor,         memory: torch.Tensor,         current_vision_position_embeddings: Optional[Tensor] = None,         memory_posision...

[View in documentation](modular_edgetam_video.py_docs.md)

### `current_vision_positional_embeddings`

Occurrences: 3

Context: ...rent_vision_features: list[torch.Tensor],         current_vision_positional_embeddings: list[torch.Tensor],         num_total_frames: in...

[View in documentation](modular_edgetam_video.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ...hidden_size, self.intermediate_size)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_edgetam_video.py_docs.md)

### `dropout_p`

Occurrences: 4

Context: ...self.internal_dim, self.hidden_size)         self.dropout_p = config.memory_attention_rope_dropout      def f...

[View in documentation](modular_edgetam_video.py_docs.md)

### `eager_attention_forward`

Occurrences: 4

Context: ...ansformers.models.sam2.modeling_sam2 import (     eager_attention_forward,     window_partition, ) from transformers.utils....

[View in documentation](modular_edgetam_video.py_docs.md)

### `edgetam_video`

Occurrences: 1

Context: ...ask_decoder_config)     ```"""      model_type = "edgetam_video"     sub_configs = {         "vision_config": Aut...

[View in documentation](modular_edgetam_video.py_docs.md)

### `enable_occlusion_spatial_embedding`

Occurrences: 4

Context: ...e sigmoid function in the memory encoder.         enable_occlusion_spatial_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `enable_temporal_pos_encoding_for_object_pointers`

Occurrences: 4

Context: ...number of object pointers in the encoder.         enable_temporal_pos_encoding_for_object_pointers (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `end_x`

Occurrences: 8

Context: ...   def __init__(self, config: EdgeTamVideoConfig, end_x: Optional[int] = None, end_y: Optional[int] = Non...

[View in documentation](modular_edgetam_video.py_docs.md)

### `end_y`

Occurrences: 5

Context: ... EdgeTamVideoConfig, end_x: Optional[int] = None, end_y: Optional[int] = None):         nn.Module.__init_...

[View in documentation](modular_edgetam_video.py_docs.md)

### `flattened_features`

Occurrences: 2

Context: ...d.unsqueeze(0).expand(batch_size, -1, -1)         flattened_features = hidden_states.permute(0, 2, 3, 1).flatten(1, 2)...

[View in documentation](modular_edgetam_video.py_docs.md)

### `flattened_indices`

Occurrences: 3

Context: ...sition indices for axial rotary embedding         flattened_indices = torch.arange(end_x * end_y, dtype=torch.long)  ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `forward`

Occurrences: 12

Context: ...p = config.memory_attention_rope_dropout      def forward(         self,         query: torch.Tensor,      ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `frame_idx`

Occurrences: 4

Context: ...ce_session: EdgeTamVideoInferenceSession,         frame_idx: int,         obj_idx: int,         is_initial_co...

[View in documentation](modular_edgetam_video.py_docs.md)

### `freqs_x`

Occurrences: 2

Context: ...ed_indices, end_x, rounding_mode="floor")         freqs_x = torch.outer(x_positions, freqs).float()        ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `freqs_y`

Occurrences: 2

Context: ...= torch.outer(x_positions, freqs).float()         freqs_y = torch.outer(y_positions, freqs).float()        ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `head_dim`

Occurrences: 25

Context: ...:         q: Query tensor of shape (..., seq_len, head_dim)         k: Key tensor of shape (..., seq_len, he...

[View in documentation](modular_edgetam_video.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...sion_features.size(1)         num_channels = self.hidden_dim         height, width = self.backbone_feature_siz...

[View in documentation](modular_edgetam_video.py_docs.md)

### `hidden_size`

Occurrences: 31

Context: ...nit__()         self.config = config         self.hidden_size = config.memory_attention_hidden_size         sel...

[View in documentation](modular_edgetam_video.py_docs.md)

### `hidden_states`

Occurrences: 16

Context: ...   self.act_fn = nn.GELU()      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modular_edgetam_video.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...mber of memory slots for the mask memory.         image_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `inference_session`

Occurrences: 4

Context: ...emory_conditioned_features(         self,         inference_session: EdgeTamVideoInferenceSession,         frame_idx:...

[View in documentation](modular_edgetam_video.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... initialize [`EdgeTamMaskDecoderConfig`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `inner_dim`

Occurrences: 6

Context: ...rceiver_resampler_attention_dropout          self.inner_dim = self.head_dim * self.num_attention_heads       ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `input_features`

Occurrences: 2

Context: ...     self,         latents: torch.Tensor,         input_features: torch.Tensor,         positional_encoding: Optio...

[View in documentation](modular_edgetam_video.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ... config.memory_attention_hidden_size         self.intermediate_size = config.memory_attention_mlp_hidden_size        ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `internal_dim`

Occurrences: 12

Context: ... config.memory_attention_hidden_size         self.internal_dim = self.hidden_size // config.memory_attention_dow...

[View in documentation](modular_edgetam_video.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ...= torch.outer(y_positions, freqs).float()         inv_freq = torch.cat([freqs_x, freqs_y], dim=-1)         i...

[View in documentation](modular_edgetam_video.py_docs.md)

### `is_causal`

Occurrences: 9

Context: ...  self.scaling = self.head_dim**-0.5         self.is_causal = False          self.q_proj = nn.Linear(self.hid...

[View in documentation](modular_edgetam_video.py_docs.md)

### `is_initial_conditioning_frame`

Occurrences: 3

Context: ...    frame_idx: int,         obj_idx: int,         is_initial_conditioning_frame: bool,         current_vision_features: list[torc...

[View in documentation](modular_edgetam_video.py_docs.md)

### `is_mask_from_pts`

Occurrences: 2

Context: ...       object_score_logits: torch.Tensor,         is_mask_from_pts: bool,     ) -> tuple[torch.Tensor, list[torch.Te...

[View in documentation](modular_edgetam_video.py_docs.md)

### `is_obj_appearing`

Occurrences: 2

Context: ...tial_embedding_parameter is not None:             is_obj_appearing = (object_score_logits > 0).float()             m...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_embed`

Occurrences: 7

Context: ...ame embeddings as queries for self-attention)     k_embed = k.float()  # force upscale to float32 as in the...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_excluded`

Occurrences: 3

Context: ...: num_total_k_tokens - num_k_exclude_rope, :]     k_excluded = k[..., num_total_k_tokens - num_k_exclude_rope ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_final`

Occurrences: 4

Context: ...heads, repeat_freqs_k, -1, channels_per_head)     k_final = torch.cat([k_temporal_reshaped, k_spatial_resha...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_for_rope`

Occurrences: 4

Context: ...ointers)     num_total_k_tokens = k.shape[-2]     k_for_rope = k[..., : num_total_k_tokens - num_k_exclude_rop...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_grouped`

Occurrences: 3

Context: ... Reshape and separate temporal/spatial tokens     k_grouped = k_for_rope.view(batch_size, num_heads, repeat_f...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ...self.hidden_size, self.internal_dim)         self.k_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_rope_input`

Occurrences: 2

Context: ...ead)      # Only apply RoPE to spatial tokens     k_rope_input = k_spatial      # Prepare position embeddings fo...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_seq_len`

Occurrences: 3

Context: ...ype_as(q), k_excluded      batch_size, num_heads, k_seq_len, channels_per_head = k_for_rope.shape      # Hand...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_spatial`

Occurrences: 2

Context: ...batch_size, num_heads, -1, channels_per_head)     k_spatial = k_grouped[..., temporal_tokens:, :].reshape(bat...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_spatial_embed`

Occurrences: 5

Context: ...eqs_k, 1)      # Apply RoPE to spatial tokens     k_spatial_embed = k_rope_input.float()     k_spatial_embed = (k_s...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_spatial_reshaped`

Occurrences: 2

Context: ...l + spatial tokens back to original structure     k_spatial_reshaped = k_spatial_embed.view(batch_size, num_heads, rep...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_temporal`

Occurrences: 2

Context: ...freqs_k, tokens_per_group, channels_per_head)     k_temporal = k_grouped[..., :temporal_tokens, :].reshape(bat...

[View in documentation](modular_edgetam_video.py_docs.md)

### `k_temporal_reshaped`

Occurrences: 2

Context: ...heads, repeat_freqs_k, -1, channels_per_head)     k_temporal_reshaped = k_temporal.view(batch_size, num_heads, repeat_f...

[View in documentation](modular_edgetam_video.py_docs.md)

### `key_point_embedding`

Occurrences: 3

Context: ...   queries: Tensor,         keys: Tensor,         key_point_embedding: Tensor,         rope_position_embeddings: tuple[...

[View in documentation](modular_edgetam_video.py_docs.md)

### `kv_in_dim`

Occurrences: 6

Context: ...   def __init__(self, config: EdgeTamVideoConfig, kv_in_dim: int):         super().__init__()         self.co...

[View in documentation](modular_edgetam_video.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...kens,             )          normed_output = self.layer_norm(output)          # Convert back to seq first     ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `layer_norm_input`

Occurrences: 2

Context: ...moved from attention classes to here         self.layer_norm_input = nn.LayerNorm(config.perceiver_resampler_hidden_...

[View in documentation](modular_edgetam_video.py_docs.md)

### `layer_norm_latents`

Occurrences: 2

Context: ...fig.perceiver_resampler_hidden_size)         self.layer_norm_latents = nn.LayerNorm(config.perceiver_resampler_hidden_...

[View in documentation](modular_edgetam_video.py_docs.md)

### `layer_norm_self`

Occurrences: 2

Context: ...fig.perceiver_resampler_hidden_size)         self.layer_norm_self = nn.LayerNorm(config.perceiver_resampler_hidden_...

[View in documentation](modular_edgetam_video.py_docs.md)

### `mask_decoder_attentions`

Occurrences: 1

Context: ..._load_unexpected = []     _can_record_outputs = {"mask_decoder_attentions": OutputRecorder(EdgeTamVideoTwoWayAttentionBlock...

[View in documentation](modular_edgetam_video.py_docs.md)

### `mask_decoder_config`

Occurrences: 13

Context: ...lize [`EdgeTamVideoPromptEncoderConfig`].         mask_decoder_config (Union[`dict`, `EdgeTamVideoMaskDecoderConfig`], ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `mask_downsampler_embed_dim`

Occurrences: 4

Context: ...f output channels for the memory encoder.         mask_downsampler_embed_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `mask_downsampler_hidden_act`

Occurrences: 4

Context: ...he total stride for the mask downsampler.         mask_downsampler_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `mask_downsampler_kernel_size`

Occurrences: 4

Context: ... of the memory fuser feedforward network.         mask_downsampler_kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `mask_downsampler_padding`

Occurrences: 4

Context: ...     The stride for the mask downsampler.         mask_downsampler_padding (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `mask_downsampler_stride`

Occurrences: 4

Context: ...The kernel size for the mask downsampler.         mask_downsampler_stride (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `mask_downsampler_total_stride`

Occurrences: 4

Context: ...    The padding for the mask downsampler.         mask_downsampler_total_stride (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `mask_for_mem`

Occurrences: 7

Context: ...           # binarize the mask logits             mask_for_mem = (pred_masks_high_res > 0).to(pred_masks_high_re...

[View in documentation](modular_edgetam_video.py_docs.md)

### `maskmem_features`

Occurrences: 9

Context: ...)             memory_features = prev_output_data["maskmem_features"].to(device, non_blocking=True)             memor...

[View in documentation](modular_edgetam_video.py_docs.md)

### `maskmem_pos_enc`

Occurrences: 9

Context: ...     spatial_memory_pos_embed = prev_output_data["maskmem_pos_enc"].to(device, non_blocking=True)             spati...

[View in documentation](modular_edgetam_video.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from typing ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `max_object_pointers_in_encoder`

Occurrences: 4

Context: ...her to use multimask output for tracking.         max_object_pointers_in_encoder (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `max_object_pointers_to_use`

Occurrences: 2

Context: ...ointers         temporal_offsets, pointer_tokens, max_object_pointers_to_use = self._get_object_pointers(             inferenc...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memories_to_concatenate`

Occurrences: 8

Context: ...s frames.          Returns:             Tuple of (memories_to_concatenate, memory_positional_embeddings_to_concatenate).   ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention`

Occurrences: 1

Context: ...anism         conditioned_feature_map_flat = self.memory_attention(             current_vision_features=current_visi...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention_downsample_rate`

Occurrences: 7

Context: ... attention layer in the memory attention.         memory_attention_downsample_rate (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention_dropout`

Occurrences: 8

Context: ...d network in the memory attention module.         memory_attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention_hidden_size`

Occurrences: 9

Context: ... positional encoding for object pointers.         memory_attention_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention_mlp_hidden_act`

Occurrences: 5

Context: ...d network in the memory attention module.         memory_attention_mlp_hidden_act (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention_mlp_hidden_size`

Occurrences: 5

Context: ...downsample rate for the attention layers.         memory_attention_mlp_hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention_num_attention_heads`

Occurrences: 9

Context: ...of layers in the memory attention module.         memory_attention_num_attention_heads (`int`, *optional*, defaults to 1):             N...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention_num_layers`

Occurrences: 4

Context: ...ty of the memory attention hidden states.         memory_attention_num_layers (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention_rope_dropout`

Occurrences: 6

Context: ... positional encoding in memory attention.         memory_attention_rope_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention_rope_feat_sizes`

Occurrences: 8

Context: ...0):             The Rope theta parameter.         memory_attention_rope_feat_sizes (`Tuple[int, int]`, *optional*, defaults to `[64,...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention_rope_k_sizes`

Occurrences: 9

Context: ...e sizes for the Rope positional encoding.         memory_attention_rope_k_sizes (`List[int]`, *optional*, defaults to `[16, 16]`)...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_attention_rope_theta`

Occurrences: 5

Context: ...out rate for the memory attention module.         memory_attention_rope_theta (`float`, *optional*, defaults to 10000):        ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_encoder`

Occurrences: 1

Context: ...         maskmem_features, maskmem_pos_enc = self.memory_encoder(             pix_feat,             mask_for_mem, ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_encoder_hidden_size`

Occurrences: 4

Context: ...ention layers in the perceiver resampler.         memory_encoder_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_encoder_output_channels`

Occurrences: 4

Context: ...lity of the memory encoder hidden states.         memory_encoder_output_channels (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_features`

Occurrences: 2

Context: ...nels, H, W) -> (H*W, Batch, Channels)             memory_features = prev_output_data["maskmem_features"].to(device,...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_fuser_embed_dim`

Occurrences: 4

Context: ...The number of layers in the memory fuser.         memory_fuser_embed_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_fuser_hidden_act`

Occurrences: 4

Context: ... for the layer scale in the memory fuser.         memory_fuser_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_fuser_intermediate_dim`

Occurrences: 4

Context: ...ension of the mask downsampler embedding.         memory_fuser_intermediate_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_fuser_kernel_size`

Occurrences: 4

Context: ... dimension of the memory fuser embedding.         memory_fuser_kernel_size (`int`, *optional*, defaults to 7):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_fuser_layer_scale_init_value`

Occurrences: 4

Context: ...        The padding for the memory fuser.         memory_fuser_layer_scale_init_value (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_fuser_num_layers`

Occurrences: 4

Context: ...ivation function in the mask downsampler.         memory_fuser_num_layers (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_fuser_padding`

Occurrences: 4

Context: ...    The kernel size for the memory fuser.         memory_fuser_padding (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_posision_embeddings`

Occurrences: 6

Context: ...tion_embeddings: Optional[Tensor] = None,         memory_posision_embeddings: Optional[Tensor] = None,         num_object_poin...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_positional_embeddings_to_concatenate`

Occurrences: 7

Context: ...s:             Tuple of (memories_to_concatenate, memory_positional_embeddings_to_concatenate).         """         memories_to_concatenate = [...

[View in documentation](modular_edgetam_video.py_docs.md)

### `memory_temporal_positional_encoding`

Occurrences: 2

Context: ...d temporal positional encoding             # self.memory_temporal_positional_encoding shape: (NumMaskMem, 1, 1, MemDim)             com...

[View in documentation](modular_edgetam_video.py_docs.md)

### `mlp_output`

Occurrences: 2

Context: ...s + self.dropout(cross_attention_output)          mlp_output = self.mlp(latents)         latents = latents + m...

[View in documentation](modular_edgetam_video.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...oder_config, mask_decoder_config)     ```"""      model_type = "edgetam_video"     sub_configs = {         "vi...

[View in documentation](modular_edgetam_video.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_util...

[View in documentation](modular_edgetam_video.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_edgetam_video.py_docs.md)

### `multimask_max_pt_num`

Occurrences: 4

Context: ...er of points to trigger multimask output.         multimask_max_pt_num (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `multimask_min_pt_num`

Occurrences: 4

Context: ... output multiple masks from the SAM head.         multimask_min_pt_num (`int`, *optional*, defaults to 0):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `multimask_output_for_tracking`

Occurrences: 4

Context: ...er of points to trigger multimask output.         multimask_output_for_tracking (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `multimask_output_in_sam`

Occurrences: 4

Context: ... enable spatial embedding for occlusions.         multimask_output_in_sam (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `new_shape`

Occurrences: 8

Context: ..._size, point_batch_size = query.shape[:2]         new_shape = (batch_size * point_batch_size, -1, self.num_at...

[View in documentation](modular_edgetam_video.py_docs.md)

### `no_memory_embedding`

Occurrences: 1

Context: ...feature_map_flat = current_vision_features + self.no_memory_embedding             # Reshape to (Batch, Channels, Height...

[View in documentation](modular_edgetam_video.py_docs.md)

### `non_blocking`

Occurrences: 2

Context: ...= prev_output_data["maskmem_features"].to(device, non_blocking=True)             memories_to_concatenate.append(...

[View in documentation](modular_edgetam_video.py_docs.md)

### `normalized_input`

Occurrences: 3

Context: ...atents = self.layer_norm_latents(latents)         normalized_input = self.layer_norm_input(input_features)         c...

[View in documentation](modular_edgetam_video.py_docs.md)

### `normalized_latents`

Occurrences: 2

Context: ...       # Cross attention with layer norms         normalized_latents = self.layer_norm_latents(latents)         normal...

[View in documentation](modular_edgetam_video.py_docs.md)

### `normalized_latents_self`

Occurrences: 4

Context: ...         # Self attention with layer norm         normalized_latents_self = self.layer_norm_self(latents)         self_atte...

[View in documentation](modular_edgetam_video.py_docs.md)

### `normed_output`

Occurrences: 4

Context: ...num_spatial_memory_tokens,             )          normed_output = self.layer_norm(output)          # Convert back...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...fig.memory_attention_downsample_rate         self.num_attention_heads = config.memory_attention_num_attention_heads    ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...ch_size = current_vision_features.size(1)         num_channels = self.hidden_dim         height, width = self.ba...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ...n q_embed.type_as(q), k_excluded      batch_size, num_heads, k_seq_len, channels_per_head = k_for_rope.shape ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_k_exclude_rope`

Occurrences: 11

Context: ...cos_k: torch.Tensor,     sin_k: torch.Tensor,     num_k_exclude_rope: int = 0,     repeat_freqs_k: int = 1, ) -> tuple...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...g.perceiver_resampler_num_latents_2d         self.num_layers = config.perceiver_resampler_num_layers          ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_maskmem`

Occurrences: 5

Context: ...d deviation for parameter initialization.         num_maskmem (`int`, *optional*, defaults to 7):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_object_pointer_tokens`

Occurrences: 7

Context: ...sion_embeddings: Optional[Tensor] = None,         num_object_pointer_tokens: int = 0,         num_spatial_memory_tokens: int ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_pos_feats`

Occurrences: 1

Context: ... = EdgeTamVideoPositionEmbeddingSine(             num_pos_feats=self.hidden_size // 2, normalize=True         )  ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_spatial_memory_tokens`

Occurrences: 5

Context: ...      num_object_pointer_tokens: int = 0,         num_spatial_memory_tokens: int = -1,     ):         """         Args:      ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_total_frames`

Occurrences: 3

Context: ...ositional_embeddings: list[torch.Tensor],         num_total_frames: int,         track_in_reverse_time: bool = False...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_total_k_tokens`

Occurrences: 3

Context: ...s and excluded tokens (e.g., object pointers)     num_total_k_tokens = k.shape[-2]     k_for_rope = k[..., : num_total...

[View in documentation](modular_edgetam_video.py_docs.md)

### `num_windows_per_dim`

Occurrences: 4

Context: ...atch_size, -1, -1).view(-1, 1, channels)          num_windows_per_dim = int(math.sqrt(self.num_latents_2d))         win...

[View in documentation](modular_edgetam_video.py_docs.md)

### `o_proj`

Occurrences: 6

Context: ...self.hidden_size, self.internal_dim)         self.o_proj = nn.Linear(self.internal_dim, self.hidden_size) ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `obj_idx`

Occurrences: 4

Context: ...InferenceSession,         frame_idx: int,         obj_idx: int,         is_initial_conditioning_frame: bool...

[View in documentation](modular_edgetam_video.py_docs.md)

### `object_pointers`

Occurrences: 4

Context: ...tokens = 0         if pointer_tokens:             object_pointers, object_pointers_pos_embed = self._process_object...

[View in documentation](modular_edgetam_video.py_docs.md)

### `object_pointers_pos_embed`

Occurrences: 2

Context: ...  if pointer_tokens:             object_pointers, object_pointers_pos_embed = self._process_object_pointers(                 ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `object_score_logits`

Occurrences: 2

Context: ...       pred_masks_high_res: torch.Tensor,         object_score_logits: torch.Tensor,         is_mask_from_pts: bool,   ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `occlusion_spatial_embedding_parameter`

Occurrences: 2

Context: ...object is appearing in the frame)         if self.occlusion_spatial_embedding_parameter is not None:             is_obj_appearing = (obje...

[View in documentation](modular_edgetam_video.py_docs.md)

### `output_latents`

Occurrences: 4

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         output_latents = []         output_positional_encodings = []    ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `output_positional_encoding`

Occurrences: 3

Context: ...      latents = self.layer_norm(latents)          output_positional_encoding = None         if positional_encoding is not None...

[View in documentation](modular_edgetam_video.py_docs.md)

### `output_positional_encodings`

Occurrences: 5

Context: ...rch.Tensor]]:         output_latents = []         output_positional_encodings = []          if self.num_latents_1d > 0:        ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `perceiver_resampler_attention_dropout`

Occurrences: 5

Context: ...hidden layers in the perceiver resampler.         perceiver_resampler_attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `perceiver_resampler_attention_head_dim`

Occurrences: 5

Context: ...tention heads in the perceiver resampler.         perceiver_resampler_attention_head_dim (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `perceiver_resampler_hidden_dropout`

Occurrences: 5

Context: ...ber of layers in the perceiver resampler.         perceiver_resampler_hidden_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `perceiver_resampler_hidden_size`

Occurrences: 10

Context: ...latent tokens in the perceiver resampler.         perceiver_resampler_hidden_size (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `perceiver_resampler_mlp_intermediate_size`

Occurrences: 5

Context: ...e hidden size of the perceiver resampler.         perceiver_resampler_mlp_intermediate_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `perceiver_resampler_num_attention_heads`

Occurrences: 5

Context: ...rward network in the perceiver resampler.         perceiver_resampler_num_attention_heads (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `perceiver_resampler_num_latents`

Occurrences: 5

Context: ...ut rate for the Rope positional encoding.         perceiver_resampler_num_latents (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `perceiver_resampler_num_layers`

Occurrences: 5

Context: ...ttention head in the perceiver resampler.         perceiver_resampler_num_layers (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_edgetam_video.py_docs.md)

### `pix_feat`

Occurrences: 2

Context: ...      # top-level feature, (HW)BC => BCHW         pix_feat = current_vision_feats.permute(1, 2, 0).view(batc...

[View in documentation](modular_edgetam_video.py_docs.md)

### `point_batch_size`

Occurrences: 6

Context: ...:         # Input projections         batch_size, point_batch_size = query.shape[:2]         new_shape = (batch_size...

[View in documentation](modular_edgetam_video.py_docs.md)

### `pointer_tokens`

Occurrences: 3

Context: ...process object pointers         temporal_offsets, pointer_tokens, max_object_pointers_to_use = self._get_object_po...

[View in documentation](modular_edgetam_video.py_docs.md)

### `pos_encoding`

Occurrences: 3

Context: ...  if positional_encoding is not None:             pos_encoding = positional_encoding.view(                 batch...

[View in documentation](modular_edgetam_video.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...orch.Tensor,         value: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         **kwa...

[View in documentation](modular_edgetam_video.py_docs.md)

### `position_embeddings_k`

Occurrences: 3

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         position_embeddings_k: tuple[torch.Tensor, torch.Tensor],         num_k...

[View in documentation](modular_edgetam_video.py_docs.md)

### `positional_embedding`

Occurrences: 3

Context: ...keys = {         "prompt_encoder.shared_embedding.positional_embedding": "shared_image_embedding.positional_embedding"  ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `positional_encoding`

Occurrences: 16

Context: ...orch.Tensor,         value: torch.Tensor,         positional_encoding: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modular_edgetam_video.py_docs.md)

### `positional_features`

Occurrences: 3

Context: ...states.permute(0, 2, 3, 1).flatten(1, 2)          positional_features = None         if positional_encoding is not None...

[View in documentation](modular_edgetam_video.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...eTamVideoPerceiverResampler(config)          self.post_init()      def _build_memory_attention_inputs(       ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `pred_masks_high_res`

Occurrences: 7

Context: ...      current_vision_feats: torch.Tensor,         pred_masks_high_res: torch.Tensor,         object_score_logits: torch...

[View in documentation](modular_edgetam_video.py_docs.md)

### `prev_output_data`

Occurrences: 4

Context: ...enate = []          for relative_temporal_offset, prev_output_data in temporal_positions_and_previous_outputs:      ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `previous`

Occurrences: 4

Context: ...askmem = num_maskmem  # default 1 input frame + 6 previous frames         self.image_size = image_size      ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import Unpack from ...pytorch_utils import compil...

[View in documentation](modular_edgetam_video.py_docs.md)

### `prompt_encoder`

Occurrences: 2

Context: ...2VideoModel):     _tied_weights_keys = {         "prompt_encoder.shared_embedding.positional_embedding": "shared_i...

[View in documentation](modular_edgetam_video.py_docs.md)

### `prompt_encoder_config`

Occurrences: 13

Context: ... initialize [`EdgeTamVideoVisionConfig`].         prompt_encoder_config (Union[`dict`, `EdgeTamVideoPromptEncoderConfig`]...

[View in documentation](modular_edgetam_video.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...NS from ...processing_utils import Unpack from ...pytorch_utils import compile_compatible_method_lru_cache from ....

[View in documentation](modular_edgetam_video.py_docs.md)

### `q_embed`

Occurrences: 11

Context: ...) tensors     """     # Apply RoPE to queries     q_embed = q.float()  # force upscale to float32 as in the...

[View in documentation](modular_edgetam_video.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...-0.5         self.is_causal = False          self.q_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...ngs as we have a fixed feature shape         self.register_buffer("rope_embeddings_cos", inv_freq.cos(), persistent...

[View in documentation](modular_edgetam_video.py_docs.md)

### `relative_temporal_offset`

Occurrences: 2

Context: ...ional_embeddings_to_concatenate = []          for relative_temporal_offset, prev_output_data in temporal_positions_and_previ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `repeat_freqs_k`

Occurrences: 10

Context: ...orch.Tensor,     num_k_exclude_rope: int = 0,     repeat_freqs_k: int = 1, ) -> tuple[torch.Tensor, torch.Tensor]:...

[View in documentation](modular_edgetam_video.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ..._x, freqs_y], dim=-1)         inv_freq = inv_freq.repeat_interleave(2, dim=-1)         # directly register the cos an...

[View in documentation](modular_edgetam_video.py_docs.md)

### `rope_embeddings_cos`

Occurrences: 1

Context: ...fixed feature shape         self.register_buffer("rope_embeddings_cos", inv_freq.cos(), persistent=False)         self....

[View in documentation](modular_edgetam_video.py_docs.md)

### `rope_embeddings_sin`

Occurrences: 1

Context: ..., persistent=False)         self.register_buffer("rope_embeddings_sin", inv_freq.sin(), persistent=False)   class EdgeT...

[View in documentation](modular_edgetam_video.py_docs.md)

### `rope_k_repeat`

Occurrences: 6

Context: ...or],         num_k_exclude_rope: int = 0,         rope_k_repeat: int = 0,         **kwargs: Unpack[FlashAttention...

[View in documentation](modular_edgetam_video.py_docs.md)

### `rope_position_embeddings`

Occurrences: 6

Context: ...sor,         key_point_embedding: Tensor,         rope_position_embeddings: tuple[Tensor, Tensor],         rope_position_emb...

[View in documentation](modular_edgetam_video.py_docs.md)

### `rope_position_embeddings_k`

Occurrences: 5

Context: ...sition_embeddings: tuple[Tensor, Tensor],         rope_position_embeddings_k: Optional[tuple[Tensor, Tensor]] = None,         ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...queeze(1)         rope_position_embeddings = self.rotary_emb()         rope_position_embeddings_k = self.rotar...

[View in documentation](modular_edgetam_video.py_docs.md)

### `rotary_emb_k`

Occurrences: 2

Context: ...oConfig):         super().__init__()         self.rotary_emb_k = EdgeTamVideoVisionRotaryEmbedding(             ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `rotate_pairwise`

Occurrences: 5

Context: ...erOutput,     Sam2VideoVisionRotaryEmbedding,     rotate_pairwise, )   class EdgeTamVideoPromptEncoderConfig(Sam2Vi...

[View in documentation](modular_edgetam_video.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...y_positions = torch.div(flattened_indices, end_x, rounding_mode="floor")         freqs_x = torch.outer(x_position...

[View in documentation](modular_edgetam_video.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ...perceiver_resampler_hidden_dropout)          self.self_attention = EdgeTamVideoPerceiverAttention(config)         ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `self_attention_output`

Occurrences: 2

Context: ...ents_self = self.layer_norm_self(latents)         self_attention_output = self.self_attention(             query=normaliz...

[View in documentation](modular_edgetam_video.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... config.memory_attention_hidden_size         self.self_attn = EdgeTamVideoRoPESelfAttention(config)         s...

[View in documentation](modular_edgetam_video.py_docs.md)

### `self_mlp`

Occurrences: 2

Context: ...geTamVideoPerceiverAttention(config)         self.self_mlp = EdgeTamVideoPerceiverMLP(config)          # Lay...

[View in documentation](modular_edgetam_video.py_docs.md)

### `self_mlp_output`

Occurrences: 2

Context: ...atents = latents + self_attention_output          self_mlp_output = self.self_mlp(latents)         latents = latent...

[View in documentation](modular_edgetam_video.py_docs.md)

### `seq_len`

Occurrences: 11

Context: ...     Args:         q: Query tensor of shape (..., seq_len, head_dim)         k: Key tensor of shape (..., s...

[View in documentation](modular_edgetam_video.py_docs.md)

### `seq_len_kv`

Occurrences: 4

Context: ...ion_heads, self.head_dim).transpose(1, 2)         seq_len_kv = key.shape[1]         key = key.view(batch_size,...

[View in documentation](modular_edgetam_video.py_docs.md)

### `seq_len_q`

Occurrences: 3

Context: ...hape for multi-head attention         batch_size, seq_len_q = query.shape[:2]         query = query.view(batc...

[View in documentation](modular_edgetam_video.py_docs.md)

### `shared_embedding`

Occurrences: 2

Context: ...   _tied_weights_keys = {         "prompt_encoder.shared_embedding.positional_embedding": "shared_image_embedding.po...

[View in documentation](modular_edgetam_video.py_docs.md)

### `shared_image_embedding`

Occurrences: 1

Context: ..._encoder.shared_embedding.positional_embedding": "shared_image_embedding.positional_embedding"     }     # need to be igno...

[View in documentation](modular_edgetam_video.py_docs.md)

### `sigmoid_bias_for_mem_enc`

Occurrences: 5

Context: ...e sigmoid function in the memory encoder.         sigmoid_bias_for_mem_enc (`float`, *optional*, defaults to -10.0):        ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `sigmoid_scale_for_mem_enc`

Occurrences: 5

Context: ...            The size of the input images.         sigmoid_scale_for_mem_enc (`float`, *optional*, defaults to 20.0):         ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `sin_k`

Occurrences: 8

Context: ...  sin: torch.Tensor,     cos_k: torch.Tensor,     sin_k: torch.Tensor,     num_k_exclude_rope: int = 0,  ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `spatial_memory_pos_embed`

Occurrences: 4

Context: ...ncoding (potentially from CPU to GPU)             spatial_memory_pos_embed = prev_output_data["maskmem_pos_enc"].to(device, ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `spatial_perceiver`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.spatial_perceiver = EdgeTamVideoPerceiverResampler(config)         ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `spatial_tokens`

Occurrences: 2

Context: ...okens_per_group = k_seq_len // repeat_freqs_k     spatial_tokens = cos_k.shape[-2]     temporal_tokens = tokens_pe...

[View in documentation](modular_edgetam_video.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...     ```"""      model_type = "edgetam_video"     sub_configs = {         "vision_config": AutoConfig,         ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `super_kwargs`

Occurrences: 2

Context: ...thod_lru_cache(maxsize=2)     def forward(self, **super_kwargs):         return super().forward(**super_kwargs) ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `temporal_offsets`

Occurrences: 2

Context: ...# Step 3: Get and process object pointers         temporal_offsets, pointer_tokens, max_object_pointers_to_use = sel...

[View in documentation](modular_edgetam_video.py_docs.md)

### `temporal_positions_and_previous_outputs`

Occurrences: 4

Context: ...ld_memory_attention_inputs(         self,         temporal_positions_and_previous_outputs: list[tuple[int, dict]],         device: torch.de...

[View in documentation](modular_edgetam_video.py_docs.md)

### `temporal_tokens`

Occurrences: 3

Context: ..._freqs_k     spatial_tokens = cos_k.shape[-2]     temporal_tokens = tokens_per_group - spatial_tokens      # Reshap...

[View in documentation](modular_edgetam_video.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...    prompt_encoder_config = prompt_encoder_config.to_dict()         if isinstance(mask_decoder_config, Edge...

[View in documentation](modular_edgetam_video.py_docs.md)

### `tokens_per_group`

Occurrences: 3

Context: ...atial structure, only spatial tokens get RoPE     tokens_per_group = k_seq_len // repeat_freqs_k     spatial_tokens ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `torch`

Occurrences: 90

Context: ...port Callable from typing import Optional  import torch import torch.nn as nn import torch.utils.checkpoi...

[View in documentation](modular_edgetam_video.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.nn as nn import torch.utils.checkpoint from torch im...

[View in documentation](modular_edgetam_video.py_docs.md)

### `torch.utils.checkpoint`

Occurrences: 1

Context: ...tional  import torch import torch.nn as nn import torch.utils.checkpoint from torch import Tensor  from transformers.model...

[View in documentation](modular_edgetam_video.py_docs.md)

### `track_in_reverse_time`

Occurrences: 4

Context: ...h.Tensor],         num_total_frames: int,         track_in_reverse_time: bool = False,         streaming: bool = False,  ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...h.utils.checkpoint from torch import Tensor  from transformers.models.sam2.modeling_sam2 import (     eager_atte...

[View in documentation](modular_edgetam_video.py_docs.md)

### `transformers.models.sam2.modeling_sam2`

Occurrences: 1

Context: ...h.utils.checkpoint from torch import Tensor  from transformers.models.sam2.modeling_sam2 import (     eager_attention_forward,     window_...

[View in documentation](modular_edgetam_video.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...r_attention_forward,     window_partition, ) from transformers.utils.generic import OutputRecorder  from ...activations import...

[View in documentation](modular_edgetam_video.py_docs.md)

### `type_as`

Occurrences: 5

Context: ...tate_pairwise(k_embed) * sin)      return q_embed.type_as(q), k_embed.type_as(k)   def apply_rotary_pos_emb...

[View in documentation](modular_edgetam_video.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional  import torch import torch.nn as ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `up_proj`

Occurrences: 4

Context: ...fig.memory_attention_mlp_hidden_size         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_edgetam_video.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...self.hidden_size, self.internal_dim)         self.v_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modular_edgetam_video.py_docs.md)

### `vision_config`

Occurrences: 16

Context: ...Config`] for more information.      Args:         vision_config (Union[`dict`, `EdgeTamVideoVisionConfig`], *opti...

[View in documentation](modular_edgetam_video.py_docs.md)

### `window_partition`

Occurrences: 2

Context: ...ng_sam2 import (     eager_attention_forward,     window_partition, ) from transformers.utils.generic import OutputR...

[View in documentation](modular_edgetam_video.py_docs.md)

### `window_size`

Occurrences: 2

Context: ...dim = int(math.sqrt(self.num_latents_2d))         window_size = height // num_windows_per_dim          windowed...

[View in documentation](modular_edgetam_video.py_docs.md)

### `windowed_features`

Occurrences: 4

Context: ...input = hidden_states.permute(0, 2, 3, 1)         windowed_features, _ = window_partition(windowed_input, window_size...

[View in documentation](modular_edgetam_video.py_docs.md)

### `windowed_input`

Occurrences: 2

Context: ...dow_size = height // num_windows_per_dim          windowed_input = hidden_states.permute(0, 2, 3, 1)         windo...

[View in documentation](modular_edgetam_video.py_docs.md)

### `x_positions`

Occurrences: 2

Context: ...h.arange(end_x * end_y, dtype=torch.long)         x_positions = flattened_indices % end_x         y_positions =...

[View in documentation](modular_edgetam_video.py_docs.md)

### `y_positions`

Occurrences: 2

Context: ...  x_positions = flattened_indices % end_x         y_positions = torch.div(flattened_indices, end_x, rounding_mo...

[View in documentation](modular_edgetam_video.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...e:             output_positional_encoding = torch.zeros_like(latents)          return latents, output_position...

[View in documentation](modular_edgetam_video.py_docs.md)

