# Keywords: modular_phi4_multimodal.py

**File**: `src/transformers/models/phi4_multimodal/modular_phi4_multimodal.py`
**Keywords extracted**: 390

---

## Keyword Index

### `ACT2FN`

Occurrences: 5

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...port RopeParameters from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Phi4MultimodalForCausalLM         >>> model = Ph...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...ention_mask from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutput...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPooling,     CausalLMOutp...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...BaseModelOutput,     BaseModelOutputWithPast,     BaseModelOutputWithPooling,     CausalLMOutputWithPast, ) from ...modeling_r...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...s: torch.FloatTensor, patch_attention_mask: torch.BoolTensor) -> torch.Tensor:         batch_size = pixel_valu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...License.  import math from collections.abc import Callable from typing import Optional, Union  import numpy ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `FloatTensor`

Occurrences: 20

Context: ..._size)      def forward(self, pixel_values: torch.FloatTensor, patch_attention_mask: torch.BoolTensor) -> torch...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ..._(module.bias)         elif isinstance(module, nn.LayerNorm):             init.zeros_(module.bias)           ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `LongTensor`

Occurrences: 17

Context: ...f forward(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.Tensor,         ima...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...super().__init__(config)         self.layers = nn.ModuleList(             [Phi4MultimodalVisionEncoderLayer(co...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Optional`

Occurrences: 60

Context: ...ollections.abc import Callable from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi3Config`

Occurrences: 2

Context: ...odel_inputs from ..phi3.configuration_phi3 import Phi3Config from ..phi3.modeling_phi3 import (     Phi3Decode...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioAttention`

Occurrences: 2

Context: ...ropout(hidden_states)          return out   class Phi4MultimodalAudioAttention(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioConfig`

Occurrences: 20

Context: ...       self.feature_layer = feature_layer   class Phi4MultimodalAudioConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioConformerEncoderLayer`

Occurrences: 3

Context: ...es.permute([0, 2, 1]))         return out   class Phi4MultimodalAudioConformerEncoderLayer(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioConvModule`

Occurrences: 2

Context: ...b2)         return out.permute([0, 2, 1])   class Phi4MultimodalAudioConvModule(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioDepthWiseSeparableConv1d`

Occurrences: 2

Context: ...j(attn_output)         return attn_output   class Phi4MultimodalAudioDepthWiseSeparableConv1d(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioEmbedding`

Occurrences: 2

Context: ...eze(-1)     return mask_left & mask_right   class Phi4MultimodalAudioEmbedding(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioGluPointWiseConv`

Occurrences: 3

Context: ...self.pw_conv(self.dw_conv(hidden_states))   class Phi4MultimodalAudioGluPointWiseConv(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioMLP`

Occurrences: 3

Context: ...#########################################   class Phi4MultimodalAudioMLP(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioMeanVarianceNormLayer`

Occurrences: 2

Context: ... 1).unsqueeze(0)          return att_bias   class Phi4MultimodalAudioMeanVarianceNormLayer(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Phi4MultimodalAudioModel`]. It is used to instantiate a     Phi4Multimodal...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioNemoConvSubsampling`

Occurrences: 2

Context: ...r_norm(hidden_states)          return out   class Phi4MultimodalAudioNemoConvSubsampling(torch.nn.Module):     def __init__(self, config: ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioPreTrainedModel`

Occurrences: 3

Context: ...ean) * self.global_invstd   @auto_docstring class Phi4MultimodalAudioPreTrainedModel(PreTrainedModel):     config: Phi4MultimodalAudio...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalAudioRelativeAttentionBias`

Occurrences: 2

Context: ...turn hidden_states, pad_mask.unsqueeze(1)   class Phi4MultimodalAudioRelativeAttentionBias(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalConfig`

Occurrences: 8

Context: ... 1)         self.nemo_final_size = length   class Phi4MultimodalConfig(Phi3Config):     r"""     This is the configurati...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalDecoderLayer`

Occurrences: 2

Context: ...4MultimodalRMSNorm(Phi3RMSNorm):     pass   class Phi4MultimodalDecoderLayer(Phi3DecoderLayer):     pass   class Phi4Multimoda...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalFeatureEmbedding`

Occurrences: 2

Context: ...lDecoderLayer(Phi3DecoderLayer):     pass   class Phi4MultimodalFeatureEmbedding(nn.Module):     """Image-audio embedding."""     ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalForCausalLM`

Occurrences: 4

Context: ..._values if use_cache else None,         )   class Phi4MultimodalForCausalLM(Phi3ForCausalLM):     _tied_weights_keys = {"lm_h...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalImageEmbedding`

Occurrences: 3

Context: ...   pooler_output=pooled_output,         )   class Phi4MultimodalImageEmbedding(nn.Module):     """Image embedding."""      def _...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`Phi4MultimodalModel`]. It is used to instantiate a     Phi4Multimodal...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalPreTrainedModel`

Occurrences: 2

Context: ...udio_embeds          return inputs_embeds   class Phi4MultimodalPreTrainedModel(Phi3PreTrainedModel):     input_modalities = ["im...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalRMSNorm`

Occurrences: 2

Context: ...#########################################   class Phi4MultimodalRMSNorm(Phi3RMSNorm):     pass   class Phi4MultimodalDeco...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class Phi4MultimodalVisionAttention(nn.Module):     def __init__(self, config: Phi4Mu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionConfig`

Occurrences: 18

Context: ...)   logger = logging.get_logger(__name__)   class Phi4MultimodalVisionConfig(SiglipVisionConfig):     r"""     This is the con...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionEmbeddings`

Occurrences: 3

Context: ...lize the weights"""         if isinstance(module, Phi4MultimodalVisionEmbeddings):             width = (                 self.conf...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionEncoder`

Occurrences: 2

Context: ...elf.mlp = Phi4MultimodalVisionMLP(config)   class Phi4MultimodalVisionEncoder(SiglipEncoder):     def __init__(self, config: Ph...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionEncoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class Phi4MultimodalVisionEncoderLayer(SiglipEncoderLayer):     def __init__(self, confi...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionMLP`

Occurrences: 4

Context: ...g_window,             **kwargs,         )   class Phi4MultimodalVisionMLP(SiglipMLP):     pass   def simple_eager_attention...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionModel`

Occurrences: 4

Context: ...iguration class to store the configuration of a [`Phi4MultimodalVisionModel`]. It is used to instantiate a     Phi4Multimodal...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionMultiheadAttentionPoolingHead`

Occurrences: 3

Context: ...2.bias, std=1e-6)         elif isinstance(module, Phi4MultimodalVisionMultiheadAttentionPoolingHead):             init.normal_(module.probe)         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Phi4MultimodalVisionPreTrainedModel`

Occurrences: 3

Context: ...ange(config.num_hidden_layers)]         )   class Phi4MultimodalVisionPreTrainedModel(SiglipPreTrainedModel):     config: Phi4Multimoda...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `PreTrainedConfig`

Occurrences: 8

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig from ...masking_utils import create_causal_mask, ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...putWithPast, ) from ...modeling_rope_utils import RopeParameters from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `SiglipEncoder`

Occurrences: 2

Context: ...Config from ..siglip.modeling_siglip import (     SiglipEncoder,     SiglipEncoderLayer,     SiglipMLP,     Sigli...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `SiglipEncoderLayer`

Occurrences: 2

Context: ...p.modeling_siglip import (     SiglipEncoder,     SiglipEncoderLayer,     SiglipMLP,     SiglipMultiheadAttentionPooli...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `SiglipMultiheadAttentionPoolingHead`

Occurrences: 2

Context: ...coder,     SiglipEncoderLayer,     SiglipMLP,     SiglipMultiheadAttentionPoolingHead,     SiglipPreTrainedModel,     SiglipVisionEmbed...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `SiglipPreTrainedModel`

Occurrences: 2

Context: ...MLP,     SiglipMultiheadAttentionPoolingHead,     SiglipPreTrainedModel,     SiglipVisionEmbeddings,     default_flax_emb...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...Norm, ) from ..siglip.configuration_siglip import SiglipVisionConfig from ..siglip.modeling_siglip import (     Siglip...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `SiglipVisionEmbeddings`

Occurrences: 2

Context: ...entionPoolingHead,     SiglipPreTrainedModel,     SiglipVisionEmbeddings,     default_flax_embed_init,     lecun_normal_, ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...o_docstring, logging from ...utils.generic import TransformersKwargs, check_model_inputs from ..phi3.configuration_phi...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, logging from...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...    if time_reduction % 2 != 0:             raise ValueError("`time_reduction` should be a multiple of 2!")   ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `__init__`

Occurrences: 48

Context: ...   model_type = "phi4_multimodal_vision"      def __init__(         self,         hidden_size=1152,         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `_init_weights`

Occurrences: 5

Context: ...ionAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...usal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `_streaming_mask`

Occurrences: 3

Context: ...inal processing         self.post_init()      def _streaming_mask(self, seq_len, batch_size, chunk_size, left_chunk...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `act_fn`

Occurrences: 5

Context: ...m = nn.LayerNorm(config.hidden_size)         self.act_fn = ACT2FN[config.activation]         self.gate_up_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `adaptive_enc_mask`

Occurrences: 2

Context: ...0, 0)          enc_streaming_mask = (             adaptive_enc_mask(seq_len, chunk_start_idx, left_window=left_chunk)...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `area_ratio`

Occurrences: 3

Context: ...width_ratio = width // self.crop_size             area_ratio = height_ratio * width_ratio              global_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `as_tuple`

Occurrences: 2

Context: ..._ids == self.config.vision_config.image_token_id, as_tuple=True)          # Temporarily disable autocast to ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `att_bias`

Occurrences: 4

Context: ...ic else bias_idx + self.num_buckets // 2          att_bias = self.bias_values(bias_idx)         att_bias = a...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `attention_dropout`

Occurrences: 13

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...ates).view(hidden_shape).transpose(1, 2)          attention_interface: Callable = simple_eager_attention_forward       ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `attention_mask`

Occurrences: 32

Context: ...torch.Tensor,     value_states: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     attn_weights = torch.matmul(query_states, key_states.transpose...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `audio_attention_mask`

Occurrences: 16

Context: ...atTensor,         audio_embed_sizes=None,         audio_attention_mask=None,         audio_projection_mode="speech",    ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `audio_config`

Occurrences: 17

Context: ....co/microsoft/Phi-4-multimodal-instruct).         audio_config (`Phi4MultimodalAudioConfig` or `dict`, *optional...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `audio_embed`

Occurrences: 2

Context: ...Phi4MultimodalImageEmbedding(config)         self.audio_embed = Phi4MultimodalAudioEmbedding(config)      def f...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `audio_embed_sizes`

Occurrences: 17

Context: ... audio_input_features: torch.FloatTensor,         audio_embed_sizes=None,         audio_attention_mask=None,         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `audio_embeds`

Occurrences: 12

Context: ...ctional.gelu(audio_encoder_hidden_states)         audio_embeds = down_proj(audio_encoder_hidden_states)         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `audio_encoder_hidden_states`

Occurrences: 6

Context: ...evice=target_device, dtype=target_dtype)          audio_encoder_hidden_states = self.encoder(audio_input_features, audio_attent...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `audio_input_features`

Occurrences: 19

Context: ...sor,         inputs_embeds: torch.Tensor,         audio_input_features: torch.FloatTensor,         audio_embed_sizes=Non...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `audio_projection_mode`

Occurrences: 6

Context: ...=None,         audio_attention_mask=None,         audio_projection_mode="speech",     ) -> torch.FloatTensor:         wit...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `audio_token_id`

Occurrences: 8

Context: ...zer for initializing all weight matrices.         audio_token_id (`int`, *optional*, defaults to 200011):         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, logging from ...utils.generic import Transformer...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `base_feat_size`

Occurrences: 14

Context: ...pe=bool, device=target_device),         )         base_feat_size = int(np.sqrt(img_features.shape[1]))         img...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel):     config: Phi4MultimodalVisionConfig     base_model_prefix = "phi4_vision"     input_modalities = "image"   ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `batch_idx`

Occurrences: 2

Context: ...h * max_nb_patches_w), fill_value=0)          for batch_idx, p_attn_mask in enumerate(patch_attention_mask): ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ..._mask: torch.BoolTensor) -> torch.Tensor:         batch_size = pixel_values.size(0)          patch_embeds = se...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `bias_idx`

Occurrences: 5

Context: ...e position to index in the bias parameter         bias_idx = relative_position         bias_idx = bias_idx.a...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `bias_max_distance`

Occurrences: 5

Context: ...     Time reduction (subsampling factor).         bias_max_distance (`int`, *optional*, defaults to 1000):           ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `bias_symmetric`

Occurrences: 6

Context: ...e for the relative attention bias module.         bias_symmetric (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `bias_values`

Occurrences: 2

Context: ...c:             self.num_buckets *= 2         self.bias_values = nn.Embedding(self.num_buckets, config.num_atten...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...y embedding. Must be between 0.0 and 1.0.         bos_token_id (`int`, *optional*, defaults to 199999):         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `boundary_left`

Occurrences: 2

Context: ... - left_window     idx_left[idx_left < 0] = 0     boundary_left = start_pad[idx_left]     mask_left = seq_range_e...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `boundary_right`

Occurrences: 2

Context: ... len(chunk_start_idx)] = len(chunk_start_idx)     boundary_right = end_pad[idx_right]     mask_right = seq_range_e...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `bucket_coords_h`

Occurrences: 2

Context: ...range(0, 1 - 1e-6, 1 / nb_patches_w)              bucket_coords_h = torch.bucketize(fractional_coords_h, boundaries...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `bucket_coords_w`

Occurrences: 2

Context: ...nal_coords_h, boundaries, right=True)             bucket_coords_w = torch.bucketize(fractional_coords_w, boundaries...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `cache_position`

Occurrences: 15

Context: ...put_hidden_states: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `calculate_hs_mask`

Occurrences: 2

Context: ...    return hidden_states, hs_mask, masks      def calculate_hs_mask(self, hidden_states, device, mask):         max_a...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ... from ...utils.generic import TransformersKwargs, check_model_inputs from ..phi3.configuration_phi3 import Phi3Config ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `chunk_pad_size`

Occurrences: 7

Context: ...    if seq_len % max_seq_len > 0:                 chunk_pad_size = max_seq_len - (seq_len % max_seq_len)          ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `chunk_size`

Occurrences: 8

Context: ...n-linear activation function in the MLPs.         chunk_size (`int`, *optional*, defaults to -1):             ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `chunk_start_idx`

Occurrences: 18

Context: .... if chunksize is 18, s is [0,18,36,....]         chunk_start_idx = np.arange(0, seq_len, chunk_size)         # avo...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         'This is an example script .\n ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `configuration_siglip`

Occurrences: 1

Context: ...PreTrainedModel,     Phi3RMSNorm, ) from ..siglip.configuration_siglip import SiglipVisionConfig from ..siglip.modeling_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig from ...masking_utils imp...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `context_position`

Occurrences: 2

Context: ...th shape of x         max_pos = x.size(1)         context_position = torch.arange(max_pos, device=x.device, dtype=to...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `conv_activation`

Occurrences: 5

Context: ...or the depth-wise separable conv modules.         conv_activation (`str`, *optional*, defaults to `"swish"`):      ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `conv_channels`

Occurrences: 8

Context: ...f.act_fn = ACT2FN[config.nemo_activation]         conv_channels = config.nemo_conv_channels          layers = [  ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `conv_glu_type`

Occurrences: 5

Context: ...          Input size for the audio model.         conv_glu_type (`str`, *optional*, defaults to `"swish"`):      ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ort PreTrainedConfig from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `crop_size`

Occurrences: 8

Context: ...ut ratio for the attention probabilities.         crop_size (`int`, *optional*, defaults to 448):            ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers:             hidden_states = decod...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `default_flax_embed_init`

Occurrences: 2

Context: ...pPreTrainedModel,     SiglipVisionEmbeddings,     default_flax_embed_init,     lecun_normal_, )   logger = logging.get_logg...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `depthwise_multiplier`

Occurrences: 6

Context: ...in the depth-wise separable conv modules.         depthwise_multiplier (`int`, *optional*, defaults to 1):             I...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `depthwise_separable_out_channel`

Occurrences: 5

Context: ... channels in the point-wise conv modules.         depthwise_separable_out_channel (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `device_type`

Occurrences: 2

Context: ...pytorch/issues/132715         with torch.autocast(device_type=inputs_embeds.device.type, enabled=False):       ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ..._size, config.intermediate_size * 2)         self.down_proj = nn.Linear(config.intermediate_size, config.hidd...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `down_proj_for_speech`

Occurrences: 2

Context: ...e_rate, config.hidden_size         )         self.down_proj_for_speech = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `down_proj_for_vision_speech`

Occurrences: 2

Context: ...e_rate, config.hidden_size         )         self.down_proj_for_vision_speech = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `downsample_rate`

Occurrences: 6

Context: ...ber of channels in the nemo conv modules.         downsample_rate (`int`, *optional*, defaults to 1):             D...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `dropout_rate`

Occurrences: 7

Context: ...      The left chunk to create the masks.         dropout_rate (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `dw_conv`

Occurrences: 2

Context: ...int = 0):         super().__init__()         self.dw_conv = nn.Conv1d(             config.hidden_size,     ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `embd_pdrop`

Occurrences: 7

Context: ...     Dropout probability for mlp outputs.         embd_pdrop (`int`, *optional*, defaults to 0.0):            ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `embed_dropout`

Occurrences: 1

Context: ...onfig.hidden_size, self.padding_idx)         self.embed_dropout = nn.Dropout(config.embd_pdrop)          self.emb...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `embed_tokens_extend`

Occurrences: 2

Context: ...out = nn.Dropout(config.embd_pdrop)          self.embed_tokens_extend = Phi4MultimodalFeatureEmbedding(config)         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `enc_streaming_mask`

Occurrences: 11

Context: ...t_idx = np.insert(chunk_start_idx, 0, 0)          enc_streaming_mask = (             adaptive_enc_mask(seq_len, chunk_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `encoder_embedding`

Occurrences: 2

Context: ...onfig)         self.config = config          self.encoder_embedding = Phi4MultimodalAudioMeanVarianceNormLayer(config...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ... else patch_attention_mask             )          encoder_outputs: BaseModelOutput = self.encoder(             inpu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `end_pad`

Occurrences: 3

Context: ...e beginning, so it becomes [0, 0, 18, 36, 48]     end_pad = torch.nn.functional.pad(         chunk_start_id...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `eos_token_id`

Occurrences: 4

Context: ... id of the "beginning-of-sequence" token.         eos_token_id (`int` or `list[int]`, *optional*, defaults to `[...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `ext_pw_out_channel`

Occurrences: 9

Context: ...s to 0.0):             The dropout ratio.         ext_pw_out_channel (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `extra_padded_subsamlped_pad_mask`

Occurrences: 4

Context: ...# [bz, subsampled_unmask_seq_len]                 extra_padded_subsamlped_pad_mask = F.pad(                     subsampled_pad_mask,...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `feature_layer`

Occurrences: 10

Context: ... 200010):             The image token id.         feature_layer (`int`, *optional*, defaults to -2):             ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `feature_lens`

Occurrences: 4

Context: ...max_audio_length = hidden_states.shape[1]         feature_lens = mask.sum(1)         padding_length = torch.ceil...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `feed_forward_in`

Occurrences: 2

Context: ...Config):         super().__init__()          self.feed_forward_in = Phi4MultimodalAudioMLP(config)         self.sel...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `feed_forward_out`

Occurrences: 2

Context: ...hi4MultimodalAudioConvModule(config)         self.feed_forward_out = Phi4MultimodalAudioMLP(config)         self.lay...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...batch_size, max_nb_patches_h * max_nb_patches_w), fill_value=0)          for batch_idx, p_attn_mask in enumera...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `forward`

Occurrences: 21

Context: ... Dimensionality of the "intermediate" (i.e., feed-forward) layer in the Transformer encoder.         num_hi...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `forward_embeddings`

Occurrences: 2

Context: ...     )         return enc_streaming_mask      def forward_embeddings(self, hidden_states, masks):         """Forwardin...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `fractional_coords_h`

Occurrences: 2

Context: ... nb_patches_w = p_attn_mask[0].sum()              fractional_coords_h = torch.arange(0, 1 - 1e-6, 1 / nb_patches_h)    ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `fractional_coords_w`

Occurrences: 2

Context: ...arange(0, 1 - 1e-6, 1 / nb_patches_h)             fractional_coords_w = torch.arange(0, 1 - 1e-6, 1 / nb_patches_w)    ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...tion     >>> configuration = Phi4MultimodalConfig.from_pretrained("microsoft/Phi-4-multimodal-instruct")      >>> #...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...f.act_fn = ACT2FN[config.activation]         self.gate_up_proj = nn.Linear(config.hidden_size, config.intermedia...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ..._tensors="pt")         >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `get_img_features`

Occurrences: 2

Context: ...ch.zeros([1, 1, 1, self.image_dim_out]))      def get_img_features(self, img_embeds: torch.FloatTensor, attention_ma...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Module:         return self.embedding...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...bed_init,     lecun_normal_, )   logger = logging.get_logger(__name__)   class Phi4MultimodalVisionConfig(Sigl...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `global_img`

Occurrences: 6

Context: ...a_ratio = height_ratio * width_ratio              global_img = img_features[idx, :1]             global_img = ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `global_img_feature_extensor`

Occurrences: 3

Context: ...fig.hidden_size, config.hidden_size)         self.global_img_feature_extensor = nn.Parameter(torch.zeros([1, 1, self.image_dim_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `global_invstd`

Occurrences: 2

Context: ...config.input_size))         self.register_buffer("global_invstd", torch.ones(config.input_size))      def forward...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `global_mean`

Occurrences: 2

Context: ... super().__init__()         self.register_buffer("global_mean", torch.zeros(config.input_size))         self.re...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `glu_act`

Occurrences: 2

Context: ...hannel * 2, kernel_size=1, stride=1)         self.glu_act = ACT2FN[config.conv_glu_type]         self.b1 = ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ... range(config.num_blocks)]         )         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...m_heads = config.num_attention_heads         self.head_dim = self.embed_dim // self.num_heads         self.s...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `height_ratio`

Occurrences: 7

Context: ...     height, width = image_sizes[idx]             height_ratio = height // self.crop_size             width_rati...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `hidden_shape`

Occurrences: 8

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `hidden_size`

Occurrences: 59

Context: ...Config`] for more information.      Args:         hidden_size (`int`, *optional*, defaults to 1152):           ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `hidden_state`

Occurrences: 12

Context: ...ultimodalVisionMLP(config)      def forward(self, hidden_state, attention_mask):         batch_size = hidden_sta...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `hidden_states`

Occurrences: 110

Context: ...den_size)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `hidden_states_pad`

Occurrences: 2

Context: ...           if chunk_pad_size > 0:                 hidden_states_pad = F.pad(hidden_states, (0, 0, 0, chunk_pad_size),...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `hs_mask`

Occurrences: 10

Context: ...sk is not None and masks is not None:             hs_mask = masks & streaming_mask         elif masks is no...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `idx_left`

Occurrences: 4

Context: ...ange(0, x_len).unsqueeze(0).expand(x_len, -1)     idx_left = idx - left_window     idx_left[idx_left < 0] = ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `idx_right`

Occurrences: 4

Context: ...q_range_expand >= boundary_left.unsqueeze(-1)     idx_right = idx + right_window     idx_right[idx_right > le...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `image_attention_mask`

Occurrences: 18

Context: ...age_sizes: Optional[torch.Tensor] = None,         image_attention_mask: Optional[torch.Tensor] = None,     ) -> torch.Fl...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `image_dim_out`

Occurrences: 10

Context: ...ize = config.vision_config.crop_size         self.image_dim_out = config.vision_config.hidden_size          n_pat...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `image_embed`

Occurrences: 2

Context: ...= config.audio_config.audio_token_id         self.image_embed = Phi4MultimodalImageEmbedding(config)         se...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `image_embeds`

Occurrences: 10

Context: ...s_embeds.device.type, enabled=False):             image_embeds = inputs_embeds.index_put(                 indice...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `image_pixel_values`

Occurrences: 21

Context: ...sor,         inputs_embeds: torch.Tensor,         image_pixel_values: torch.FloatTensor,         image_sizes: Optional...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `image_position_mask`

Occurrences: 3

Context: ...Tensor:         with torch.no_grad():             image_position_mask = (input_ids == self.config.vision_config.image_t...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `image_size`

Occurrences: 6

Context: ...  Number of channels in the input images.         image_size (`int`, *optional*, defaults to 448):            ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `image_sizes`

Occurrences: 18

Context: ...   image_pixel_values: torch.FloatTensor,         image_sizes: Optional[torch.Tensor] = None,         image_att...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `image_token_compression`

Occurrences: 2

Context: ...l._from_config(config.vision_config)         self.image_token_compression = nn.AvgPool2d(kernel_size=2, stride=2)         s...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `image_token_id`

Occurrences: 9

Context: ...          Crop size for the input images.         image_token_id (`int`, *optional*, defaults to 200010):         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `img_embeds`

Occurrences: 2

Context: ....image_dim_out]))      def get_img_features(self, img_embeds: torch.FloatTensor, attention_mask=None) -> torch...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `img_feature`

Occurrences: 2

Context: ...mask, output_hidden_states=True         )         img_feature = img_processor_output.hidden_states[self.layer_i...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `img_feature_proj`

Occurrences: 6

Context: ...ce=target_device, dtype=target_dtype)             img_feature_proj = self.img_projection_up(output_img)             ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `img_features`

Occurrences: 6

Context: ...batch_size = image_pixel_values.shape[0]          img_features = self.get_img_features(             image_pixel_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `img_processor`

Occurrences: 3

Context: ...drop = nn.Dropout(config.embd_pdrop)         self.img_processor = Phi4MultimodalVisionModel._from_config(config.v...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `img_processor_output`

Occurrences: 2

Context: ...ttention_mask=None) -> torch.FloatTensor:         img_processor_output = self.img_processor(             img_embeds, pat...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `img_processor_padding`

Occurrences: 3

Context: ...e         if n_patches % 2 != 0:             self.img_processor_padding = nn.ReflectionPad2d((0, 1, 0, 1))             n_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `img_projection_down`

Occurrences: 2

Context: ...f.image_dim_out, config.hidden_size)         self.img_projection_down = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `img_projection_up`

Occurrences: 4

Context: ...n.AvgPool2d(kernel_size=2, stride=2)         self.img_projection_up = nn.Linear(self.image_dim_out, config.hidden_siz...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `img_set_tensor`

Occurrences: 3

Context: ...g_feature_extensor, global_img], dim=1))          img_set_tensor = []         for output_img in output_imgs:      ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=con...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ..._weight)             init.zeros_(module.attention.in_proj_bias)         elif isinstance(module, (nn.Linear, nn.C...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `in_proj_weight`

Occurrences: 1

Context: ....probe)             init.normal_(module.attention.in_proj_weight)             init.zeros_(module.attention.in_proj...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `index_put`

Occurrences: 2

Context: ...=False):             image_embeds = inputs_embeds.index_put(                 indices=positions_tuple, values=...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `initializer_range`

Occurrences: 8

Context: ...ple rate for the audio feature extractor.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...tion(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `input_ids`

Occurrences: 24

Context: ...h_feature      def forward(         self,         input_ids: torch.LongTensor,         inputs_embeds: torch.T...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...nConfig     base_model_prefix = "phi4_vision"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ..."""Input shape: Batch x Time x Channel"""         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `input_size`

Occurrences: 7

Context: ... activation function in the conv modules.         input_size (`int`, *optional*, defaults to 80):             ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `inputs_embeds`

Occurrences: 35

Context: ...puts: BaseModelOutput = self.encoder(             inputs_embeds=hidden_states,             attention_mask=attenti...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Phi3Model`].         hidde...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `intermediate_size`

Occurrences: 14

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 4304):           ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...  self.scaling = self.head_dim**-0.5         self.is_causal = True         self.attention_dropout = config.at...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`. Whether to tie weight embeddings or not.  ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `k_proj`

Occurrences: 6

Context: ..._dropout = config.attention_dropout          self.k_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `kernel_size`

Occurrences: 18

Context: ...or the depth-wise separable conv modules.         kernel_size (`int`, *optional*, defaults to 3):             K...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `key_padding_mask`

Occurrences: 1

Context: ...uery=probe, key=hidden_state, value=hidden_state, key_padding_mask=~attention_mask         )[0]          residual = ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...e: nn.Module,     query_states: torch.Tensor,     key_states: torch.Tensor,     value_states: torch.Tensor,   ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...defaults to 8):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...on_mask,             **kwargs,         )          last_hidden_state = encoder_outputs.last_hidden_state         last_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `layer_idx`

Occurrences: 5

Context: ...nit__()         self.config = config         self.layer_idx = config.vision_config.feature_layer         self...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...oConfig):         super().__init__()         self.layer_norm = nn.LayerNorm(config.hidden_size)         self.a...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `layer_norm_att`

Occurrences: 2

Context: ...out = Phi4MultimodalAudioMLP(config)         self.layer_norm_att = nn.LayerNorm(config.hidden_size)         self.l...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `lecun_normal_`

Occurrences: 2

Context: ...isionEmbeddings,     default_flax_embed_init,     lecun_normal_, )   logger = logging.get_logger(__name__)   clas...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `left_chunk`

Occurrences: 8

Context: ...      The chunk size to create the masks.         left_chunk (`int`, *optional*, defaults to 18):             ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `left_window`

Occurrences: 4

Context: ...      adaptive_enc_mask(seq_len, chunk_start_idx, left_window=left_chunk)             .unsqueeze(0)            ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...alLM(Phi3ForCausalLM):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `logits_to_keep`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size)          return ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...odel):     config: Phi4MultimodalVisionConfig     main_input_name = "pixel_values"      def __init__(self, config: ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `mask_function`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          mask_function = create_causal_mask if self.config.sliding_windo...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `mask_left`

Occurrences: 2

Context: ...] = 0     boundary_left = start_pad[idx_left]     mask_left = seq_range_expand >= boundary_left.unsqueeze(-1)...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `mask_right`

Occurrences: 2

Context: ..._idx)     boundary_right = end_pad[idx_right]     mask_right = seq_range_expand < boundary_right.unsqueeze(-1)...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...ort         relative_position = relative_position.masked_fill(relative_position < -self.max_distance, -self.max...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `masks_unfold`

Occurrences: 5

Context: ...ld_tensor(hidden_states, max_seq_len)             masks_unfold = None             if mask is not None:          ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `math`

Occurrences: 6

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from typing ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `max_audio_length`

Occurrences: 5

Context: ...:             return hidden_states, None          max_audio_length = hidden_states.shape[1]         feature_lens = m...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `max_distance`

Occurrences: 6

Context: ...Config):         super().__init__()          self.max_distance = config.bias_max_distance         self.symmetric...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `max_im_h`

Occurrences: 2

Context: ... patch_embeds.flatten(2).transpose(1, 2)          max_im_h, max_im_w = pixel_values.size(2), pixel_values.si...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `max_im_w`

Occurrences: 2

Context: ...eds.flatten(2).transpose(1, 2)          max_im_h, max_im_w = pixel_values.size(2), pixel_values.size(3)     ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `max_nb_patches_h`

Occurrences: 2

Context: ...ixel_values.size(2), pixel_values.size(3)         max_nb_patches_h, max_nb_patches_w = max_im_h // self.patch_size, ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `max_nb_patches_w`

Occurrences: 2

Context: ...), pixel_values.size(3)         max_nb_patches_h, max_nb_patches_w = max_im_h // self.patch_size, max_im_w // self.p...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ...stantiate bias compatible with shape of x         max_pos = x.size(1)         context_position = torch.aran...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 131072):         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `max_seq_len`

Occurrences: 19

Context: ...     bs, seq_len, _ = hidden_states.shape         max_seq_len = 500  # maximum position for absolute positional...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `memory_position`

Occurrences: 2

Context: ...vice=x.device, dtype=torch.long)[:, None]         memory_position = torch.arange(max_pos, device=x.device, dtype=to...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `merged_audio_embeds`

Occurrences: 4

Context: ...= down_proj(audio_encoder_hidden_states)          merged_audio_embeds = torch.cat(             [audio_embeds[i, : audio...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `merged_img_set_tensor`

Occurrences: 4

Context: ... img_set_tensor.append(img_feature_proj)          merged_img_set_tensor = torch.cat(img_set_tensor, dim=1).squeeze(0)    ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...:                 past_key_values = None          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...on = Phi4MultimodalVisionConfig()     ```"""      model_type = "phi4_multimodal_vision"      def __init__(    ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ithPooling,     CausalLMOutputWithPast, ) from ...modeling_rope_utils import RopeParameters from ...modeling_utils impo...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...on_siglip import SiglipVisionConfig from ..siglip.modeling_siglip import (     SiglipEncoder,     SiglipEncoderLaye...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...modeling_rope_utils import RopeParameters from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `n_patches`

Occurrences: 4

Context: ...m_out = config.vision_config.hidden_size          n_patches = config.vision_config.image_size // config.visio...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `nb_patches_h`

Occurrences: 2

Context: ...k in enumerate(patch_attention_mask):             nb_patches_h = p_attn_mask[:, 0].sum()             nb_patches_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `nb_patches_w`

Occurrences: 2

Context: ...b_patches_h = p_attn_mask[:, 0].sum()             nb_patches_w = p_attn_mask[0].sum()              fractional_co...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `nemo_activation`

Occurrences: 5

Context: ...ttention bias should be symmetric or not.         nemo_activation (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `nemo_conv_channels`

Occurrences: 5

Context: ...vation function in the nemo conv modules.         nemo_conv_channels (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `nemo_final_size`

Occurrences: 2

Context: ...h = math.floor((length - 1) / 2 + 1)         self.nemo_final_size = length   class Phi4MultimodalConfig(Phi3Config)...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `new_bsz`

Occurrences: 2

Context: ...e=(1, max_seq_len), stride=(1, max_seq_len))      new_bsz, _, slen = tensor.shape     tensor = tensor.view(...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ... Phi4MultimodalVisionAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `non_image_position_mask`

Occurrences: 2

Context: ..._config.image_token_id).unsqueeze(-1)             non_image_position_mask = ~image_position_mask          image_embeds = No...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `num_attention_heads`

Occurrences: 21

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `num_blocks`

Occurrences: 5

Context: ...orward) layer in the Transformer encoder.         num_blocks (`int`, *optional*, defaults to 24):             ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `num_buckets`

Occurrences: 4

Context: ...lf.symmetric = config.bias_symmetric         self.num_buckets = self.max_distance         if not config.bias_sy...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `num_hidden_layers`

Occurrences: 10

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 27):             ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `num_img_tokens`

