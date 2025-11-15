# Keywords: modeling_efficientloftr.py

**File**: `src/transformers/models/efficientloftr/modeling_efficientloftr.py`
**Keywords extracted**: 279

---

## Keyword Index

### `ACT2CLS`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2CLS, ACT2FN from ...modeling_layers import GradientCh...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ROPE_INIT_FUNCTIONS from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoModel         >>> import torch         >>> f...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `AutoModel`

Occurrences: 4

Context: ... >>> from transformers import AutoImageProcessor, AutoModel         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `BackboneOutput`

Occurrences: 4

Context: ...heckpointingLayer from ...modeling_outputs import BackboneOutput from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ns under the License. from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ... introduced by the work "RepVGG: Making VGG-style ConvNets Great Again".     """      def __init__(self, con...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRAggregatedAttention`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class EfficientLoFTRAggregatedAttention(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRAggregationLayer`

Occurrences: 2

Context: ...puts = outputs[1:]         return outputs   class EfficientLoFTRAggregationLayer(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class EfficientLoFTRAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRConfig`

Occurrences: 17

Context: ..._inputs from .configuration_efficientloftr import EfficientLoFTRConfig   @dataclass @auto_docstring(     custom_intro=""...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRConvNormLayer`

Occurrences: 3

Context: ...ConvNormLayer with RTDetrV2->EfficientLoFTR class EfficientLoFTRConvNormLayer(nn.Module):     def __init__(self, config, in_cha...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRFineFusionLayer`

Occurrences: 3

Context: ...         )         return residual_states   class EfficientLoFTRFineFusionLayer(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRForKeypointMatching`

Occurrences: 2

Context: ... outputting the matching of them.     """ ) class EfficientLoFTRForKeypointMatching(EfficientLoFTRPreTrainedModel):     """EfficientL...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRLocalFeatureTransformer`

Occurrences: 2

Context: ...        ###          return hidden_states   class EfficientLoFTRLocalFeatureTransformer(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRLocalFeatureTransformerLayer`

Occurrences: 2

Context: ...tput_states          return hidden_states   class EfficientLoFTRLocalFeatureTransformerLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class EfficientLoFTRMLP(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRModel`

Occurrences: 3

Context: ...tting the features of the images.     """ ) class EfficientLoFTRModel(EfficientLoFTRPreTrainedModel):     def __init__(...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTROutConvBlock`

Occurrences: 2

Context: ...s, **kwargs)         return hidden_states   class EfficientLoFTROutConvBlock(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRPreTrainedModel`

Occurrences: 4

Context: ...atures_0, fine_features_1   @auto_docstring class EfficientLoFTRPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRRepVGGBlock`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class EfficientLoFTRRepVGGBlock(GradientCheckpointingLayer):     """     RepVGG a...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRRepVGGStage`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EfficientLoFTRRepVGGStage(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRRotaryEmbedding`

Occurrences: 2

Context: ...aRotaryEmbedding with Llama->EfficientLoFTR class EfficientLoFTRRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `EfficientLoFTRepVGG`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EfficientLoFTRepVGG(nn.Module):     def __init__(self, config: Effici...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `FloatTensor`

Occurrences: 18

Context: ...Output(ModelOutput):     r"""     matches (`torch.FloatTensor` of shape `(batch_size, 2, num_matches)`):       ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...rt ACT2CLS, ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput fr...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `Image`

Occurrences: 6

Context: ...     >>> import torch         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `KeypointMatchingOutput`

Occurrences: 3

Context: ...eypoint matching     information.     """ ) class KeypointMatchingOutput(ModelOutput):     r"""     matches (`torch.FloatT...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...gregation_stride         )         self.norm = nn.LayerNorm(hidden_size)      def forward(         self,     ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->EfficientLoFTR class EfficientLoFTRRo...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...lf, x: torch.Tensor, position_ids: Optional[torch.LongTensor] = None, layer_type=None     ) -> tuple[torch.Ten...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `MatchAnything`

Occurrences: 1

Context: ...tention         # See : https://github.com/zju3dv/MatchAnything/issues/26         hidden_states = hidden_states.r...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...tible_method_lru_cache from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...      super().__init__()         self.blocks = nn.ModuleList([])         for block_idx in range(config.stage_n...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `Optional`

Occurrences: 23

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_efficientloftr.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...]` in order to be consistent with the             PyTorch function :py:func:`torch.nn.functional.grid_sampl...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...BackboneOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `SuperGlue`

Occurrences: 1

Context: ...labels is not None:             raise ValueError("SuperGlue is not trainable, no labels should be provided.")...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `SuperGluePretrainedNetwork`

Occurrences: 4

Context: ...          >>> url = "https://github.com/magicleap/SuperGluePretrainedNetwork/blob/master/assets/phototourism_sample_images/lon...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `SuperPoint`

Occurrences: 1

Context: ...rainedModel.extract_one_channel_pixel_values with SuperPoint->EfficientLoFTR     def extract_one_channel_pixel...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `SuperPointPreTrainedModel`

Occurrences: 1

Context: ...ransformers.models.superpoint.modeling_superpoint.SuperPointPreTrainedModel.extract_one_channel_pixel_values with SuperPoint-...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ...cache from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     to...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `Unpack`

Occurrences: 8

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import compile_compatible_m...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...         if labels is not None:             raise ValueError("EfficientLoFTR is not trainable, no labels shoul...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `__init__`

Occurrences: 30

Context: ... for `register_buffer`      # Ignore copy     def __init__(self, config: EfficientLoFTRConfig, device=None):...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `_coarse_matching`

Occurrences: 2

Context: ...return matching_indices, matching_scores      def _coarse_matching(         self, coarse_features: torch.Tensor, coa...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `_fine_matching`

Occurrences: 2

Context: ..._1], dim=1)          return fine_matches      def _fine_matching(         self,         fine_features_0: torch.Ten...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `_get_first_stage_fine_matching`

Occurrences: 2

Context: ...points, matching_scores, matched_indices      def _get_first_stage_fine_matching(         self,         fine_confidence: torch.Ten...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `_get_matches_from_scores`

Occurrences: 2

Context: ...nLayer(config)          self.post_init()      def _get_matches_from_scores(self, scores: torch.Tensor) -> tuple[torch.Tensor...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `_get_second_stage_fine_matching`

Occurrences: 2

Context: ...1)          return indices, fine_matches      def _get_second_stage_fine_matching(         self,         indices: torch.Tensor,    ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...FTRAttention,     }      @torch.no_grad()     def _init_weights(self, module: nn.Module) -> None:         """Init...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...stage_idx][block_idx]         activation = config.activation_function         self.conv1 = EfficientLoFTRConvNormLayer(...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `aggregated_encoder_hidden_states`

Occurrences: 4

Context: ...regate features         aggregated_hidden_states, aggregated_encoder_hidden_states = self.aggregation(             hidden_states, en...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `aggregated_h`

Occurrences: 2

Context: ...tates, encoder_hidden_states         )         _, aggregated_h, aggregated_w, _ = aggregated_hidden_states.shape...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `aggregated_hidden_states`

Occurrences: 5

Context: ...tates.shape          # Aggregate features         aggregated_hidden_states, aggregated_encoder_hidden_states = self.aggregat...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `aggregated_w`

Occurrences: 2

Context: ..._hidden_states         )         _, aggregated_h, aggregated_w, _ = aggregated_hidden_states.shape          # Mu...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `align_corners`

Occurrences: 3

Context: ...=self.q_aggregation_kernel_size, mode="bilinear", align_corners=False         )         intermediate_states = tor...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 3

Context: ...d from transformers.models.cohere.modeling_cohere.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ..._len, -1, self.head_dim).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `attention_scaling`

Occurrences: 1

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `attn_output`

Occurrences: 18

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...rt (     ModelOutput,     TransformersKwargs,     auto_docstring,     can_return_tuple,     torch_int, ) from ...u...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ... """      config_class = EfficientLoFTRConfig     base_model_prefix = "efficientloftr"     main_input_name = "pixel_v...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `batch_indices`

Occurrences: 6

Context: ... together for all pair         in the batch and a batch_indices tensor is returned to specify which match belong ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...e=1, padding=1, bias=False         )         self.batch_norm = nn.BatchNorm2d(intermediate_size)         self....

[View in documentation](modeling_efficientloftr.py_docs.md)

### `batch_norm_eps`

Occurrences: 1

Context: ...  self.norm = nn.BatchNorm2d(out_channels, config.batch_norm_eps)         self.activation = nn.Identity() if activ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `batch_size`

Occurrences: 77

Context: ... r"""     matches (`torch.FloatTensor` of shape `(batch_size, 2, num_matches)`):         Index of keypoint mat...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `block_idx`

Occurrences: 6

Context: ...lf, config: EfficientLoFTRConfig, stage_idx: int, block_idx: int):         super().__init__()         in_chan...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `border_margin`

Occurrences: 11

Context: ...features)   def mask_border(tensor: torch.Tensor, border_margin: int, value: Union[bool, float, int]) -> torch.Te...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...,     TransformersKwargs,     auto_docstring,     can_return_tuple,     torch_int, ) from ...utils.generic import ch...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...le,     torch_int, ) from ...utils.generic import check_model_inputs from .configuration_efficientloftr import Efficie...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_embed_dim`

Occurrences: 5

Context: ...        residual_features = features[:-1]         coarse_embed_dim, coarse_height, coarse_width = coarse_features.sh...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_features`

Occurrences: 31

Context: ...en_states      def forward(         self,         coarse_features: torch.Tensor,         residual_features: list[to...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_height`

Occurrences: 10

Context: ...ng.         """         batch_size, _, embed_dim, coarse_height, coarse_width = coarse_features.shape          co...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_keypoints`

Occurrences: 2

Context: ...    coarse_scale = height / coarse_height         coarse_keypoints, coarse_matching_scores, coarse_matched_indices =...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_matched_indices`

Occurrences: 4

Context: ...        coarse_keypoints, coarse_matching_scores, coarse_matched_indices = self._coarse_matching(             coarse_featu...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_matched_keypoints`

Occurrences: 7

Context: ...f,         fine_confidence: torch.Tensor,         coarse_matched_keypoints: torch.Tensor,         fine_window_size: int,    ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_matching_border_removal`

Occurrences: 1

Context: ...th1)         mask = mask_border(mask, self.config.coarse_matching_border_removal, False)         mask = mask.reshape(batch_size, h...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_matching_scores`

Occurrences: 3

Context: ... height / coarse_height         coarse_keypoints, coarse_matching_scores, coarse_matched_indices = self._coarse_matching( ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_matching_skip_softmax`

Occurrences: 1

Context: ...arse_matching_temperature          if self.config.coarse_matching_skip_softmax:             confidence = similarity         else...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_matching_temperature`

Occurrences: 1

Context: ...-2)         similarity = similarity / self.config.coarse_matching_temperature          if self.config.coarse_matching_skip_soft...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_matching_threshold`

Occurrences: 1

Context: ... Thresholding         mask = scores > self.config.coarse_matching_threshold          # 2. Border removal         mask = mask....

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_scale`

Occurrences: 6

Context: ...ing(         self, coarse_features: torch.Tensor, coarse_scale: float     ) -> tuple[torch.Tensor, torch.Tensor,...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `coarse_width`

Occurrences: 7

Context: ...         batch_size, _, embed_dim, coarse_height, coarse_width = coarse_features.shape          coarse_features ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `compile_compatible_method_lru_cache`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import compile_compatible_method_lru_cache from ...utils import (     ModelOutput,     Trans...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `compute_embeddings`

Occurrences: 2

Context: ...mpile_compatible_method_lru_cache(maxsize=32) def compute_embeddings(inv_freq: torch.Tensor, embed_height: int, embed_...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...g and loading pretrained     models.     """      config_class = EfficientLoFTRConfig     base_model_prefix = "e...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `configuration_efficientloftr`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_efficientloftr import EfficientLoFTRConfig   @dataclass @auto_do...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `create_meshgrid`

Occurrences: 6

Context: ...-border_margin:] = value      return tensor   def create_meshgrid(     height: Union[int, torch.Tensor],     width:...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `cross_attention`

Occurrences: 3

Context: ...gregatedAttention(config, layer_idx)         self.cross_attention = EfficientLoFTRAggregatedAttention(config, layer...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...ates).view(batch_size, seq_len, -1, dim)          current_states = encoder_hidden_states if encoder_hidden_states ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...ientLoFTRConfig   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of keypoint matchi...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...) // self.config.q_aggregation_stride + 1         device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...ied from transformers.models.llama.modeling_llama.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `efficient_loftr`

Occurrences: 4

Context: ...AutoImageProcessor.from_pretrained("zju-community/efficient_loftr")         >>> model = AutoModel.from_pretrained("...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `embed_dim`

Occurrences: 20

Context: ...args],     ) -> torch.Tensor:         batch_size, embed_dim, _, _ = hidden_states.shape          # Aggregate ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `embed_height`

Occurrences: 6

Context: ...2) def compute_embeddings(inv_freq: torch.Tensor, embed_height: int, embed_width: int, hidden_size: int) -> torc...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `embed_width`

Occurrences: 6

Context: ...ddings(inv_freq: torch.Tensor, embed_height: int, embed_width: int, hidden_size: int) -> torch.Tensor:     i_in...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `encoder_hidden_states`

Occurrences: 10

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `expected_x`

Occurrences: 2

Context: ...rch.sum(pos_y * input_flat, -1, keepdim=True)     expected_x = torch.sum(pos_x * input_flat, -1, keepdim=True)...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `expected_y`

Occurrences: 2

Context: ...# Compute the expectation of the coordinates.     expected_y = torch.sum(pos_y * input_flat, -1, keepdim=True)...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `extract_one_channel_pixel_values`

Occurrences: 3

Context: ...int.modeling_superpoint.SuperPointPreTrainedModel.extract_one_channel_pixel_values with SuperPoint->EfficientLoFTR     def extract_o...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `feats_height`

Occurrences: 2

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         feats_height, feats_width = x.shape[-2:]         embed_height ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `feats_width`

Occurrences: 2

Context: ...orch.Tensor, torch.Tensor]:         feats_height, feats_width = x.shape[-2:]         embed_height = (feats_heig...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `feature_maps`

Occurrences: 2

Context: ...residual_features)          return BackboneOutput(feature_maps=features)   def mask_border(tensor: torch.Tensor,...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_confidence`

Occurrences: 29

Context: ..._first_stage_fine_matching(         self,         fine_confidence: torch.Tensor,         coarse_matched_keypoints: ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_coordinates`

Occurrences: 3

Context: ...and coarse features          Returns:             fine_coordinates (`torch.Tensor` of shape `(2, num_matches, 2)`): ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_coordinates_normalized`

Occurrences: 2

Context: ....reshape(batch_size, num_keypoints, 3, 3)         fine_coordinates_normalized = spatial_expectation2d(heatmap, True)[0]        ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_embed_dim`

Occurrences: 5

Context: ...id(coarse_features, residual_features)         _, fine_embed_dim, fine_height, fine_width = fine_features.shape   ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_features`

Occurrences: 6

Context: ...s))          # 1. Fine feature extraction         fine_features = self.forward_pyramid(coarse_features, residual_...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_fusion_dims`

Occurrences: 7

Context: ...ne_kernel_size = config.fine_kernel_size          fine_fusion_dims = config.fine_fusion_dims         self.out_conv =...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_height`

Occurrences: 5

Context: ...es, residual_features)         _, fine_embed_dim, fine_height, fine_width = fine_features.shape          fine_f...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_hidden_size`

Occurrences: 1

Context: ...first part used for the first stage are the first fine_hidden_size - config.fine_matching_slicedim (64 - 8          ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_indices`

Occurrences: 2

Context: ..._window_size, fine_window_size         )          fine_indices, fine_matches = self._get_first_stage_fine_matchi...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_kernel_size`

Occurrences: 24

Context: ...Config):         super().__init__()          self.fine_kernel_size = config.fine_kernel_size          fine_fusion_di...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_matches`

Occurrences: 12

Context: ...coordinate matched in the fine window             fine_matches (`torch.Tensor` of shape `(2, num_matches, 2)`): ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_matching_regress_temperature`

Occurrences: 1

Context: ...oftmax(             fine_confidence / self.config.fine_matching_regress_temperature, dim=-1         )          heatmap = fine_confide...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_matching_slice_dim`

Occurrences: 5

Context: ...e, fine_embed_dim = fine_features_0.shape         fine_matching_slice_dim = self.config.fine_matching_slice_dim          fi...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_matching_slicedim`

Occurrences: 2

Context: ...rst stage are the first fine_hidden_size - config.fine_matching_slicedim (64 - 8          = 56 by default) features.      ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_scale`

Occurrences: 13

Context: ...ch.Tensor,         fine_window_size: int,         fine_scale: float,     ) -> tuple[torch.Tensor, torch.Tensor...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_width`

Occurrences: 2

Context: ...features)         _, fine_embed_dim, fine_height, fine_width = fine_features.shape          fine_features = fi...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `fine_window_size`

Occurrences: 24

Context: ...  coarse_matched_keypoints: torch.Tensor,         fine_window_size: int,         fine_scale: float,     ) -> tuple[t...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `first_stage_fine_confidence`

Occurrences: 2

Context: ...idence = fine_confidence[..., 1:-1, 1:-1]         first_stage_fine_confidence = fine_confidence.reshape(             batch_size...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `forward`

Occurrences: 15

Context: ...r      # Ignore copy     @torch.no_grad()     def forward(         self, x: torch.Tensor, position_ids: Opt...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `forward_pyramid`

Occurrences: 2

Context: ...   self.out_conv_layers.append(out_conv)      def forward_pyramid(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `from`

Occurrences: 35

Context: ... permissions and # limitations under the License. from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...age2]          >>> processor = AutoImageProcessor.from_pretrained("zju-community/efficient_loftr")         >>> mode...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `grid_sample`

Occurrences: 2

Context: ...ytorch     function :py:func:`torch.nn.functional.grid_sample`.      Args:         height (`int`):             ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `head_dim`

Occurrences: 21

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `hidden_size`

Occurrences: 25

Context: ...orch.Tensor, embed_height: int, embed_width: int, hidden_size: int) -> torch.Tensor:     i_indices = torch.ones...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `hidden_state`

Occurrences: 8

Context: ...else ACT2CLS[activation]()      def forward(self, hidden_state):         hidden_state = self.conv(hidden_state) ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `hidden_states`

Occurrences: 80

Context: ...ates of predicted keypoints in a given image.     hidden_states (`tuple[torch.FloatTensor, ...]`, *optional*):   ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `i_indices`

Occurrences: 4

Context: ...idth: int, hidden_size: int) -> torch.Tensor:     i_indices = torch.ones(embed_height, embed_width, dtype=inv...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `identity_out`

Occurrences: 3

Context: ...        if self.identity is not None:             identity_out = self.identity(hidden_states)         else:     ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `image`

Occurrences: 39

Context: ...r     of keypoints is not fixed and can vary from image to image, which makes batching non-trivial. In th...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `image_height`

Occurrences: 1

Context: ...nfidence between each coarse element (by default (image_height / 8)         * (image_width / 8 elements)) from t...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `image_width`

Occurrences: 1

Context: ...element (by default (image_height / 8)         * (image_width / 8 elements)) from the first image to the second...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `in_channels`

Occurrences: 7

Context: ...mLayer(nn.Module):     def __init__(self, config, in_channels, out_channels, kernel_size, stride, padding=None,...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2CLS, ACT2F...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `input_flat`

Occurrences: 3

Context: ...ape(-1)     pos_y = grid[..., 1].reshape(-1)      input_flat = input.view(batch_size, embed_dim, -1)      # Co...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ntloftr"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ..._size, seq_len, dim = hidden_states.shape         input_shape = hidden_states.shape[:-1]          query_states ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...         hidden_size = config.hidden_size         intermediate_size = config.intermediate_size         self.fc1 = nn....

[View in documentation](modeling_efficientloftr.py_docs.md)

### `intermediate_states`

Occurrences: 4

Context: ..."bilinear", align_corners=False         )         intermediate_states = torch.cat([hidden_states, attn_output], dim=1) ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `inv_freq`

Occurrences: 17

Context: ...thod_lru_cache(maxsize=32) def compute_embeddings(inv_freq: torch.Tensor, embed_height: int, embed_width: in...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = False          self.q_proj = nn.Linear(        ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `is_cross_attention`

Occurrences: 2

Context: ...or]:         query_states = hidden_states         is_cross_attention = encoder_hidden_states is not None         kv_st...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `j_indices`

Occurrences: 4

Context: ...dtype=inv_freq.dtype, device=inv_freq.device)     j_indices = torch.ones(embed_height, embed_width, dtype=inv...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `kernel_size`

Occurrences: 15

Context: ...__init__(self, config, in_channels, out_channels, kernel_size, stride, padding=None, activation=None):         ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `kornia`

Occurrences: 6

Context: ... None, ) -> torch.Tensor:     """     Copied from kornia library : kornia/kornia/utils/grid.py:26      Gen...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `kv_aggregation`

Occurrences: 2

Context: ...       groups=hidden_size,         )         self.kv_aggregation = torch.nn.MaxPool2d(             kernel_size=con...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `kv_aggregation_kernel_size`

Occurrences: 1

Context: ...orch.nn.MaxPool2d(             kernel_size=config.kv_aggregation_kernel_size, stride=config.kv_aggregation_stride         )   ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `kv_aggregation_stride`

Occurrences: 1

Context: ...=config.kv_aggregation_kernel_size, stride=config.kv_aggregation_stride         )         self.norm = nn.LayerNorm(hidden...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `kv_states`

Occurrences: 6

Context: ...ntion = encoder_hidden_states is not None         kv_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ... def __init__(self, config: EfficientLoFTRConfig, layer_idx: int):         super().__init__()         self.co...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...diate_size, hidden_size, bias=False)         self.layer_norm = nn.LayerNorm(hidden_size)      def forward(self...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ... position_ids: Optional[torch.LongTensor] = None, layer_type=None     ) -> tuple[torch.Tensor, torch.Tensor]: ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `local_feature_transformer`

Occurrences: 2

Context: ...ckbone = EfficientLoFTRepVGG(config)         self.local_feature_transformer = EfficientLoFTRLocalFeatureTransformer(config)  ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig     base_model_prefix = "efficientloftr"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `mask_border`

Occurrences: 2

Context: ...eturn BackboneOutput(feature_maps=features)   def mask_border(tensor: torch.Tensor, border_margin: int, value: ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `masked_scores`

Occurrences: 3

Context: ... max_1)          # 4. Fine coarse matches         masked_scores = scores * mask         matching_scores_0, max_in...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `matched_indices`

Occurrences: 6

Context: ...Scores of keypoints          Returns:             matched_indices (`torch.Tensor` of shape `(2, num_matches)`):    ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `matches_indices`

Occurrences: 3

Context: ...ces_1_j = indices_1 % fine_kernel_size          # matches_indices, indices_0, indices_1_i, indices_1_j of shape (nu...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `matching_indices`

Occurrences: 4

Context: ..._1, max_indices_1 = masked_scores.max(2)          matching_indices = torch.cat([max_indices_0, max_indices_1]).resha...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `matching_keypoints`

Occurrences: 6

Context: ...        fine_scale = height / fine_height         matching_keypoints = self._fine_matching(fine_features_0, fine_featu...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `matching_scores`

Occurrences: 11

Context: ...dicate which values in the keypoints, matches and matching_scores tensors are keypoint matching     information.   ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `mlp_activation_function`

Occurrences: 2

Context: ...as=False)         self.activation = ACT2FN[config.mlp_activation_function]         self.fc2 = nn.Linear(intermediate_size, ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `model_outputs`

Occurrences: 4

Context: ...# 1. Extract coarse and residual features         model_outputs: BackboneOutput = self.efficientloftr(pixel_value...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `modeling_cohere`

Occurrences: 3

Context: ...states   # Copied from transformers.models.cohere.modeling_cohere.rotate_half def rotate_half(x):     # Split and r...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...rom ...activations import ACT2CLS, ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `modeling_llama`

Occurrences: 2

Context: ...urn emb   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->EfficientLoFTR c...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput from ...modeling_rope_utils...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ......modeling_outputs import BackboneOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS from ...modeling_utils...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `modeling_superpoint`

Occurrences: 1

Context: ...     # Copied from transformers.models.superpoint.modeling_superpoint.SuperPointPreTrainedModel.extract_one_channel_pix...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_rope_utils import ROPE_INIT_FUNCTIONS from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...eat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...q, attention_factor      # Ignore copy     @torch.no_grad()     def forward(         self, x: torch.Tensor,...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `normalized_coordinates`

Occurrences: 10

Context: ...Tensor],     width: Union[int, torch.Tensor],     normalized_coordinates: bool = False,     device: Optional[torch.device]...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `num_attention_layers`

Occurrences: 1

Context: ...ayer_idx=i)                 for i in range(config.num_attention_layers)             ]         )      def forward(       ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...e output of each stage) of shape `(batch_size, 2, num_channels,         num_keypoints)`, returned when `output_h...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...r` (one for each layer) of shape `(batch_size, 2, num_heads, num_keypoints,         num_keypoints)`, returned...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `num_keypoints`

Occurrences: 18

Context: ...oints (`torch.FloatTensor` of shape `(batch_size, num_keypoints, 2)`):         Absolute (x, y) coordinates of pre...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `num_matches`

Occurrences: 19

Context: ...es (`torch.FloatTensor` of shape `(batch_size, 2, num_matches)`):         Index of keypoint matched in the othe...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     # Ignore copy  ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `out_channels`

Occurrences: 7

Context: ...ule):     def __init__(self, config, in_channels, out_channels, kernel_size, stride, padding=None, activation=No...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `out_conv`

Occurrences: 4

Context: ...usion_dims = config.fine_fusion_dims         self.out_conv = nn.Conv2d(             fine_fusion_dims[0], fin...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `out_conv_layers`

Occurrences: 3

Context: ...e=1, padding=0, bias=False         )         self.out_conv_layers = nn.ModuleList()         for i in range(1, len(f...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...eypoints,         num_keypoints)`, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...channels,         num_keypoints)`, returned when `output_hidden_states=True` is passed or when         `config.output_hi...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `output_states`

Occurrences: 4

Context: ...= intermediate_states.permute(0, 2, 3, 1)         output_states = self.mlp(intermediate_states)         output_st...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `partial_rotary_factor`

Occurrences: 3

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `phototourism_sample_images`

Occurrences: 4

Context: ...eap/SuperGluePretrainedNetwork/blob/master/assets/phototourism_sample_images/london_bridge_78916675_4568141288.jpg?raw=true"  ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `pixel_values`

Occurrences: 18

Context: ..._prefix = "efficientloftr"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `pos_x`

Occurrences: 2

Context: ...nput.device)     grid = grid.to(input.dtype)      pos_x = grid[..., 0].reshape(-1)     pos_y = grid[..., ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `pos_y`

Occurrences: 2

Context: ....dtype)      pos_x = grid[..., 0].reshape(-1)     pos_y = grid[..., 1].reshape(-1)      input_flat = inpu...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `position_embeddings`

Occurrences: 15

Context: ...en_states: Optional[torch.Tensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...)     def forward(         self, x: torch.Tensor, position_ids: Optional[torch.LongTensor] = None, layer_type=No...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...LoFTRRotaryEmbedding(config=config)          self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import compil...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import compile_compatible_method_lru_cache from ....

[View in documentation](modeling_efficientloftr.py_docs.md)

### `q_aggregation`

Occurrences: 2

Context: ...   hidden_size = config.hidden_size          self.q_aggregation = nn.Conv2d(             hidden_size,            ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `q_aggregation_kernel_size`

Occurrences: 6

Context: ...       embed_height = (feats_height - self.config.q_aggregation_kernel_size) // self.config.q_aggregation_stride + 1         ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `q_aggregation_stride`

Occurrences: 3

Context: ....config.q_aggregation_kernel_size) // self.config.q_aggregation_stride + 1         embed_width = (feats_width - self.con...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...pout         self.is_causal = False          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `query_states`

Occurrences: 12

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         query_states = hidden_states         is_cross_attention = enco...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `refinement_layer`

Occurrences: 2

Context: ...tloftr = EfficientLoFTRModel(config)         self.refinement_layer = EfficientLoFTRFineFusionLayer(config)          ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      # Ignore copy     def __init__(self, config...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...()             cos = emb.cos()          sin = sin.repeat_interleave(2, dim=-1)         cos = cos.repeat_interleave(2,...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `repeat_kv`

Occurrences: 4

Context: ...d from transformers.models.cohere.modeling_cohere.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `requests`

Occurrences: 6

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "https://github.com/magicleap/...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `residual_features`

Occurrences: 8

Context: ...f,         coarse_features: torch.Tensor,         residual_features: list[torch.Tensor] | tuple[torch.Tensor],     ) ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `residual_states`

Occurrences: 18

Context: ...   def forward(self, hidden_states: torch.Tensor, residual_states: torch.Tensor) -> torch.Tensor:         residual_...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...rad():         >>>     inputs = processor(images, return_tensors="pt")         >>>     outputs = model(**inputs)  ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...t__()          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `rot_x`

Occurrences: 2

Context: ...a.     x1 = x[..., ::2]     x2 = x[..., 1::2]     rot_x = torch.stack([-x2, x1], dim=-1).flatten(-2)     ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...LoFTRLocalFeatureTransformer(config)         self.rotary_emb = EfficientLoFTRRotaryEmbedding(config=config)   ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `rotate_half`

Occurrences: 4

Context: ...d from transformers.models.cohere.modeling_cohere.rotate_half def rotate_half(x):     # Split and rotate. Note ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `scale_factor`

Occurrences: 3

Context: ....functional.interpolate(             attn_output, scale_factor=self.q_aggregation_kernel_size, mode="bilinear", ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `second_stage_fine_confidence`

Occurrences: 2

Context: ...   # Compute second stage fine confidence         second_stage_fine_confidence = fine_features_0 @ fine_features_1.transpose(-1,...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ...x: int):         super().__init__()          self.self_attention = EfficientLoFTRAggregatedAttention(config, layer...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `seq_len`

Occurrences: 18

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `spatial_expectation2d`

Occurrences: 3

Context: ...rmute(1, 0, 2).unsqueeze(0)     return grid   def spatial_expectation2d(input: torch.Tensor, normalized_coordinates: bool...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `stage_block_in_channels`

Occurrences: 1

Context: ...  super().__init__()         in_channels = config.stage_block_in_channels[stage_idx][block_idx]         out_channels = conf...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `stage_block_out_channels`

Occurrences: 1

Context: ...age_idx][block_idx]         out_channels = config.stage_block_out_channels[stage_idx][block_idx]         stride = config.sta...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `stage_block_stride`

Occurrences: 1

Context: ...els[stage_idx][block_idx]         stride = config.stage_block_stride[stage_idx][block_idx]         activation = config...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `stage_idx`

Occurrences: 9

Context: ... def __init__(self, config: EfficientLoFTRConfig, stage_idx: int, block_idx: int):         super().__init__()...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `stage_num_blocks`

Occurrences: 1

Context: ...uleList([])         for block_idx in range(config.stage_num_blocks[stage_idx]):             self.blocks.append(     ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `stage_stride`

Occurrences: 1

Context: ...st([])          for stage_idx in range(len(config.stage_stride)):             stage = EfficientLoFTRRepVGGStage(...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `torch`

Occurrences: 201

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `torch_int`

Occurrences: 5

Context: ...gs,     auto_docstring,     can_return_tuple,     torch_int, ) from ...utils.generic import check_model_input...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...ndices * inv_freq      return emb   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `transformers.models.cohere.modeling_cohere.apply_rotary_pos_emb`

Occurrences: 1

Context: ...=-1).flatten(-2)     return rot_x   # Copied from transformers.models.cohere.modeling_cohere.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `transformers.models.cohere.modeling_cohere.repeat_kv`

Occurrences: 1

Context: ...e=dtype), k_embed.to(dtype=dtype)   # Copied from transformers.models.cohere.modeling_cohere.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `transformers.models.cohere.modeling_cohere.rotate_half`

Occurrences: 1

Context: ...den_states, encoder_hidden_states   # Copied from transformers.models.cohere.modeling_cohere.rotate_half def rotate_half(x):     # Split and rotate. Note ...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ndices * inv_freq      return emb   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->EfficientLoFTR class EfficientLoFTRRo...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `transformers.models.llama.modeling_llama.eager_attention_forward`

Occurrences: 1

Context: ...ue_heads * n_rep, slen, head_dim)   # Copied from transformers.models.llama.modeling_llama.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `transformers.models.rt_detr_v2.modeling_rt_detr_v2.RTDetrV2ConvNormLayer`

Occurrences: 1

Context: ...x.dtype)          return cos, sin   # Copied from transformers.models.rt_detr_v2.modeling_rt_detr_v2.RTDetrV2ConvNormLayer with RTDetrV2->EfficientLoFTR class EfficientLoFT...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `transformers.models.superpoint.modeling_superpoint.SuperPointPreTrainedModel.extract_one_channel_pixel_values`

Occurrences: 1

Context: ...     init.ones_(module.weight)      # Copied from transformers.models.superpoint.modeling_superpoint.SuperPointPreTrainedModel.extract_one_channel_pixel_values with SuperPoint->EfficientLoFTR     def extract_o...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `unsqueeze_dim`

Occurrences: 8

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_efficientloftr.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_efficientloftr.py_docs.md)

