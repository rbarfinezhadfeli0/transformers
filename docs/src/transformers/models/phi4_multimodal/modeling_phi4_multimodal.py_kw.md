# Keywords: modeling_phi4_multimodal.py

**File**: `src/transformers/models/phi4_multimodal/modeling_phi4_multimodal.py`
**Keywords extracted**: 437

---

## Keyword Index

### `ACT2FN`

Occurrences: 7

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 4

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Phi4MultimodalForCausalLM         >>> model = Ph...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutput...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPooling,     CausalLMOutp...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPooling,     CausalLMOutputWithPast, ) from ...modeling_r...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...s: torch.FloatTensor, patch_attention_mask: torch.BoolTensor) -> torch.Tensor:         batch_size = pixel_valu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Callable`

Occurrences: 5

Context: ...License.  import math from collections.abc import Callable from typing import Optional, Union  import numpy ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `FloatTensor`

Occurrences: 26

Context: ...wargs: Unpack[TransformersKwargs],     ) -> torch.FloatTensor:         residual = hidden_states          hidden...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `LayerNorm`

Occurrences: 9

Context: ... config.hidden_size         self.layer_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `LongTensor`

Occurrences: 20

Context: ...f forward(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.Tensor,         ima...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...    self.config = config         self.layers = nn.ModuleList(             [Phi4MultimodalVisionEncoderLayer(co...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...g.hidden_size))         self.attention = torch.nn.MultiheadAttention(config.hidden_size, config.num_attention_heads, b...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Optional`

Occurrences: 54

Context: ...ollections.abc import Callable from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAttention`

Occurrences: 3

Context: ...ass], dim=-1)     return q_embed, k_embed   class Phi4MultimodalAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioAttention`

Occurrences: 2