Occurrences: 1

Context: ...1, 0, 1))             n_patches += 1         self.num_img_tokens = (n_patches // 2) ** 2          self.drop = nn.D...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `num_key_value_heads`

Occurrences: 6

Context: ...tention layer in the Transformer decoder.         num_key_value_heads (`int`, *optional*, defaults to 8):             T...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `num_patches_per_side`

Occurrences: 5

Context: ... self.patch_size = config.patch_size         self.num_patches_per_side = config.image_size // self.patch_size          s...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...llable from typing import Optional, Union  import numpy as np import torch import torch.nn.functional as ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...on_heads * self.head_dim, bias=True)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `original_max_position_embeddings`

Occurrences: 6

Context: ...             The id of the padding token.         original_max_position_embeddings (`int`, *optional*, defaults to 4096):           ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=config.hidden_size,             kernel_size=self....

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...fig.hidden_size, config.hidden_size)         self.out_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `output_attentions`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...nit__()         self.config = config         self.output_dim = config.ext_pw_out_channel          self.ext_pw_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ... img_embeds, patch_attention_mask=attention_mask, output_hidden_states=True         )         img_feature = img_processo...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `output_img`

Occurrences: 4

Context: ... dim=1))          img_set_tensor = []         for output_img in output_imgs:             output_img = output_i...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `output_imgs`