Context: ...ropout(hidden_states)          return out   class Phi4MultimodalAudioAttention(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioConfig`

Occurrences: 12

Context: ...inputs from .configuration_phi4_multimodal import Phi4MultimodalAudioConfig, Phi4MultimodalConfig, Phi4MultimodalVisionConfig...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioConformerEncoderLayer`

Occurrences: 3

Context: ...es.permute([0, 2, 1]))         return out   class Phi4MultimodalAudioConformerEncoderLayer(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioConvModule`

Occurrences: 2

Context: ...b2)         return out.permute([0, 2, 1])   class Phi4MultimodalAudioConvModule(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioDepthWiseSeparableConv1d`

Occurrences: 2

Context: ...j(attn_output)         return attn_output   class Phi4MultimodalAudioDepthWiseSeparableConv1d(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioEmbedding`

Occurrences: 2

Context: ...ad_size, :]          return hidden_states   class Phi4MultimodalAudioEmbedding(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioGluPointWiseConv`

Occurrences: 3

Context: ...self.pw_conv(self.dw_conv(hidden_states))   class Phi4MultimodalAudioGluPointWiseConv(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioMLP`

Occurrences: 3

Context: ...#########################################   class Phi4MultimodalAudioMLP(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioMeanVarianceNormLayer`

Occurrences: 2

Context: ... 1).unsqueeze(0)          return att_bias   class Phi4MultimodalAudioMeanVarianceNormLayer(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioModel`

Occurrences: 3

Context: ...eze(-1)     return mask_left & mask_right   class Phi4MultimodalAudioModel(Phi4MultimodalAudioPreTrainedModel):     def __in...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioNemoConvSubsampling`

Occurrences: 2

Context: ...r_norm(hidden_states)          return out   class Phi4MultimodalAudioNemoConvSubsampling(torch.nn.Module):     def __init__(self, config: ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioPreTrainedModel`

Occurrences: 3

Context: ...ean) * self.global_invstd   @auto_docstring class Phi4MultimodalAudioPreTrainedModel(PreTrainedModel):     config: Phi4MultimodalAudio...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioRelativeAttentionBias`

Occurrences: 2

Context: ...turn hidden_states, pad_mask.unsqueeze(1)   class Phi4MultimodalAudioRelativeAttentionBias(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalDecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class Phi4MultimodalDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalFeatureEmbedding`

Occurrences: 2

Context: ...f with Llama         return hidden_states   class Phi4MultimodalFeatureEmbedding(nn.Module):     """Image-audio embedding."""     ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalForCausalLM`

Occurrences: 4

Context: ...ache else None,         )   @auto_docstring class Phi4MultimodalForCausalLM(Phi4MultimodalPreTrainedModel, GenerationMixin): ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalImageEmbedding`

Occurrences: 3

Context: ...   pooler_output=pooled_output,         )   class Phi4MultimodalImageEmbedding(nn.Module):     """Image embedding."""      def _...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalMLP`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Phi4MultimodalMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalModel`

Occurrences: 3

Context: ...e), sin.to(dtype=x.dtype)   @auto_docstring class Phi4MultimodalModel(Phi4MultimodalPreTrainedModel):     def __init__(...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalPreTrainedModel`

Occurrences: 4

Context: ...     return inputs_embeds   @auto_docstring class Phi4MultimodalPreTrainedModel(PreTrainedModel):     config: Phi4MultimodalConfi...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalRMSNorm`

Occurrences: 5

Context: ...s   @use_kernel_forward_from_hub("RMSNorm") class Phi4MultimodalRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalRotaryEmbedding`

Occurrences: 2

Context: ...t.zeros_(module.sub_img_feature_extensor)   class Phi4MultimodalRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class Phi4MultimodalVisionAttention(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionEmbeddings`

Occurrences: 3

Context: ...lize the weights"""         if isinstance(module, Phi4MultimodalVisionEmbeddings):             width = (                 self.conf...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionEncoder`

Occurrences: 2

Context: ...dden_states          return hidden_states   class Phi4MultimodalVisionEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionEncoderLayer`

Occurrences: 5

Context: ...         return attn_output, attn_weights   class Phi4MultimodalVisionEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionMLP`

Occurrences: 4

Context: ...timodalConfig, Phi4MultimodalVisionConfig   class Phi4MultimodalVisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionModel`

Occurrences: 3

Context: ...state)          return hidden_state[:, 0]   class Phi4MultimodalVisionModel(Phi4MultimodalVisionPreTrainedModel):     config:...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionMultiheadAttentionPoolingHead`

Occurrences: 3

Context: ...2.bias, std=1e-6)         elif isinstance(module, Phi4MultimodalVisionMultiheadAttentionPoolingHead):             init.normal_(module.probe)         ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionPreTrainedModel`

Occurrences: 3

Context: ...", distribution="normal")   @auto_docstring class Phi4MultimodalVisionPreTrainedModel(PreTrainedModel):     config: Phi4MultimodalVisio...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...putWithPast, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...urn_tuple, torch_int from ...utils.generic import TransformersKwargs, check_model_inputs from .configuration_phi4_mult...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, can_return_t...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...m_(tensor, -bound, bound)     else:         raise ValueError(f"invalid distribution {distribution}")   def lec...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `__init__`

Occurrences: 54

Context: ...class Phi4MultimodalVisionMLP(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `_calculate_fan_in_and_fan_out`

Occurrences: 2

Context: ... F from torch import nn from torch.nn.init import _calculate_fan_in_and_fan_out  from ... import initialization as init from ...a...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `_init_weights`

Occurrences: 5

Context: ...ionAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...usal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `_streaming_mask`

Occurrences: 3

Context: ...inal processing         self.post_init()      def _streaming_mask(self, seq_len, batch_size, chunk_size, left_chunk...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `act_fn`

Occurrences: 5

Context: ...m = nn.LayerNorm(config.hidden_size)         self.act_fn = ACT2FN[config.activation]         self.gate_up_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...nit__()         self.config = config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `adaptive_enc_mask`

Occurrences: 2

Context: ..._seq_len, D).contiguous()     return tensor   def adaptive_enc_mask(x_len, chunk_start_idx, left_window=0, right_wind...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...w_width),             mode="bicubic",             align_corners=False,         )          patch_pos_embed = patch...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...ous()      return attn_output, attn_weights   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `area_ratio`

Occurrences: 3

Context: ...width_ratio = width // self.crop_size             area_ratio = height_ratio * width_ratio              global_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `as_tuple`

Occurrences: 2

Context: ..._ids == self.config.vision_config.image_token_id, as_tuple=True)          # Temporarily disable autocast to ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `att_bias`

Occurrences: 4

Context: ...ic else bias_idx + self.num_buckets // 2          att_bias = self.bias_values(bias_idx)         att_bias = a...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...**-0.5         self.is_causal = True         self.attention_dropout = config.attention_dropout          self.k_proj =...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `attention_interface`

Occurrences: 9

Context: ...ates).view(hidden_shape).transpose(1, 2)          attention_interface: Callable = simple_eager_attention_forward       ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `attention_mask`

Occurrences: 45

Context: ...torch.Tensor,     value_states: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `attn_output`

Occurrences: 26

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `attn_weights`

Occurrences: 22

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     attn_weights = torch.matmul(query_states, key_states.transpose...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `audio_attention_mask`

Occurrences: 16

Context: ...atTensor,         audio_embed_sizes=None,         audio_attention_mask=None,         audio_projection_mode="speech",    ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `audio_config`

Occurrences: 8

Context: ...f.config = config         self.layer_idx = config.audio_config.feature_layer          self.drop = nn.Dropout(con...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `audio_embed`

Occurrences: 2

Context: ...Phi4MultimodalImageEmbedding(config)         self.audio_embed = Phi4MultimodalAudioEmbedding(config)      def f...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `audio_embed_sizes`

Occurrences: 17

Context: ... audio_input_features: torch.FloatTensor,         audio_embed_sizes=None,         audio_attention_mask=None,         ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `audio_embeds`

Occurrences: 12

Context: ...ctional.gelu(audio_encoder_hidden_states)         audio_embeds = down_proj(audio_encoder_hidden_states)         ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `audio_encoder_hidden_states`

Occurrences: 6

Context: ...evice=target_device, dtype=target_dtype)          audio_encoder_hidden_states = self.encoder(audio_input_features, audio_attent...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `audio_input_features`

Occurrences: 19

Context: ...sor,         inputs_embeds: torch.Tensor,         audio_input_features: torch.FloatTensor,         audio_embed_sizes=Non...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `audio_projection_mode`

Occurrences: 6

Context: ...=None,         audio_attention_mask=None,         audio_projection_mode="speech",     ) -> torch.FloatTensor:         wit...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `audio_token_id`

Occurrences: 4

Context: ...rch.nonzero(input_ids == self.config.audio_config.audio_token_id, as_tuple=True)          up_proj = self.up_proj_f...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, can_return_tuple, torch_int from ...utils.generi...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `base_feat_size`

Occurrences: 14

Context: ...pe=bool, device=target_device),         )         base_feat_size = int(np.sqrt(img_features.shape[1]))         img...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...odel):     config: Phi4MultimodalVisionConfig     base_model_prefix = "phi4_vision"     input_modalities = "image"   ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...n(config.hidden_size, config.num_attention_heads, batch_first=True)         self.layernorm = nn.LayerNorm(confi...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `batch_idx`

Occurrences: 2

Context: ...h * max_nb_patches_w), fill_value=0)          for batch_idx, p_attn_mask in enumerate(patch_attention_mask): ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ..._mask: torch.BoolTensor) -> torch.Tensor:         batch_size = pixel_values.size(0)          patch_embeds = se...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `bias_idx`

Occurrences: 5

Context: ...e position to index in the bias parameter         bias_idx = relative_position         bias_idx = bias_idx.a...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `bias_max_distance`

Occurrences: 1

Context: ...().__init__()          self.max_distance = config.bias_max_distance         self.symmetric = config.bias_symmetric   ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `bias_symmetric`

Occurrences: 2

Context: ...bias_max_distance         self.symmetric = config.bias_symmetric         self.num_buckets = self.max_distance     ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `bias_values`

Occurrences: 2

Context: ...c:             self.num_buckets *= 2         self.bias_values = nn.Embedding(self.num_buckets, config.num_atten...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `boundary_left`

Occurrences: 2

Context: ... - left_window     idx_left[idx_left < 0] = 0     boundary_left = start_pad[idx_left]     mask_left = seq_range_e...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `boundary_right`

Occurrences: 2

Context: ... len(chunk_start_idx)] = len(chunk_start_idx)     boundary_right = end_pad[idx_right]     mask_right = seq_range_e...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `bucket_coords_h`

Occurrences: 2

Context: ...range(0, 1 - 1e-6, 1 / nb_patches_w)              bucket_coords_h = torch.bucketize(fractional_coords_h, boundaries...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `bucket_coords_w`

Occurrences: 2

Context: ...nal_coords_h, boundaries, right=True)             bucket_coords_w = torch.bucketize(fractional_coords_w, boundaries...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `cache_position`

Occurrences: 22

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `calculate_hs_mask`

Occurrences: 2

Context: ...    return hidden_states, hs_mask, masks      def calculate_hs_mask(self, hidden_states, device, mask):         max_a...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...mport Unpack from ...utils import auto_docstring, can_return_tuple, torch_int from ...utils.generic import Transform...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `causal_mask`

Occurrences: 6

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ... from ...utils.generic import TransformersKwargs, check_model_inputs from .configuration_phi4_multimodal import Phi4Mu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `chunk_pad_size`

Occurrences: 7

Context: ...    if seq_len % max_seq_len > 0:                 chunk_pad_size = max_seq_len - (seq_len % max_seq_len)          ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `chunk_size`

Occurrences: 4

Context: ...   def _streaming_mask(self, seq_len, batch_size, chunk_size, left_chunk):         # Create mask matrix for st...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `chunk_start_idx`

Occurrences: 18

Context: ...     return tensor   def adaptive_enc_mask(x_len, chunk_start_idx, left_window=0, right_window=0):     """     The ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         'This is an example script .\n ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `context_position`

Occurrences: 2

Context: ...th shape of x         max_pos = x.size(1)         context_position = torch.arange(max_pos, device=x.device, dtype=to...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `conv_activation`

Occurrences: 1

Context: ...kernel_size - 1)         self.act = ACT2FN[config.conv_activation]         self.ext_pw_conv_1d = nn.Conv1d(config.h...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `conv_channels`

Occurrences: 8

Context: ...f.act_fn = ACT2FN[config.nemo_activation]         conv_channels = config.nemo_conv_channels          layers = [  ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `conv_glu_type`

Occurrences: 1

Context: ...1, stride=1)         self.glu_act = ACT2FN[config.conv_glu_type]         self.b1 = nn.Parameter(torch.zeros(1, co...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `crop_size`

Occurrences: 4

Context: ...= config.vision_config.feature_layer         self.crop_size = config.vision_config.crop_size         self.ima...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers:             hidden_states = decod...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `default_flax_embed_init`

Occurrences: 2

Context: ...="fan_in", distribution="truncated_normal")   def default_flax_embed_init(tensor):     variance_scaling_(tensor, mode="fan_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `depthwise_multiplier`

Occurrences: 2

Context: ...den_size,             config.hidden_size * config.depthwise_multiplier,             config.kernel_size,             1,  ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `depthwise_separable_out_channel`

Occurrences: 1

Context: ...hidden_size * config.depthwise_multiplier, config.depthwise_separable_out_channel, 1, 1, 0         )      def forward(self, hidden_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `device_type`

Occurrences: 5

Context: ...pytorch/issues/132715         with torch.autocast(device_type=inputs_embeds.device.type, enabled=False):       ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `down_proj`

Occurrences: 6

Context: ..._size, config.intermediate_size * 2)         self.down_proj = nn.Linear(config.intermediate_size, config.hidd...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `down_proj_for_speech`

Occurrences: 2

Context: ...e_rate, config.hidden_size         )         self.down_proj_for_speech = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `down_proj_for_vision_speech`

Occurrences: 2

Context: ...e_rate, config.hidden_size         )         self.down_proj_for_vision_speech = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `downsample_rate`

Occurrences: 2

Context: ...ig.audio_config.hidden_size * config.audio_config.downsample_rate, config.hidden_size         )         self.down_p...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `dropout_rate`

Occurrences: 3

Context: ...en_size)         self.dropout = nn.Dropout(config.dropout_rate)      def forward(self, hidden_states):         h...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `dw_conv`

Occurrences: 2

Context: ...int = 0):         super().__init__()         self.dw_conv = nn.Conv1d(             config.hidden_size,     ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `embd_pdrop`

Occurrences: 3

Context: ...// 2) ** 2          self.drop = nn.Dropout(config.embd_pdrop)         self.img_processor = Phi4MultimodalVisio...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `embed_dim`

Occurrences: 7

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `embed_dropout`

Occurrences: 1

Context: ... self.gradient_checkpointing = False         self.embed_dropout = nn.Dropout(config.embd_pdrop)          self.emb...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `embed_tokens_extend`

Occurrences: 2

Context: ...out = nn.Dropout(config.embd_pdrop)          self.embed_tokens_extend = Phi4MultimodalFeatureEmbedding(config)         ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `embeddings`

Occurrences: 13

Context: ...den_size)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, width: int) -> torch....

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `enc_streaming_mask`

Occurrences: 11

Context: ...t_idx = np.insert(chunk_start_idx, 0, 0)          enc_streaming_mask = (             adaptive_enc_mask(seq_len, chunk_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `encoder_embedding`

Occurrences: 2

Context: ...onfig)         self.config = config          self.encoder_embedding = Phi4MultimodalAudioMeanVarianceNormLayer(config...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ... else patch_attention_mask             )          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `end_pad`

Occurrences: 3

Context: ...e beginning, so it becomes [0, 0, 18, 36, 48]     end_pad = torch.nn.functional.pad(         chunk_start_id...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `ext_pw_out_channel`

Occurrences: 5

Context: ....config = config         self.output_dim = config.ext_pw_out_channel          self.ext_pw_conv_1d = nn.Conv1d(config.h...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `extra_padded_subsamlped_pad_mask`

Occurrences: 4

Context: ...# [bz, subsampled_unmask_seq_len]                 extra_padded_subsamlped_pad_mask = F.pad(                     subsampled_pad_mask,...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `fan_avg`

Occurrences: 1

Context: ...n_out":         denom = fan_out     elif mode == "fan_avg":         denom = (fan_in + fan_out) / 2      var...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `fan_in`

Occurrences: 7

Context: ...den_states)   def variance_scaling_(tensor, mode="fan_in", distribution="normal"):     fan_in, fan_out = _...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `fan_out`

Occurrences: 4

Context: ...ode="fan_in", distribution="normal"):     fan_in, fan_out = _calculate_fan_in_and_fan_out(tensor)     if mo...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `feature_layer`

Occurrences: 2

Context: ...fig         self.layer_idx = config.vision_config.feature_layer         self.crop_size = config.vision_config.cro...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `feature_lens`

Occurrences: 4

Context: ...max_audio_length = hidden_states.shape[1]         feature_lens = mask.sum(1)         padding_length = torch.ceil...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `feed_forward_in`

Occurrences: 2

Context: ...Config):         super().__init__()          self.feed_forward_in = Phi4MultimodalAudioMLP(config)         self.sel...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `feed_forward_out`

Occurrences: 2

Context: ...hi4MultimodalAudioConvModule(config)         self.feed_forward_out = Phi4MultimodalAudioMLP(config)         self.lay...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...batch_size, max_nb_patches_h * max_nb_patches_w), fill_value=0)          for batch_idx, p_attn_mask in enumera...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `forward`

Occurrences: 27

Context: ...g.intermediate_size, config.hidden_size)      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `forward_embeddings`

Occurrences: 2

Context: ...     )         return enc_streaming_mask      def forward_embeddings(self, hidden_states, masks):         """Forwardin...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `fractional_coords_h`

Occurrences: 2

Context: ... nb_patches_w = p_attn_mask[0].sum()              fractional_coords_h = torch.arange(0, 1 - 1e-6, 1 / nb_patches_h)    ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `fractional_coords_w`

Occurrences: 2

Context: ...arange(0, 1 - 1e-6, 1 / nb_patches_h)             fractional_coords_w = torch.arange(0, 1 - 1e-6, 1 / nb_patches_w)    ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...lLM         >>> model = Phi4MultimodalForCausalLM.from_pretrained("TBA")         >>> tokenizer = AutoTokenizer.from...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `gate_up_proj`

Occurrences: 4

Context: ...f.act_fn = ACT2FN[config.activation]         self.gate_up_proj = nn.Linear(config.hidden_size, config.intermedia...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ..._tensors="pt")         >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `get_img_features`

Occurrences: 2

Context: ...ch.zeros([1, 1, 1, self.image_dim_out]))      def get_img_features(self, img_embeds: torch.FloatTensor, attention_ma...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.embedding...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `global_img`

Occurrences: 6

Context: ...a_ratio = height_ratio * width_ratio              global_img = img_features[idx, :1]             global_img = ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `global_img_feature_extensor`

Occurrences: 3

Context: ...fig.hidden_size, config.hidden_size)         self.global_img_feature_extensor = nn.Parameter(torch.zeros([1, 1, self.image_dim_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `global_invstd`

Occurrences: 2

Context: ...config.input_size))         self.register_buffer("global_invstd", torch.ones(config.input_size))      def forward...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `global_mean`

Occurrences: 2

Context: ... super().__init__()         self.register_buffer("global_mean", torch.zeros(config.input_size))         self.re...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `glu_act`

Occurrences: 2

Context: ...hannel * 2, kernel_size=1, stride=1)         self.glu_act = ACT2FN[config.conv_glu_type]         self.b1 = ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...config.num_hidden_layers)]         )         self.gradient_checkpointing = False      # Ignore copy     @auto_docstring   ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `head_dim`

Occurrences: 32

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         self.s...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `height_ratio`

Occurrences: 7

Context: ...     height, width = image_sizes[idx]             height_ratio = height // self.crop_size             width_rati...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...config         self.activation_fn = ACT2FN[config.hidden_act]         self.fc1 = nn.Linear(config.hidden_size,...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `hidden_shape`

Occurrences: 12

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `hidden_size`

Occurrences: 65

Context: ...g.hidden_act]         self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn....

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `hidden_state`

Occurrences: 12

Context: ...ultimodalVisionMLP(config)      def forward(self, hidden_state, attention_mask):         batch_size = hidden_sta...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `hidden_states`

Occurrences: 177

Context: ..._size, config.hidden_size)      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `hidden_states_pad`

Occurrences: 2

Context: ...           if chunk_pad_size > 0:                 hidden_states_pad = F.pad(hidden_states, (0, 0, 0, chunk_pad_size),...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `hs_mask`

Occurrences: 10

Context: ...sk is not None and masks is not None:             hs_mask = masks & streaming_mask         elif masks is no...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `idx_left`

Occurrences: 4

Context: ...ange(0, x_len).unsqueeze(0).expand(x_len, -1)     idx_left = idx - left_window     idx_left[idx_left < 0] = ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `idx_right`

Occurrences: 4

Context: ...q_range_expand >= boundary_left.unsqueeze(-1)     idx_right = idx + right_window     idx_right[idx_right > le...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `image_attention_mask`

Occurrences: 18

Context: ...age_sizes: Optional[torch.Tensor] = None,         image_attention_mask: Optional[torch.Tensor] = None,     ) -> torch.Fl...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `image_dim_out`

Occurrences: 10

Context: ...ize = config.vision_config.crop_size         self.image_dim_out = config.vision_config.hidden_size          n_pat...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `image_embed`

Occurrences: 2

Context: ...= config.audio_config.audio_token_id         self.image_embed = Phi4MultimodalImageEmbedding(config)         se...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `image_embeds`

Occurrences: 10

Context: ...s_embeds.device.type, enabled=False):             image_embeds = inputs_embeds.index_put(                 indice...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `image_pixel_values`

Occurrences: 21

Context: ...sor,         inputs_embeds: torch.Tensor,         image_pixel_values: torch.FloatTensor,         image_sizes: Optional...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `image_position_mask`

Occurrences: 3

Context: ...Tensor:         with torch.no_grad():             image_position_mask = (input_ids == self.config.vision_config.image_t...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...h_size         self.num_patches_per_side = config.image_size // self.patch_size          self.patch_embedding ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `image_sizes`

Occurrences: 18

Context: ...   image_pixel_values: torch.FloatTensor,         image_sizes: Optional[torch.Tensor] = None,         image_att...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `image_token_compression`

Occurrences: 2

Context: ...l._from_config(config.vision_config)         self.image_token_compression = nn.AvgPool2d(kernel_size=2, stride=2)         s...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `image_token_id`

Occurrences: 5

Context: ...ch.nonzero(input_ids == self.config.vision_config.image_token_id, as_tuple=True)          # Temporarily disable au...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `img_embeds`

Occurrences: 2

Context: ....image_dim_out]))      def get_img_features(self, img_embeds: torch.FloatTensor, attention_mask=None) -> torch...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `img_feature`

Occurrences: 2

Context: ...mask, output_hidden_states=True         )         img_feature = img_processor_output.hidden_states[self.layer_i...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `img_feature_proj`

Occurrences: 6

Context: ...ce=target_device, dtype=target_dtype)             img_feature_proj = self.img_projection_up(output_img)             ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `img_features`

Occurrences: 6

Context: ...batch_size = image_pixel_values.shape[0]          img_features = self.get_img_features(             image_pixel_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `img_processor`

Occurrences: 3

Context: ...drop = nn.Dropout(config.embd_pdrop)         self.img_processor = Phi4MultimodalVisionModel._from_config(config.v...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `img_processor_output`

Occurrences: 2

Context: ...ttention_mask=None) -> torch.FloatTensor:         img_processor_output = self.img_processor(             img_embeds, pat...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `img_processor_padding`

Occurrences: 3

Context: ...e         if n_patches % 2 != 0:             self.img_processor_padding = nn.ReflectionPad2d((0, 1, 0, 1))             n_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `img_projection_down`

Occurrences: 2

Context: ...f.image_dim_out, config.hidden_size)         self.img_projection_down = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `img_projection_up`

Occurrences: 4

Context: ...n.AvgPool2d(kernel_size=2, stride=2)         self.img_projection_up = nn.Linear(self.image_dim_out, config.hidden_siz...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `img_set_tensor`

Occurrences: 3

Context: ...g_feature_extensor, global_img], dim=1))          img_set_tensor = []         for output_img in output_imgs:      ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=con...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ..._weight)             init.zeros_(module.attention.in_proj_bias)         elif isinstance(module, (nn.Linear, nn.C...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `in_proj_weight`

Occurrences: 1

Context: ....probe)             init.normal_(module.attention.in_proj_weight)             init.zeros_(module.attention.in_proj...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `index_put`

Occurrences: 2

Context: ...=False):             image_embeds = inputs_embeds.index_put(                 indices=positions_tuple, values=...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...rt _calculate_fan_in_and_fan_out  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...tion(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `input_ids`

Occurrences: 24

Context: ...h_feature      def forward(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.T...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...self.mlp = Phi4MultimodalMLP(config)         self.input_layernorm = Phi4MultimodalRMSNorm(config.hidden_size, eps=c...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...nConfig     base_model_prefix = "phi4_vision"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `input_shape`

Occurrences: 9

Context: ..."""Input shape: Batch x Time x Channel"""         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `input_size`

Occurrences: 2

Context: ...register_buffer("global_mean", torch.zeros(config.input_size))         self.register_buffer("global_invstd", t...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `inputs_embeds`

Occurrences: 37

Context: ..._docstring     def forward(         self,         inputs_embeds,         attention_mask: Optional[torch.Tensor] =...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...  self.fc1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 1

Context: ...patches_per_side**2, config.hidden_size)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...ass Phi4MultimodalRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.is_causal = True         self.attention_dropout = config.at...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == num_positions and height == ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... (rotate_half(q_rot) * sin), q_pass], dim=-1)     k_embed = torch.cat([(k_rot * cos) + (rotate_half(k_rot) ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ......, :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:]      q...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ..._dropout = config.attention_dropout          self.k_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `k_rot`

Occurrences: 3

Context: ...ss = q[..., :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `kernel_size`

Occurrences: 14

Context: ...     out_channels=config.hidden_size,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `key_padding_mask`

Occurrences: 1

Context: ...uery=probe, key=hidden_state, value=hidden_state, key_padding_mask=~attention_mask         )[0]          residual = ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `key_states`

Occurrences: 18

Context: ...e: nn.Module,     query_states: torch.Tensor,     key_states: torch.Tensor,     value_states: torch.Tensor,   ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `last_hidden_state`

Occurrences: 10

Context: ...gs,             )          return BaseModelOutput(last_hidden_state=hidden_states)   def variance_scaling_(tensor, mo...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `layer_idx`

Occurrences: 12

Context: ...nit__()         self.config = config         self.layer_idx = config.vision_config.feature_layer         self...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...oConfig):         super().__init__()         self.layer_norm = nn.LayerNorm(config.hidden_size)         self.a...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `layer_norm_att`

Occurrences: 2

Context: ...out = Phi4MultimodalAudioMLP(config)         self.layer_norm_att = nn.LayerNorm(config.hidden_size)         self.l...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...r_norm1 = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.self_attn = Phi4MultimodalVisionAtt...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `lecun_normal_`

Occurrences: 2

Context: ...ror(f"invalid distribution {distribution}")   def lecun_normal_(tensor):     variance_scaling_(tensor, mode="fan_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `left_chunk`

Occurrences: 4

Context: ...aming_mask(self, seq_len, batch_size, chunk_size, left_chunk):         # Create mask matrix for streaming     ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `left_window`

Occurrences: 4

Context: ...r   def adaptive_enc_mask(x_len, chunk_start_idx, left_window=0, right_window=0):     """     The function is v...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size)          return ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...odel):     config: Phi4MultimodalVisionConfig     main_input_name = "pixel_values"      def __init__(self, config: ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `mask_function`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          mask_function = create_causal_mask if self.config.sliding_windo...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `mask_left`

Occurrences: 2

Context: ...] = 0     boundary_left = start_pad[idx_left]     mask_left = seq_range_expand >= boundary_left.unsqueeze(-1)...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `mask_right`

Occurrences: 2

Context: ..._idx)     boundary_right = end_pad[idx_right]     mask_right = seq_range_expand < boundary_right.unsqueeze(-1)...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...ort         relative_position = relative_position.masked_fill(relative_position < -self.max_distance, -self.max...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `masks_unfold`

Occurrences: 5

Context: ...ld_tensor(hidden_states, max_seq_len)             masks_unfold = None             if mask is not None:          ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `math`

Occurrences: 7

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `max_audio_length`

Occurrences: 5

Context: ...:             return hidden_states, None          max_audio_length = hidden_states.shape[1]         feature_lens = m...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `max_distance`

Occurrences: 6

Context: ...Config):         super().__init__()          self.max_distance = config.bias_max_distance         self.symmetric...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `max_im_h`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          max_im_h, max_im_w = pixel_values.size(2), pixel_values.si...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `max_im_w`

Occurrences: 2

Context: ...eds.flatten(2).transpose(1, 2)          max_im_h, max_im_w = pixel_values.size(2), pixel_values.size(3)     ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `max_nb_patches_h`

Occurrences: 2

Context: ...ixel_values.size(2), pixel_values.size(3)         max_nb_patches_h, max_nb_patches_w = max_im_h // self.patch_size, ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `max_nb_patches_w`

Occurrences: 2

Context: ...), pixel_values.size(3)         max_nb_patches_h, max_nb_patches_w = max_im_h // self.patch_size, max_im_w // self.p...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ...stantiate bias compatible with shape of x         max_pos = x.size(1)         context_position = torch.aran...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `max_seq_len`

Occurrences: 19

Context: ...nit.zeros_(module.b2)   def unfold_tensor(tensor, max_seq_len):     """     For a given tensor with shape of (N...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `memory_position`

Occurrences: 2

Context: ...vice=x.device, dtype=torch.long)[:, None]         memory_position = torch.arange(max_pos, device=x.device, dtype=to...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `merged_audio_embeds`

Occurrences: 4

Context: ...= down_proj(audio_encoder_hidden_states)          merged_audio_embeds = torch.cat(             [audio_embeds[i, : audio...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `merged_img_set_tensor`

Occurrences: 4

Context: ... img_set_tensor.append(img_feature_proj)          merged_img_set_tensor = torch.cat(img_set_tensor, dim=1).squeeze(0)    ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...:                 past_key_values = None          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ithPooling,     CausalLMOutputWithPast, ) from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `n_patches`

Occurrences: 4

Context: ...m_out = config.vision_config.hidden_size          n_patches = config.vision_config.image_size // config.visio...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...=-1)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `nb_patches_h`

Occurrences: 2

Context: ...k in enumerate(patch_attention_mask):             nb_patches_h = p_attn_mask[:, 0].sum()             nb_patches_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `nb_patches_w`

Occurrences: 2

Context: ...b_patches_h = p_attn_mask[:, 0].sum()             nb_patches_w = p_attn_mask[0].sum()              fractional_co...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `nemo_activation`

Occurrences: 1

Context: ...ling_factor))         self.act_fn = ACT2FN[config.nemo_activation]         conv_channels = config.nemo_conv_channel...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `nemo_conv_channels`

Occurrences: 1

Context: ...g.nemo_activation]         conv_channels = config.nemo_conv_channels          layers = [             nn.Conv2d(1, conv...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `nemo_final_size`

Occurrences: 1

Context: ...self.out = torch.nn.Linear(conv_channels * config.nemo_final_size, config.hidden_size)      def forward(self, hidde...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `new_bsz`

Occurrences: 2

Context: ...e=(1, max_seq_len), stride=(1, max_seq_len))      new_bsz, _, slen = tensor.shape     tensor = tensor.view(...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...e(0)          dim = embeddings.shape[-1]          new_height = height // self.patch_size         new_width = w...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...   new_height = height // self.patch_size         new_width = width // self.patch_size          sqrt_num_posi...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ... Phi4MultimodalVisionAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `non_image_position_mask`

Occurrences: 2

Context: ..._config.image_token_id).unsqueeze(-1)             non_image_position_mask = ~image_position_mask          image_embeds = No...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_attention_heads`

Occurrences: 15

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.nu...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_blocks`

Occurrences: 1

Context: ...nformerEncoderLayer(config) for _ in range(config.num_blocks)]         )         self.gradient_checkpointing =...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_buckets`

Occurrences: 4

Context: ...lf.symmetric = config.bias_symmetric         self.num_buckets = self.max_distance         if not config.bias_sy...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...dding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=config.hidden_size,    ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_hidden_layers`

Occurrences: 3

Context: ..."""     Transformer encoder consisting of `config.num_hidden_layers` self attention layers. Each layer is a     [`Phi...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_img_tokens`

Occurrences: 1

Context: ...1, 0, 1))             n_patches += 1         self.num_img_tokens = (n_patches // 2) ** 2          self.drop = nn.D...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_key_value_heads`

Occurrences: 10

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...ion_transformer.py#L179-L211         """          num_patches = embeddings.shape[1]         num_positions = sel...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_patches_per_side`

Occurrences: 5

Context: ... self.patch_size = config.patch_size         self.num_patches_per_side = config.image_size // self.patch_size          s...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ...        num_patches = embeddings.shape[1]         num_positions = self.position_embedding.weight.shape[0]        ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...llable from typing import Optional, Union  import numpy as np import torch import torch.nn.functional as ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...on_heads * self.head_dim, bias=True)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `op_size`

Occurrences: 2

Context: ...on_dropout         self.is_causal = True          op_size = config.num_attention_heads * self.head_dim + 2 ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 2

Context: ...            and input_ids.shape[1] >= self.config.original_max_position_embeddings + 1         ):             past_length = cache_po...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=config.hidden_size,             kernel_size=self....

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...fig.hidden_size, config.hidden_size)         self.out_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `output_attentions`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...nit__()         self.config = config         self.output_dim = config.ext_pw_out_channel          self.ext_pw_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ... img_embeds, patch_attention_mask=attention_mask, output_hidden_states=True         )         img_feature = img_processo...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `output_img`

Occurrences: 4

Context: ... dim=1))          img_set_tensor = []         for output_img in output_imgs:             output_img = output_i...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `output_imgs`