Occurrences: 3

Context: ...   image_sizes = image_sizes.view(-1, 2)          output_imgs = []         for idx in range(batch_size):       ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `p_attn_mask`

Occurrences: 4

Context: ...patches_w), fill_value=0)          for batch_idx, p_attn_mask in enumerate(patch_attention_mask):             n...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `pad_mask`

Occurrences: 8

Context: ...udio_length, device=hidden_states.device)         pad_mask = arange_.expand(padding_length.size(0), -1) < pa...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...   The id of the "end-of-sequence" token.         pad_token_id (`int`, *optional*, defaults to 199999):         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `padding_length`

Occurrences: 6

Context: ...ape[1]         feature_lens = mask.sum(1)         padding_length = torch.ceil(feature_lens / self.subsampling_fact...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `partial_rotary_factor`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         partial_rotary_factor (`float`, *optional*, defaults to `1.0`):        ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `past_key_values`

Occurrences: 21

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `past_length`

Occurrences: 2

Context: ...ax_position_embeddings + 1         ):             past_length = cache_position[0]             if past_length <=...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `patch_attention_mask`

Occurrences: 15

Context: ...ef forward(self, pixel_values: torch.FloatTensor, patch_attention_mask: torch.BoolTensor) -> torch.Tensor:         batch...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `patch_embedding`