Occurrences: 3

Context: ...   image_sizes = image_sizes.view(-1, 2)          output_imgs = []         for idx in range(batch_size):       ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `p_attn_mask`

Occurrences: 4

Context: ...patches_w), fill_value=0)          for batch_idx, p_attn_mask in enumerate(patch_attention_mask):             n...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `pad_mask`

Occurrences: 8

Context: ...udio_length, device=hidden_states.device)         pad_mask = arange_.expand(padding_length.size(0), -1) < pa...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `padding_length`

Occurrences: 6

Context: ...ape[1]         feature_lens = mask.sum(1)         padding_length = torch.ceil(feature_lens / self.subsampling_fact...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `partial_rotary_factor`

Occurrences: 3

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `past_key_values`

Occurrences: 28

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `past_length`

Occurrences: 2

Context: ...ax_position_embeddings + 1         ):             past_length = cache_position[0]             if past_length <=...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `patch_attention_mask`

Occurrences: 15

Context: ...ef forward(self, pixel_values: torch.FloatTensor, patch_attention_mask: torch.BoolTensor) -> torch.Tensor:         batch...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `patch_embedding`

Occurrences: 4

Context: ...onfig.image_size // self.patch_size          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...       batch_size = pixel_values.size(0)          patch_embeds = self.patch_embedding(pixel_values)         embe...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `patch_feature`

Occurrences: 19

Context: ...sor_output.hidden_states[self.layer_idx]          patch_feature = img_feature         # reshape to 2D tensor     ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `patch_pos_embed`

Occurrences: 10

Context: ...lf.position_embedding(self.position_ids)          patch_pos_embed = self.position_embedding.weight.unsqueeze(0)    ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `patch_size`

Occurrences: 12

Context: ...nit__()         self.config = config         self.patch_size = config.patch_size         self.num_patches_per_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...    return patch_pos_embed      def forward(self, pixel_values: torch.FloatTensor, patch_attention_mask: torch.B...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `pooled_output`

Occurrences: 2

Context: ...= self.post_layernorm(last_hidden_state)          pooled_output = self.head(             hidden_state=last_hidden...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,         )   class Phi4MultimodalIm...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `pos_ids`

Occurrences: 2

Context: ...al_coords_w, boundaries, right=True)              pos_ids = (bucket_coords_h[:, None] * self.num_patches_pe...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `position_embedding`

Occurrences: 7

Context: ...ize             )             init.normal_(module.position_embedding.weight, std=1 / np.sqrt(width))         elif isin...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `position_ids`

Occurrences: 35

Context: ...:             return self.position_embedding(self.position_ids)          patch_pos_embed = self.position_embeddi...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `positions_tuple`