Occurrences: 4

Context: ...onfig.image_size // self.patch_size          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...       batch_size = pixel_values.size(0)          patch_embeds = self.patch_embedding(pixel_values)         embe...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `patch_feature`

Occurrences: 19

Context: ...sor_output.hidden_states[self.layer_idx]          patch_feature = img_feature         # reshape to 2D tensor     ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `patch_size`

Occurrences: 14

Context: ...     The size (resolution) of each image.         patch_size (`int`, *optional*, defaults to 14):             ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...de**2, config.hidden_size)      def forward(self, pixel_values: torch.FloatTensor, patch_attention_mask: torch.B...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `pooled_output`

Occurrences: 2

Context: ...= self.post_layernorm(last_hidden_state)          pooled_output = self.head(             hidden_state=last_hidden...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,         )   class Phi4MultimodalIm...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `pos_ids`

Occurrences: 2

Context: ...al_coords_w, boundaries, right=True)              pos_ids = (bucket_coords_h[:, None] * self.num_patches_pe...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `position_embedding`

Occurrences: 4

Context: ...ize             )             init.normal_(module.position_embedding.weight, std=1 / np.sqrt(width))         elif isin...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ... )          hidden_states = inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids=pos...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `position_ids`

Occurrences: 20

Context: ...side, 1.0, 1 / self.num_patches_per_side)         position_ids = torch.full((batch_size, max_nb_patches_h * max_...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `positions_tuple`

Occurrences: 4

Context: ...evice)          with torch.no_grad():             positions_tuple = torch.nonzero(input_ids == self.config.vision_c...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Modul...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ... Phi4MultimodalVisionEncoder(config)         self.post_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `pw_conv`

Occurrences: 2

Context: ...groups=config.hidden_size,         )         self.pw_conv = nn.Conv1d(             config.hidden_size * con...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `q_proj`

Occurrences: 6

Context: ...fig.hidden_size, config.hidden_size)         self.q_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `query_states`

Occurrences: 7

Context: ...ger_attention_forward(     module: nn.Module,     query_states: torch.Tensor,     key_states: torch.Tensor,     ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...oConfig):         super().__init__()         self.register_buffer("global_mean", torch.zeros(config.input_size))   ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `relative`

Occurrences: 3

Context: ...faults to 1000):             Max distance for the relative attention bias module.         bias_symmetric (`b...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `relative_attention_bias`

Occurrences: 2

Context: ...e hs_mask based on the unfolded pad mask          relative_attention_bias = self.relative_attention_bias_layer(hidden_state...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `relative_attention_bias_layer`

Occurrences: 2

Context: ...odalAudioNemoConvSubsampling(config)         self.relative_attention_bias_layer = Phi4MultimodalAudioRelativeAttentionBias(config...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `relative_position`

Occurrences: 8

Context: ...vice=x.device, dtype=torch.long)[None, :]         relative_position = memory_position - context_position         # cl...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `reshaped_image_attention_mask`

Occurrences: 3

Context: ...image_attention_mask is not None:                 reshaped_image_attention_mask = (                     image_attention_mask[idx,...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `resid_pdrop`

Occurrences: 4

Context: ...ult to             `num_attention_heads`.         resid_pdrop (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... script ."         >>> inputs = tokenizer(prompt, return_tensors="pt")         >>> # Generate         >>> generate...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `right_window`

Occurrences: 3

Context: ...e_enc_mask(x_len, chunk_start_idx, left_window=0, right_window=0):     """     The function is very important fo...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...         Whether to tie weight embeddings         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ... inputs_embeds         position_embeddings = self.rotary_emb(hidden_states, position_ids=position_ids)        ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `sampling_num`

Occurrences: 2

Context: ...pling_factor = config.time_reduction         self.sampling_num = int(math.log2(self.subsampling_factor))        ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.self_attn = Phi4MultimodalVisionAttention(config)         s...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `seq_len`

Occurrences: 12

Context: ...  self.post_init()      def _streaming_mask(self, seq_len, batch_size, chunk_size, left_chunk):         # C...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `seq_range`

Occurrences: 3

Context: ...to the end, so it becomes [0,18,36,48, x_len]     seq_range = torch.arange(0, x_len).unsqueeze(-1)     idx = ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `seq_range_expand`

Occurrences: 3

Context: ...) & (seq_range >= start_pad)).nonzero()[:, 1]     seq_range_expand = torch.arange(0, x_len).unsqueeze(0).expand(x_le...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `simple_eager_attention_forward`

Occurrences: 3

Context: ...hi4MultimodalVisionMLP(SiglipMLP):     pass   def simple_eager_attention_forward(     module: nn.Module,     query_states: torch.T...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `sliding_window`

Occurrences: 5

Context: ... RoPE embeddings when using long scaling.         sliding_window (`int`, *optional*):             Sliding window a...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `start_pad`

Occurrences: 3

Context: ...rt_idx = torch.Tensor(chunk_start_idx).long()     start_pad = torch.nn.functional.pad(         chunk_start_id...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `streaming_mask`

Occurrences: 4

Context: ...masks = self.embed(hidden_states, masks)          streaming_mask = enc_streaming_mask         if streaming_mask is...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ... >>> configuration = model.config     ```"""      sub_configs = {"audio_config": Phi4MultimodalAudioConfig, "vi...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `sub_img`

Occurrences: 10

Context: ...).reshape(1, -1, self.image_dim_out)              sub_img = img_features[idx, 1:]             sub_img = sub...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `sub_img_feature_extensor`

Occurrences: 5

Context: ...h.zeros([1, 1, self.image_dim_out]))         self.sub_img_feature_extensor = nn.Parameter(torch.zeros([1, 1, 1, self.image_d...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `subsampled_pad_mask`

Occurrences: 2

Context: ...s_mask did not consider extra pad                 subsampled_pad_mask = mask.squeeze(1)  # [bz, subsampled_unmask_seq_l...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `subsampled_unmask_seq_len`

Occurrences: 1

Context: ...    subsampled_pad_mask = mask.squeeze(1)  # [bz, subsampled_unmask_seq_len]                 extra_padded_subsamlped_pad_mask...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `subsampling_factor`

Occurrences: 3

Context: ...oConfig):         super().__init__()         self.subsampling_factor = config.time_reduction         self.sampling_num...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ... "phi4_vision"     input_modalities = "image"     supports_gradient_checkpointing = True      _no_split_modules = ["Phi4MultimodalV...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `target_device`

Occurrences: 5

Context: ...embeddings.patch_embedding.weight.dtype)          target_device = self.img_projection_up.bias.device         targ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `target_dtype`

Occurrences: 4

Context: ...vice = self.img_projection_up.bias.device         target_dtype = self.img_projection_up.bias.dtype          batc...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `temporary_extensor`

Occurrences: 5

Context: ...ize, self.image_dim_out).contiguous()             temporary_extensor = self.sub_img_feature_extensor.repeat(1, base_fe...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...beddings.patch_embedding      @check_model_inputs(tie_last_hidden_states=False)     def forward(         self,         pix...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `tie_word_embeddings`

Occurrences: 4

Context: ... Whether to tie weight embeddings or not.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `time_reduction`

Occurrences: 9

Context: ... function in the point-wise conv modules.         time_reduction (`int`, *optional*, defaults to 8):             T...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `torch`

Occurrences: 122

Context: ...import Optional, Union  import numpy as np import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `torch.nn.functional`

Occurrences: 3

Context: ...al, Union  import numpy as np import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...atures.      Example:      ```python     >>> from transformers import Phi4MultimodalVisionConfig      >>> # Init...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 2

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         aud...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import numpy as np import...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `unfold_tensor`

Occurrences: 3

Context: ...idden_states.device)              hidden_states = unfold_tensor(hidden_states, max_seq_len)             masks_unf...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `up_proj`

Occurrences: 4

Context: ...io_config.audio_token_id, as_tuple=True)          up_proj = self.up_proj_for_speech if audio_projection_mod...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `up_proj_for_speech`

Occurrences: 2

Context: ...el._from_config(config.audio_config)         self.up_proj_for_speech = nn.Linear(             config.audio_config.hidd...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `up_proj_for_vision_speech`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.up_proj_for_vision_speech = nn.Linear(             config.audio_config.hidd...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `up_states`

Occurrences: 8

Context: ...n_states = self.layer_norm(hidden_states)         up_states = self.gate_up_proj(hidden_states)         up_sta...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `use_cache`

Occurrences: 15

Context: ...  The epsilon value used for the RMSNorm.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `useful_height`

Occurrences: 3

Context: ...base_feat_size)                 )                 useful_height = int(reshaped_image_attention_mask[0, :, 0].sum(...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `useful_width`

Occurrences: 2

Context: ...ntion_mask[0, :, 0].sum().item())                 useful_width = int(reshaped_image_attention_mask[0, 0, :].sum(...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `v_proj`

Occurrences: 6

Context: ...fig.hidden_size, config.hidden_size)         self.v_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...: torch.Tensor,     key_states: torch.Tensor,     value_states: torch.Tensor,     attention_mask: Optional[torch...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `vision_config`

Occurrences: 19

Context: ... If `None`, no sliding window is applied.         vision_config (`Phi4MultimodalVisionConfig` or `dict`, *optiona...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `vocab_size`

Occurrences: 13

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 200064):         ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `which`

Occurrences: 4

Context: ...       The index of the layer of the encoder from which to extract image features.      Example:      ```...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `width_ratio`

Occurrences: 6

Context: ...ight_ratio = height // self.crop_size             width_ratio = width // self.crop_size             area_ratio ...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `x_len`

Occurrences: 7

Context: ...guous()     return tensor   def adaptive_enc_mask(x_len, chunk_start_idx, left_window=0, right_window=0):...

[View in documentation](modular_phi4_multimodal.py_docs.md)

### `xs_len`

Occurrences: 1

Context: ...ormer Transducer Streaming mode     Args:         xs_len (int): sequence length         chunk_start_idx (l...

[View in documentation](modular_phi4_multimodal.py_docs.md)