Occurrences: 4

Context: ...evice)          with torch.no_grad():             positions_tuple = torch.nonzero(input_ids == self.config.vision_c...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Phi4MultimodalRMSNorm(config.hidden_size, eps=c...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ... Phi4MultimodalVisionEncoder(config)         self.post_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `pw_conv`

Occurrences: 2

Context: ...groups=config.hidden_size,         )         self.pw_conv = nn.Conv1d(             config.hidden_size * con...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...s = k[..., :rotary_dim], k[..., rotary_dim:]      q_embed = torch.cat([(q_rot * cos) + (rotate_half(q_rot) ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...e_dim)      rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:]     k_...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...fig.hidden_size, config.hidden_size)         self.q_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `q_rot`

Occurrences: 3

Context: ...nsqueeze_dim)      rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `qkv_proj`

Occurrences: 2

Context: ...dim, config.hidden_size, bias=False)         self.qkv_proj = nn.Linear(config.hidden_size, op_size, bias=Fal...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `query_pos`

Occurrences: 5

Context: ...       qkv = self.qkv_proj(hidden_states)         query_pos = self.config.num_attention_heads * self.head_dim...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `query_states`

Occurrences: 13

Context: ...ger_attention_forward(     module: nn.Module,     query_states: torch.Tensor,     key_states: torch.Tensor,     ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...oConfig):         super().__init__()         self.register_buffer("global_mean", torch.zeros(config.input_size))   ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `relative`

Occurrences: 1

Context: ...ax_distance - 1         )          # mapping from relative position to index in the bias parameter         b...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `relative_attention_bias`

Occurrences: 2

Context: ...e hs_mask based on the unfolded pad mask          relative_attention_bias = self.relative_attention_bias_layer(hidden_state...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `relative_attention_bias_layer`

Occurrences: 2

Context: ...odalAudioNemoConvSubsampling(config)         self.relative_attention_bias_layer = Phi4MultimodalAudioRelativeAttentionBias(config...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `relative_position`

Occurrences: 8

Context: ...vice=x.device, dtype=torch.long)[None, :]         relative_position = memory_position - context_position         # cl...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `reshaped_image_attention_mask`

Occurrences: 3

Context: ...image_attention_mask is not None:                 reshaped_image_attention_mask = (                     image_attention_mask[idx,...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `resid_attn_dropout`

Occurrences: 2

Context: ...rm_eps)         self.config = config         self.resid_attn_dropout = nn.Dropout(config.resid_pdrop)         self.res...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `resid_mlp_dropout`

Occurrences: 2

Context: ...out = nn.Dropout(config.resid_pdrop)         self.resid_mlp_dropout = nn.Dropout(config.resid_pdrop)      def forward...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ...      self.resid_attn_dropout = nn.Dropout(config.resid_pdrop)         self.resid_mlp_dropout = nn.Dropout(conf...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... script ."         >>> inputs = tokenizer(prompt, return_tensors="pt")         >>> # Generate         >>> generate...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `right_window`

Occurrences: 3

Context: ...e_enc_mask(x_len, chunk_start_idx, left_window=0, right_window=0):     """     The function is very important fo...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...4MultimodalRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Phi4Mult...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `rope_parameters`

Occurrences: 3

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ..._dim)     sin = sin.unsqueeze(unsqueeze_dim)      rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotar...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Phi4MultimodalRotaryEmbedding(config=config)   ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...)          return self.down_proj(up_states)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `sampling_num`

Occurrences: 2

Context: ...pling_factor = config.time_reduction         self.sampling_num = int(math.log2(self.subsampling_factor))        ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.self_attn = Phi4MultimodalVisionAttention(config)         s...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `self_attn_weights`

Occurrences: 1

Context: ..._layernorm(hidden_states)          hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `seq_len`

Occurrences: 17

Context: ...  self.post_init()      def _streaming_mask(self, seq_len, batch_size, chunk_size, left_chunk):         # C...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `seq_range`

Occurrences: 3

Context: ...to the end, so it becomes [0,18,36,48, x_len]     seq_range = torch.arange(0, x_len).unsqueeze(-1)     idx = ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `seq_range_expand`

Occurrences: 3

Context: ...) & (seq_range >= start_pad)).nonzero()[:, 1]     seq_range_expand = torch.arange(0, x_len).unsqueeze(0).expand(x_le...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `simple_eager_attention_forward`

Occurrences: 3

Context: ...hidden_states)         return hidden_states   def simple_eager_attention_forward(     module: nn.Module,     query_states: torch.T...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...ut,             scaling=self.scaling,             sliding_window=getattr(self.config, "sliding_window", None),    ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `sqrt_num_positions`

Occurrences: 3

Context: ...    new_width = width // self.patch_size          sqrt_num_positions = torch_int(num_positions**0.5)         patch_pos...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `start_pad`

Occurrences: 3

Context: ...rt_idx = torch.Tensor(chunk_start_idx).long()     start_pad = torch.nn.functional.pad(         chunk_start_id...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `streaming_mask`

Occurrences: 4

Context: ...masks = self.embed(hidden_states, masks)          streaming_mask = enc_streaming_mask         if streaming_mask is...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `sub_img`

Occurrences: 10

Context: ...).reshape(1, -1, self.image_dim_out)              sub_img = img_features[idx, 1:]             sub_img = sub...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `sub_img_feature_extensor`

Occurrences: 5

Context: ...h.zeros([1, 1, self.image_dim_out]))         self.sub_img_feature_extensor = nn.Parameter(torch.zeros([1, 1, 1, self.image_d...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `subsampled_pad_mask`

Occurrences: 2

Context: ...s_mask did not consider extra pad                 subsampled_pad_mask = mask.squeeze(1)  # [bz, subsampled_unmask_seq_l...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `subsampled_unmask_seq_len`

Occurrences: 1

Context: ...    subsampled_pad_mask = mask.squeeze(1)  # [bz, subsampled_unmask_seq_len]                 extra_padded_subsamlped_pad_mask...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `subsampling_factor`

Occurrences: 3

Context: ...oConfig):         super().__init__()         self.subsampling_factor = config.time_reduction         self.sampling_num...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 3

Context: ... "phi4_vision"     input_modalities = "image"     supports_gradient_checkpointing = True      _no_split_modules = ["Phi4MultimodalV...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `target_device`

Occurrences: 5

Context: ...embeddings.patch_embedding.weight.dtype)          target_device = self.img_projection_up.bias.device         targ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `target_dtype`

Occurrences: 4

Context: ...vice = self.img_projection_up.bias.device         target_dtype = self.img_projection_up.bias.dtype          batc...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `temporary_extensor`

Occurrences: 5

Context: ...ize, self.image_dim_out).contiguous()             temporary_extensor = self.sub_img_feature_extensor.repeat(1, base_fe...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...beddings.patch_embedding      @check_model_inputs(tie_last_hidden_states=False)     def forward(         self,         pix...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `time_reduction`

Occurrences: 2

Context: ...init__()         self.subsampling_factor = config.time_reduction         self.sampling_num = int(math.log2(self.su...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `torch`

Occurrences: 187

Context: ...import Optional, Union  import numpy as np import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `torch.nn.functional`

Occurrences: 3

Context: ...al, Union  import numpy as np import torch import torch.nn.functional as F from torch import nn from torch.nn.init impo...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `torch.nn.init`

Occurrences: 1

Context: ...orch.nn.functional as F from torch import nn from torch.nn.init import _calculate_fan_in_and_fan_out  from ... im...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `torch_int`

Occurrences: 2

Context: ......utils import auto_docstring, can_return_tuple, torch_int from ...utils.generic import TransformersKwargs, ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/phi4_multimodal/modular_phi4_multimodal.py...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ... distribution == "truncated_normal":         init.trunc_normal_(tensor, std=math.sqrt(variance) / 0.8796256610342...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `truncated_normal`

Occurrences: 2

Context: ...  variance = 1.0 / denom      if distribution == "truncated_normal":         init.trunc_normal_(tensor, std=math.sqr...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `unfold_tensor`

Occurrences: 3

Context: ...dule.b1)             init.zeros_(module.b2)   def unfold_tensor(tensor, max_seq_len):     """     For a given ten...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `up_proj`

Occurrences: 4

Context: ...io_config.audio_token_id, as_tuple=True)          up_proj = self.up_proj_for_speech if audio_projection_mod...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `up_proj_for_speech`

Occurrences: 2

Context: ...el._from_config(config.audio_config)         self.up_proj_for_speech = nn.Linear(             config.audio_config.hidd...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `up_proj_for_vision_speech`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.up_proj_for_vision_speech = nn.Linear(             config.audio_config.hidd...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `up_states`

Occurrences: 14

Context: ...n_states = self.layer_norm(hidden_states)         up_states = self.gate_up_proj(hidden_states)         up_sta...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `use_cache`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `useful_height`

Occurrences: 3

Context: ...base_feat_size)                 )                 useful_height = int(reshaped_image_attention_mask[0, :, 0].sum(...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `useful_width`

Occurrences: 2

Context: ...ntion_mask[0, :, 0].sum().item())                 useful_width = int(reshaped_image_attention_mask[0, 0, :].sum(...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...fig.hidden_size, config.hidden_size)         self.v_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `value_states`

Occurrences: 14

Context: ...: torch.Tensor,     key_states: torch.Tensor,     value_states: torch.Tensor,     attention_mask: Optional[torch...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `variance_scaling_`

Occurrences: 3

Context: ...odelOutput(last_hidden_state=hidden_states)   def variance_scaling_(tensor, mode="fan_in", distribution="normal"):   ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `vision_config`

Occurrences: 9

Context: ...f.config = config         self.layer_idx = config.vision_config.feature_layer         self.crop_size = config.vis...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `vision_transformer`

Occurrences: 2

Context: ...ino/blob/de9ee3df6cf39fac952ab558447af1fa1365362a/vision_transformer.py#L174-L194, and         - https://github.com/fa...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `width_ratio`

Occurrences: 6

Context: ...ight_ratio = height // self.crop_size             width_ratio = width // self.crop_size             area_ratio ...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `x_len`

Occurrences: 7

Context: ...guous()     return tensor   def adaptive_enc_mask(x_len, chunk_start_idx, left_window=0, right_window=0):...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

### `xs_len`

Occurrences: 1

Context: ...ormer Transducer Streaming mode     Args:         xs_len (int): sequence length         chunk_start_idx (l...

[View in documentation](modeling_phi4_multimodal.py_docs.md)

