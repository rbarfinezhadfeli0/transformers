# Keywords: modeling_edgetam.py

**File**: `src/transformers/models/edgetam/modeling_edgetam.py`
**Keywords extracted**: 319

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_edgetam.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_edgetam.py_docs.md)

### `AutoModel`

Occurrences: 5

Context: ...rt ModelOutput, auto_docstring from ..auto import AutoModel from .configuration_edgetam import (     EdgeTamC...

[View in documentation](modeling_edgetam.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...s         >>> from transformers import AutoModel, AutoProcessor          >>> model = AutoModel.from_pretrained("d...

[View in documentation](modeling_edgetam.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...ons import ACT2FN from ...modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_edgetam.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_edgetam.py_docs.md)

### `DetrSinePositionEmbedding`

Occurrences: 1

Context: ...riginal implementation, also practically equal to DetrSinePositionEmbedding class EdgeTamSinePositionEmbedding(nn.Module):   ...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTAM`

Occurrences: 1

Context: ...g(     custom_intro="""     The vision model from EdgeTAM without any head or projection on top.     """ ) ...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTam`

Occurrences: 1

Context: ... @auto_docstring(custom_intro="Base class for the EdgeTam model's output.") class EdgeTamImageSegmentationO...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamAttention`

Occurrences: 5

Context: ...s()      return attn_output, attn_weights   class EdgeTamAttention(nn.Module):     """     EDGETAM's attention layer...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamConfig`

Occurrences: 3

Context: ...utoModel from .configuration_edgetam import (     EdgeTamConfig,     EdgeTamMaskDecoderConfig,     EdgeTamPromptE...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamFeedForward`

Occurrences: 5

Context: ...LayerNorm(config.hidden_size)          self.mlp = EdgeTamFeedForward(             config.hidden_size, config.mlp_dim, ...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamImageSegmentationOutput`

Occurrences: 3

Context: ...ase class for the EdgeTam model's output.") class EdgeTamImageSegmentationOutput(ModelOutput):     r"""     iou_scores (`torch.Flo...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamLayerNorm`

Occurrences: 4

Context: ...ling_timm_wrapper import TimmWrapperModel   class EdgeTamLayerNorm(nn.LayerNorm):     r"""LayerNorm that supports tw...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamMaskDecoder`

Occurrences: 2

Context: ...ttn(queries)         return queries, keys   class EdgeTamMaskDecoder(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamMaskDecoderConfig`

Occurrences: 5

Context: ...iguration_edgetam import (     EdgeTamConfig,     EdgeTamMaskDecoderConfig,     EdgeTamPromptEncoderConfig,     EdgeTamVisio...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamMaskEmbedding`

Occurrences: 2

Context: ...inates), torch.cos(coordinates)], dim=-1)   class EdgeTamMaskEmbedding(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamModel`

Occurrences: 3

Context: ...nit_weights(module)         if isinstance(module, EdgeTamModel):             if module.no_memory_embedding is no...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamPositionalEmbedding`

Occurrences: 3

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class EdgeTamPositionalEmbedding(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class EdgeTamPreTrainedModel(PreTrainedModel):     config_class = EdgeTamConfi...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamPromptEncoder`

Occurrences: 2

Context: ...n_states)         return dense_embeddings   class EdgeTamPromptEncoder(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamPromptEncoderConfig`

Occurrences: 4

Context: ... EdgeTamConfig,     EdgeTamMaskDecoderConfig,     EdgeTamPromptEncoderConfig,     EdgeTamVisionConfig, )   # fix this in modul...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamSinePositionEmbedding`

Occurrences: 2

Context: ...ctically equal to DetrSinePositionEmbedding class EdgeTamSinePositionEmbedding(nn.Module):     """     This is a more standard v...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamTwoWayAttentionBlock`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class EdgeTamTwoWayAttentionBlock(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamTwoWayTransformer`

Occurrences: 2

Context: ...eturn sparse_embeddings, dense_embeddings   class EdgeTamTwoWayTransformer(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamVisionConfig`

Occurrences: 4

Context: ...ecoderConfig,     EdgeTamPromptEncoderConfig,     EdgeTamVisionConfig, )   # fix this in modular if True:     from tran...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamVisionEncoderOutput`

Occurrences: 4

Context: ...e class for the vision encoder's outputs.") class EdgeTamVisionEncoderOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamVisionModel`

Occurrences: 2

Context: ...ut any head or projection on top.     """ ) class EdgeTamVisionModel(EdgeTamPreTrainedModel):     config_class = EdgeT...

[View in documentation](modeling_edgetam.py_docs.md)

### `EdgeTamVisionNeck`

Occurrences: 2

Context: ...3).permute(0, 3, 1, 2)         return pos   class EdgeTamVisionNeck(nn.Module):     def __init__(self, config: EdgeTa...

[View in documentation](modeling_edgetam.py_docs.md)

### `FloatTensor`

Occurrences: 57

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, height, width, hidden_siz...

[View in documentation](modeling_edgetam.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2025 The Meta AI Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_edgetam.py_docs.md)

### `Image`

Occurrences: 3

Context: ...hannels, window_size, window_size)`):             Image embeddings, this is used by the mask decoder to g...

[View in documentation](modeling_edgetam.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...port TimmWrapperModel   class EdgeTamLayerNorm(nn.LayerNorm):     r"""LayerNorm that supports two data format...

[View in documentation](modeling_edgetam.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...sor] = None,         input_labels: Optional[torch.LongTensor] = None,         input_boxes: Optional[torch.Floa...

[View in documentation](modeling_edgetam.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ..._compatible_method_lru_cache from ...utils import ModelOutput, auto_docstring from ..auto import AutoModel from...

[View in documentation](modeling_edgetam.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...(hidden_dim, output_dim)         self.layers = nn.ModuleList([nn.Linear(hidden_dim, hidden_dim) for _ in range...

[View in documentation](modeling_edgetam.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...nnels_last", "channels_first"]:             raise NotImplementedError(f"Unsupported data format: {data_format}")       ...

[View in documentation](modeling_edgetam.py_docs.md)

### `Optional`

Occurrences: 41

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modeling_edgetam.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...rt Tensor  from transformers.utils.generic import OutputRecorder, TransformersKwargs, check_model_inputs  from ......

[View in documentation](modeling_edgetam.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_edgetam.py_docs.md)

### `Tensor`

Occurrences: 68

Context: ...import torch.nn.functional as F from torch import Tensor  from transformers.utils.generic import OutputRec...

[View in documentation](modeling_edgetam.py_docs.md)

### `TimmWrapperModel`

Occurrences: 3

Context: ....models.timm_wrapper.modeling_timm_wrapper import TimmWrapperModel   class EdgeTamLayerNorm(nn.LayerNorm):     r"""L...

[View in documentation](modeling_edgetam.py_docs.md)

### `TransformersKwargs`

Occurrences: 9

Context: ...transformers.utils.generic import OutputRecorder, TransformersKwargs, check_model_inputs  from ... import initializati...

[View in documentation](modeling_edgetam.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import compile_compatible_m...

[View in documentation](modeling_edgetam.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...ot None and normalize is False:             raise ValueError("normalize should be True if scale is passed")   ...

[View in documentation](modeling_edgetam.py_docs.md)

### `__init__`

Occurrences: 26

Context: ..._size, channels, height, width).     """      def __init__(self, normalized_shape, *, eps=1e-6, data_format=...

[View in documentation](modeling_edgetam.py_docs.md)

### `_dynamic_multimask_via_stability`

Occurrences: 2

Context: ... = slice(0, 1)             masks, iou_pred = self._dynamic_multimask_via_stability(masks, iou_pred)         else:             mask_s...

[View in documentation](modeling_edgetam.py_docs.md)

### `_embed_boxes`

Occurrences: 2

Context: ...eeze(-1)          return point_embedding      def _embed_boxes(self, boxes: torch.Tensor) -> torch.Tensor:      ...

[View in documentation](modeling_edgetam.py_docs.md)

### `_embed_points`

Occurrences: 2

Context: ...ed = nn.Embedding(1, config.hidden_size)      def _embed_points(self, points: torch.Tensor, labels: torch.Tensor,...

[View in documentation](modeling_edgetam.py_docs.md)

### `_get_stability_scores`

Occurrences: 2

Context: ...red, sam_tokens_out, object_score_logits      def _get_stability_scores(self, mask_logits):         """         Compute s...

[View in documentation](modeling_edgetam.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_edgetam.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...              mode="nearest",                     align_corners=None,                     antialias=False,       ...

[View in documentation](modeling_edgetam.py_docs.md)

### `all_iou_scores`

Occurrences: 3

Context: ...ic_multimask_via_stability(self, all_mask_logits, all_iou_scores):         """         When outputting a single ma...

[View in documentation](modeling_edgetam.py_docs.md)

### `all_mask_logits`

Occurrences: 3

Context: ...s      def _dynamic_multimask_via_stability(self, all_mask_logits, all_iou_scores):         """         When output...

[View in documentation](modeling_edgetam.py_docs.md)

### `area_i`

Occurrences: 2

Context: ... = self.dynamic_multimask_stability_delta         area_i = torch.sum(mask_logits > stability_delta, dim=-1...

[View in documentation](modeling_edgetam.py_docs.md)

### `area_u`

Occurrences: 3

Context: ...logits > stability_delta, dim=-1).float()         area_u = torch.sum(mask_logits > -stability_delta, dim=-...

[View in documentation](modeling_edgetam.py_docs.md)

### `attention_downsample_rate`

Occurrences: 2

Context: ...per().__init__()         downsample_rate = config.attention_downsample_rate if downsample_rate is None else downsample_rate  ...

[View in documentation](modeling_edgetam.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...(value).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_edgetam.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_edgetam.py_docs.md)

### `attention_similarity`

Occurrences: 16

Context: ...orch.Tensor,         value: torch.Tensor,         attention_similarity: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_edgetam.py_docs.md)

### `attn_out`

Occurrences: 9

Context: ...ery = queries + query_point_embedding             attn_out, _ = self.self_attn(query=query, key=query, value...

[View in documentation](modeling_edgetam.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_edgetam.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_edgetam.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...ethod_lru_cache from ...utils import ModelOutput, auto_docstring from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_edgetam.py_docs.md)

### `backbone_channel_list`

Occurrences: 1

Context: ...nn.ModuleList()         for in_channels in config.backbone_channel_list:             self.convs.append(                 n...

[View in documentation](modeling_edgetam.py_docs.md)

### `backbone_config`

Occurrences: 1

Context: ...     self.backbone = AutoModel.from_config(config.backbone_config)          self.neck = EdgeTamVisionNeck(config)  ...

[View in documentation](modeling_edgetam.py_docs.md)

### `backbone_feature_sizes`

Occurrences: 4

Context: ...fig.vision_config.num_feature_levels         self.backbone_feature_sizes = config.vision_config.backbone_feature_sizes    ...

[View in documentation](modeling_edgetam.py_docs.md)

### `backbone_output`

Occurrences: 2

Context: ...ues")          # Forward through backbone         backbone_output = self.backbone(pixel_values)         intermediat...

[View in documentation](modeling_edgetam.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ainedModel):     config_class = EdgeTamConfig     base_model_prefix = "edgetam"     main_input_name = "pixel_values" ...

[View in documentation](modeling_edgetam.py_docs.md)

### `batch_size`

Occurrences: 47

Context: .... channels_last corresponds to inputs with shape (batch_size, height,     width, channels) while channels_firs...

[View in documentation](modeling_edgetam.py_docs.md)

### `best_multimask_iou_scores`

Occurrences: 2

Context: ..._scores_inds_expanded)  # [B, P, 1, H, W]         best_multimask_iou_scores = torch.gather(multimask_iou_scores, 2, best_scor...

[View in documentation](modeling_edgetam.py_docs.md)

### `best_multimask_logits`

Occurrences: 2

Context: ...(-2), multimask_logits.size(-1)         )         best_multimask_logits = torch.gather(multimask_logits, 2, best_scores_i...

[View in documentation](modeling_edgetam.py_docs.md)

### `best_scores_inds`

Occurrences: 3

Context: ...ask_iou_scores = all_iou_scores[:, :, 1:]         best_scores_inds = torch.argmax(multimask_iou_scores, dim=-1)  # [...

[View in documentation](modeling_edgetam.py_docs.md)

### `best_scores_inds_expanded`

Occurrences: 4

Context: ...x(multimask_iou_scores, dim=-1)  # [B, P]         best_scores_inds_expanded = best_scores_inds.unsqueeze(-1).unsqueeze(-1).un...

[View in documentation](modeling_edgetam.py_docs.md)

### `box_embeddings`

Occurrences: 3

Context: ...    batch_size = input_boxes.shape[0]             box_embeddings = self._embed_boxes(input_boxes)             if s...

[View in documentation](modeling_edgetam.py_docs.md)

### `channels_first`

Occurrences: 7

Context: ...orts two data formats: channels_last (default) or channels_first.     The ordering of the dimensions in the inputs...

[View in documentation](modeling_edgetam.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...    r"""LayerNorm that supports two data formats: channels_last (default) or channels_first.     The ordering of ...

[View in documentation](modeling_edgetam.py_docs.md)

### `check_model_inputs`

Occurrences: 3

Context: ...eneric import OutputRecorder, TransformersKwargs, check_model_inputs  from ... import initialization as init from ...a...

[View in documentation](modeling_edgetam.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_edgetam.py_docs.md)

### `compile_compatible_method_lru_cache`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import compile_compatible_method_lru_cache from ...utils import ModelOutput, auto_docstring ...

[View in documentation](modeling_edgetam.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...lass EdgeTamPreTrainedModel(PreTrainedModel):     config_class = EdgeTamConfig     base_model_prefix = "edgetam"...

[View in documentation](modeling_edgetam.py_docs.md)

### `configuration_edgetam`

Occurrences: 1

Context: ...auto_docstring from ..auto import AutoModel from .configuration_edgetam import (     EdgeTamConfig,     EdgeTamMaskDecode...

[View in documentation](modeling_edgetam.py_docs.md)

### `corner_embedding`

Occurrences: 6

Context: ..., (0, 0, 0, 1), mode="constant", value=0)         corner_embedding = self.shared_embedding(coords, (self.input_image...

[View in documentation](modeling_edgetam.py_docs.md)

### `cross_attn_image_to_token`

Occurrences: 2

Context: ...4 = nn.LayerNorm(config.hidden_size)         self.cross_attn_image_to_token = EdgeTamAttention(config)          self.skip_fir...

[View in documentation](modeling_edgetam.py_docs.md)

### `cross_attn_token_to_image`

Occurrences: 2

Context: ... = nn.LayerNorm(config.hidden_size)          self.cross_attn_token_to_image = EdgeTamAttention(config)         self.layer_nor...

[View in documentation](modeling_edgetam.py_docs.md)

### `current_mlp`

Occurrences: 2

Context: ...for i in range(self.num_mask_tokens):             current_mlp = self.output_hypernetworks_mlps[i]             h...

[View in documentation](modeling_edgetam.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...     return features   @dataclass @auto_docstring(custom_intro="Base class for the vision encoder's outputs.") c...

[View in documentation](modeling_edgetam.py_docs.md)

### `data_format`

Occurrences: 9

Context: ...def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwargs):         super().__ini...

[View in documentation](modeling_edgetam.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_edgetam.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_edgetam.py_docs.md)

### `dense_embeddings`

Occurrences: 7

Context: ...n_states = self.activation(hidden_states)         dense_embeddings = self.conv3(hidden_states)         return dense_...

[View in documentation](modeling_edgetam.py_docs.md)

### `dense_prompt_embeddings`

Occurrences: 4

Context: ...  sparse_prompt_embeddings: torch.Tensor,         dense_prompt_embeddings: torch.Tensor,         multimask_output: bool,   ...

[View in documentation](modeling_edgetam.py_docs.md)

### `different`

Occurrences: 3

Context: ...Tensor, torch.Tensor]:         """         Embeds different types of prompts, returning both sparse and dense...

[View in documentation](modeling_edgetam.py_docs.md)

### `dim_t`

Occurrences: 5

Context: ... (x_embed[:, :, -1:] + eps) * self.scale          dim_t = torch.arange(self.num_pos_feats, dtype=torch.in...

[View in documentation](modeling_edgetam.py_docs.md)

### `downsample_rate`

Occurrences: 6

Context: ...  values.     """      def __init__(self, config, downsample_rate=None):         super().__init__()         downsam...

[View in documentation](modeling_edgetam.py_docs.md)

### `dynamic_multimask_stability_delta`

Occurrences: 3

Context: ...nfig.dynamic_multimask_via_stability         self.dynamic_multimask_stability_delta = config.dynamic_multimask_stability_delta       ...

[View in documentation](modeling_edgetam.py_docs.md)

### `dynamic_multimask_stability_thresh`

Occurrences: 3

Context: ...ig.dynamic_multimask_stability_delta         self.dynamic_multimask_stability_thresh = config.dynamic_multimask_stability_thresh      ...

[View in documentation](modeling_edgetam.py_docs.md)

### `dynamic_multimask_via_stability`

Occurrences: 3

Context: ...idden_size, self.hidden_size, 1, 3)          self.dynamic_multimask_via_stability = config.dynamic_multimask_via_stability         ...

[View in documentation](modeling_edgetam.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...ional[tuple[torch.FloatTensor, ...]] = None   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_edgetam.py_docs.md)

### `expand_as`

Occurrences: 3

Context: ...dding[:, :, 2, :] = self.not_a_point_embed.weight.expand_as(corner_embedding[:, :, 2, :])         return corn...

[View in documentation](modeling_edgetam.py_docs.md)

### `feat_size`

Occurrences: 4

Context: ...      feat.permute(1, 2, 0).view(batch_size, -1, *feat_size)             for feat, feat_size in zip(feature_m...

[View in documentation](modeling_edgetam.py_docs.md)

### `feature_map`

Occurrences: 2

Context: ...flatten NxCxHxW to HWxNxC         feature_maps = [feature_map.flatten(2).permute(2, 0, 1) for feature_map in fe...

[View in documentation](modeling_edgetam.py_docs.md)

### `feature_map_position_embedding`

Occurrences: 2

Context: ... feature_maps_position_embeddings = [             feature_map_position_embedding.flatten(2).permute(2, 0, 1)             for featu...

[View in documentation](modeling_edgetam.py_docs.md)

### `feature_maps`

Occurrences: 19

Context: ...       batch_size = pixel_values.shape[0]         feature_maps, _, _, _ = self.get_image_features(pixel_values, ...

[View in documentation](modeling_edgetam.py_docs.md)

### `feature_maps_position_embeddings`

Occurrences: 5

Context: ...ure maps from different levels.                 - feature_maps_position_embeddings (`list[torch.Tensor]`): List of positional embedd...

[View in documentation](modeling_edgetam.py_docs.md)

### `final_attn_token_to_image`

Occurrences: 2

Context: ...fig, skip_first_layer_pe=(i == 0)))          self.final_attn_token_to_image = EdgeTamAttention(config)         self.layer_nor...

[View in documentation](modeling_edgetam.py_docs.md)

### `forward`

Occurrences: 17

Context: ...)         self.data_format = data_format      def forward(self, features: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modeling_edgetam.py_docs.md)

### `fpn_hidden_size`

Occurrences: 3

Context: ...sitionEmbedding(             num_pos_feats=config.fpn_hidden_size // 2, normalize=True         )         self.convs...

[View in documentation](modeling_edgetam.py_docs.md)

### `fpn_hidden_states`

Occurrences: 12

Context: ...at the output of the last layer of the model.     fpn_hidden_states (`tuple(torch.FloatTensor)`):         Tuple of `t...

[View in documentation](modeling_edgetam.py_docs.md)

### `fpn_kernel_size`

Occurrences: 1

Context: ...dden_size,                     kernel_size=config.fpn_kernel_size,                     stride=config.fpn_stride,   ...

[View in documentation](modeling_edgetam.py_docs.md)

### `fpn_padding`

Occurrences: 1

Context: ...ig.fpn_stride,                     padding=config.fpn_padding,                 ),             )         self.fp...

[View in documentation](modeling_edgetam.py_docs.md)

### `fpn_position_encoding`

Occurrences: 11

Context: ...e maps from the Feature Pyramid Network neck.     fpn_position_encoding (`tuple(torch.FloatTensor)`):         Tuple of `t...

[View in documentation](modeling_edgetam.py_docs.md)

### `fpn_stride`

Occurrences: 1

Context: ...pn_kernel_size,                     stride=config.fpn_stride,                     padding=config.fpn_padding, ...

[View in documentation](modeling_edgetam.py_docs.md)

### `fpn_top_down_levels`

Occurrences: 3

Context: ...ng,                 ),             )         self.fpn_top_down_levels = config.fpn_top_down_levels      def forward(sel...

[View in documentation](modeling_edgetam.py_docs.md)

### `from`

Occurrences: 39

Context: ...#           This file was automatically generated from src/transformers/models/edgetam/modular_edgetam.p...

[View in documentation](modeling_edgetam.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...onfig = config          self.backbone = AutoModel.from_config(config.backbone_config)          self.neck = Edge...

[View in documentation](modeling_edgetam.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...del, AutoProcessor          >>> model = AutoModel.from_pretrained("danelcsb/edgetam.1_hiera_tiny")         >>> proc...

[View in documentation](modeling_edgetam.py_docs.md)

### `get_image_embeddings`

Occurrences: 2

Context: ...el x height x width      @torch.no_grad()     def get_image_embeddings(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_edgetam.py_docs.md)

### `get_image_features`

Occurrences: 3

Context: ...ues.shape[0]         feature_maps, _, _, _ = self.get_image_features(pixel_values, **kwargs)          # add no memory ...

[View in documentation](modeling_edgetam.py_docs.md)

### `get_image_wide_positional_embeddings`

Occurrences: 2

Context: ...f.hidden_dim))          self.post_init()      def get_image_wide_positional_embeddings(self) -> torch.Tensor:         size = self.prompt...

[View in documentation](modeling_edgetam.py_docs.md)

### `get_prompt_embeddings`

Occurrences: 1

Context: ...rn image_embeddings      @torch.no_grad()     def get_prompt_embeddings(         self,         input_points: Optional[tor...

[View in documentation](modeling_edgetam.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.head_dim = self.internal_dim // config.num_attention_heads...

[View in documentation](modeling_edgetam.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...nels // 4         self.activation = ACT2FN[config.hidden_act]         self.conv1 = nn.Conv2d(1, self.mask_inpu...

[View in documentation](modeling_edgetam.py_docs.md)

### `hidden_dim`

Occurrences: 7

Context: ...__(         self,         input_dim: int,         hidden_dim: int,         output_dim: int,         num_layers...

[View in documentation](modeling_edgetam.py_docs.md)

### `hidden_size`

Occurrences: 46

Context: ...loatTensor` of shape `(batch_size, height, width, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_edgetam.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ...idden_state         intermediate_hidden_states = [hidden_state.permute(0, 2, 3, 1) for hidden_state in intermedi...

[View in documentation](modeling_edgetam.py_docs.md)

### `hidden_states`

Occurrences: 30

Context: ...ngs corresponding to the `fpn_hidden_states`.     hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_edgetam.py_docs.md)

### `high`

Occurrences: 5

Context: ...ch.FloatTensor` (one for each feature level, from high to low resolution) of shape         `(batch_size,...

[View in documentation](modeling_edgetam.py_docs.md)

### `high_resolution_features`

Occurrences: 4

Context: ...h.Tensor,         multimask_output: bool,         high_resolution_features: list[torch.Tensor],         attention_similarity...

[View in documentation](modeling_edgetam.py_docs.md)

### `hyper_in`

Occurrences: 2

Context: ...current_mlp(mask_tokens_out[:, :, i, :])]         hyper_in = torch.stack(hyper_in_list, dim=2)          _, n...

[View in documentation](modeling_edgetam.py_docs.md)

### `hyper_in_list`

Occurrences: 3

Context: ...ale_conv2(upscaled_embedding) + feat_s0)          hyper_in_list: list[torch.Tensor] = []         for i in range(s...

[View in documentation](modeling_edgetam.py_docs.md)

### `image_embedding`

Occurrences: 1

Context: ...         raise ValueError("You have to specify an image_embedding")          image_embeddings = image_embeddings.fl...

[View in documentation](modeling_edgetam.py_docs.md)

### `image_embedding_size`

Occurrences: 4

Context: ...nn.Embedding(1, config.hidden_size)          self.image_embedding_size = (config.image_size // config.patch_size, config...

[View in documentation](modeling_edgetam.py_docs.md)

### `image_embeddings`

Occurrences: 37

Context: ...ct score, indicating if an object is present.     image_embeddings (`tuple(torch.FloatTensor)`):         The feature...

[View in documentation](modeling_edgetam.py_docs.md)

### `image_positional_embeddings`

Occurrences: 16

Context: ...Tensor,         image_embeddings: Tensor,         image_positional_embeddings: Tensor,         attention_similarity: Tensor,   ...

[View in documentation](modeling_edgetam.py_docs.md)

### `image_size`

Occurrences: 11

Context: ...ize)          self.image_embedding_size = (config.image_size // config.patch_size, config.image_size // config...

[View in documentation](modeling_edgetam.py_docs.md)

### `img_url`

Occurrences: 2

Context: ...ned("danelcsb/edgetam.1_hiera_tiny")          >>> img_url = "https://huggingface.co/datasets/huggingface/do...

[View in documentation](modeling_edgetam.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...         self.convs = nn.ModuleList()         for in_channels in config.backbone_channel_list:             self...

[View in documentation](modeling_edgetam.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...ormersKwargs, check_model_inputs  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_edgetam.py_docs.md)

### `input_boxes`

Occurrences: 17

Context: ...    input_labels: Optional[torch.Tensor],         input_boxes: Optional[torch.Tensor],         input_masks: Opt...

[View in documentation](modeling_edgetam.py_docs.md)

### `input_coords`

Occurrences: 2

Context: ...ng", positional_embedding)      def forward(self, input_coords, input_shape=None):         """Positionally encod...

[View in documentation](modeling_edgetam.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ....Module):     def __init__(         self,         input_dim: int,         hidden_dim: int,         output_dim...

[View in documentation](modeling_edgetam.py_docs.md)

### `input_image_size`

Occurrences: 5

Context: ...fig.image_size // config.patch_size)         self.input_image_size = config.image_size          self.point_embed = n...

[View in documentation](modeling_edgetam.py_docs.md)

### `input_labels`

Occurrences: 14

Context: ...ional[tuple[torch.Tensor, torch.Tensor]],         input_labels: Optional[torch.Tensor],         input_boxes: Opt...

[View in documentation](modeling_edgetam.py_docs.md)

### `input_masks`

Occurrences: 16

Context: ...     input_boxes: Optional[torch.Tensor],         input_masks: Optional[torch.Tensor],     ) -> tuple[torch.Ten...

[View in documentation](modeling_edgetam.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...edgetam"     main_input_name = "pixel_values"     input_modalities = "image"     _supports_sdpa = True     _supports...

[View in documentation](modeling_edgetam.py_docs.md)

### `input_points`

Occurrences: 23

Context: ...embedding      def forward(         self,         input_points: Optional[tuple[torch.Tensor, torch.Tensor]],    ...

[View in documentation](modeling_edgetam.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...l_embedding)      def forward(self, input_coords, input_shape=None):         """Positionally encode points that...

[View in documentation](modeling_edgetam.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 5

Context: ...bone_output = self.backbone(pixel_values)         intermediate_hidden_states = backbone_output.last_hidden_state         inter...

[View in documentation](modeling_edgetam.py_docs.md)

### `internal_dim`

Occurrences: 6

Context: ...elf.hidden_size = config.hidden_size         self.internal_dim = config.hidden_size // downsample_rate         s...

[View in documentation](modeling_edgetam.py_docs.md)

### `iou_head_depth`

Occurrences: 1

Context: ...         self.num_mask_tokens,             config.iou_head_depth,             sigmoid_output=True,         )      ...

[View in documentation](modeling_edgetam.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 1

Context: ...             self.hidden_size,             config.iou_head_hidden_dim,             self.num_mask_tokens,             co...

[View in documentation](modeling_edgetam.py_docs.md)

### `iou_pred`

Occurrences: 8

Context: ...      # Generate mask quality predictions         iou_pred = self.iou_prediction_head(iou_token_out)        ...

[View in documentation](modeling_edgetam.py_docs.md)

### `iou_prediction_head`

Occurrences: 2

Context: ...orks_mlps = nn.ModuleList(mlps_list)         self.iou_prediction_head = EdgeTamFeedForward(             self.hidden_siz...

[View in documentation](modeling_edgetam.py_docs.md)

### `iou_scores`

Occurrences: 5

Context: ...mageSegmentationOutput(ModelOutput):     r"""     iou_scores (`torch.FloatTensor` of shape `(batch_size, point...

[View in documentation](modeling_edgetam.py_docs.md)

### `iou_scores_out`

Occurrences: 2

Context: ...         best_multimask_logits,         )         iou_scores_out = torch.where(             is_stable.expand_as(si...

[View in documentation](modeling_edgetam.py_docs.md)

### `iou_token`

Occurrences: 3

Context: ... = config.num_multimask_outputs + 1          self.iou_token = nn.Embedding(1, self.hidden_size)         self....

[View in documentation](modeling_edgetam.py_docs.md)

### `iou_token_out`

Occurrences: 2

Context: ...mbedding,             **kwargs,         )         iou_token_out = point_embeddings[:, :, 1, :]         mask_token...

[View in documentation](modeling_edgetam.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.is_causal = False          self.q_proj = nn.Linear(self.hid...

[View in documentation](modeling_edgetam.py_docs.md)

### `is_stable`

Occurrences: 3

Context: ...._get_stability_scores(singlemask_logits)         is_stable = stability_scores >= self.dynamic_multimask_stab...

[View in documentation](modeling_edgetam.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...self.hidden_size, self.internal_dim)         self.k_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modeling_edgetam.py_docs.md)

### `kernel_size`

Occurrences: 8

Context: ...nnels=config.fpn_hidden_size,                     kernel_size=config.fpn_kernel_size,                     strid...

[View in documentation](modeling_edgetam.py_docs.md)

### `key_point_embedding`

Occurrences: 4

Context: ...r,         query_point_embedding: Tensor,         key_point_embedding: Tensor,         attention_similarity: Tensor,   ...

[View in documentation](modeling_edgetam.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...TamVisionEncoderOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, heigh...

[View in documentation](modeling_edgetam.py_docs.md)

### `lateral_features`

Occurrences: 6

Context: ... 1         for i in range(n, -1, -1):             lateral_features = hidden_states[i].permute(0, 3, 1, 2)           ...

[View in documentation](modeling_edgetam.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...             self.mask_input_channels, eps=config.layer_norm_eps, data_format="channels_first"         )         s...

[View in documentation](modeling_edgetam.py_docs.md)

### `layer_norm_final_attn`

Occurrences: 2

Context: ..._to_image = EdgeTamAttention(config)         self.layer_norm_final_attn = nn.LayerNorm(config.hidden_size)      def forwa...

[View in documentation](modeling_edgetam.py_docs.md)

### `low_res_masks`

Occurrences: 1

Context: ...icted low-resolution masks. This is an alias for `low_res_masks`. These masks need to be post-processed         b...

[View in documentation](modeling_edgetam.py_docs.md)

### `low_res_multimasks`

Occurrences: 2

Context: ...       input_masks=input_masks,         )         low_res_multimasks, iou_scores, _, object_score_logits = self.mask_d...

[View in documentation](modeling_edgetam.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ...geTamConfig     base_model_prefix = "edgetam"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_decoder`

Occurrences: 4

Context: ...tation = config._attn_implementation         self.mask_decoder = EdgeTamMaskDecoder(config.mask_decoder_config) ...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_decoder_attentions`

Occurrences: 3

Context: ...      Attentions weights of the vision model.     mask_decoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_decoder_config`

Occurrences: 2

Context: ...inedModel subclass so we need this         config.mask_decoder_config._attn_implementation = config._attn_implementatio...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_downsample`

Occurrences: 1

Context: ..._unexpected = [         r"^memory_.*",         r"^mask_downsample.*",         r"spatial_perceiver.*",         r"^ob...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_embed`

Occurrences: 2

Context: ...= EdgeTamPositionalEmbedding(config)         self.mask_embed = EdgeTamMaskEmbedding(config)         self.no_ma...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_input_channels`

Occurrences: 8

Context: ...rConfig):         super().__init__()         self.mask_input_channels = config.mask_input_channels // 4         self.ac...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_input_size`

Occurrences: 3

Context: ...fig.image_size // config.patch_size)         self.mask_input_size = (4 * config.image_size // config.patch_size, 4 ...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_inputs`

Occurrences: 1

Context: ...     if input_masks is not None:             # If mask_inputs is provided, downsize it into low-res mask input ...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_logits`

Occurrences: 5

Context: ...score_logits      def _get_stability_scores(self, mask_logits):         """         Compute stability scores of...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_logits_out`

Occurrences: 2

Context: ...ltimask output upon low stability scores.         mask_logits_out = torch.where(             is_stable[..., None, N...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_slice`

Occurrences: 8

Context: ...r output         if multimask_output:             mask_slice = slice(1, None)             masks = masks[:, :, ...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_tokens`

Occurrences: 2

Context: ... = nn.Embedding(1, self.hidden_size)         self.mask_tokens = nn.Embedding(self.num_mask_tokens, self.hidden_...

[View in documentation](modeling_edgetam.py_docs.md)

### `mask_tokens_out`

Occurrences: 3

Context: ..._token_out = point_embeddings[:, :, 1, :]         mask_tokens_out = point_embeddings[:, :, 2 : (2 + self.num_mask_t...

[View in documentation](modeling_edgetam.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_edgetam.py_docs.md)

### `mlp_dim`

Occurrences: 1

Context: ...edForward(             config.hidden_size, config.mlp_dim, config.hidden_size, num_layers=config.num_hidden...

[View in documentation](modeling_edgetam.py_docs.md)

### `mlp_out`

Occurrences: 2

Context: ...layer_norm2(queries)          # MLP block         mlp_out = self.mlp(queries)         queries = queries + m...

[View in documentation](modeling_edgetam.py_docs.md)

### `mlps_list`

Occurrences: 3

Context: ...st")         self.activation = nn.GELU()          mlps_list = []         for _ in range(self.num_mask_tokens)...

[View in documentation](modeling_edgetam.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...ce/documentation-images/resolve/main/transformers/model_doc/sam-car.png"         >>> raw_image = Image.open(r...

[View in documentation](modeling_edgetam.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modeling_edgetam.py_docs.md)

### `modeling_timm_wrapper`

Occurrences: 1

Context: ...f True:     from transformers.models.timm_wrapper.modeling_timm_wrapper import TimmWrapperModel   class EdgeTamLayerNorm(...

[View in documentation](modeling_edgetam.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_edgetam.py_docs.md)

### `modular_edgetam`

Occurrences: 2

Context: ...ly generated from src/transformers/models/edgetam/modular_edgetam.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_edgetam.py_docs.md)

### `multi`

Occurrences: 1

Context: ...below a threshold, we instead select from         multi-mask outputs (based on output token 1~3) the mask...

[View in documentation](modeling_edgetam.py_docs.md)

### `multimask`

Occurrences: 2

Context: ...racking.         """         # The best mask from multimask output tokens (1~3)         multimask_logits = al...

[View in documentation](modeling_edgetam.py_docs.md)

### `multimask_iou_scores`

Occurrences: 3

Context: ..._logits = all_mask_logits[:, :, 1:, :, :]         multimask_iou_scores = all_iou_scores[:, :, 1:]         best_scores_in...

[View in documentation](modeling_edgetam.py_docs.md)

### `multimask_logits`

Occurrences: 4

Context: ...t mask from multimask output tokens (1~3)         multimask_logits = all_mask_logits[:, :, 1:, :, :]         multima...

[View in documentation](modeling_edgetam.py_docs.md)

### `multimask_output`

Occurrences: 8

Context: ...   dense_prompt_embeddings: torch.Tensor,         multimask_output: bool,         high_resolution_features: list[tor...

[View in documentation](modeling_edgetam.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ..._size, point_batch_size = query.shape[:2]         new_shape = (batch_size * point_batch_size, -1, self.num_at...

[View in documentation](modeling_edgetam.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...   _supports_attention_backend = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_edgetam.py_docs.md)

### `no_mask_embed`

Occurrences: 2

Context: ...embed = EdgeTamMaskEmbedding(config)         self.no_mask_embed = nn.Embedding(1, config.hidden_size)          se...

[View in documentation](modeling_edgetam.py_docs.md)

### `no_memory_embedding`

Occurrences: 5

Context: ...ance(module, EdgeTamModel):             if module.no_memory_embedding is not None:                 init.zeros_(module.n...

[View in documentation](modeling_edgetam.py_docs.md)

### `no_memory_positional_encoding`

Occurrences: 1

Context: ...positional_encoding_projection_layer.*",         "no_memory_positional_encoding",         "no_object_pointer",         "occlusion...

[View in documentation](modeling_edgetam.py_docs.md)

### `no_object_pointer`

Occurrences: 1

Context: ...        "no_memory_positional_encoding",         "no_object_pointer",         "occlusion_spatial_embedding_parameter"...

[View in documentation](modeling_edgetam.py_docs.md)

### `normalized_shape`

Occurrences: 2

Context: ..., height, width).     """      def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwar...

[View in documentation](modeling_edgetam.py_docs.md)

### `not_a_point_embed`

Occurrences: 3

Context: ...elf.hidden_size = config.hidden_size         self.not_a_point_embed = nn.Embedding(1, config.hidden_size)      def _e...

[View in documentation](modeling_edgetam.py_docs.md)

### `not_mask`

Occurrences: 3

Context: ...ape[3]), device=device, dtype=torch.bool)         not_mask = (~mask).to(dtype)         y_embed = not_mask.cu...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...onfig.hidden_size // downsample_rate         self.num_attention_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_boxes`

Occurrences: 1

Context: ...boxes (`torch.FloatTensor` of shape `(batch_size, num_boxes, 4)`):             Input boxes for the points, th...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_boxes_per_image`

Occurrences: 1

Context: ...boxes (`torch.FloatTensor` of shape `(batch_size, num_boxes_per_image, 4)`):                 Optional input boxes for t...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...target embedding.         """         batch_size, num_channels, height, width = image_embeddings.shape         p...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_feature_levels`

Occurrences: 7

Context: ...elf.neck = EdgeTamVisionNeck(config)         self.num_feature_levels = config.num_feature_levels          self.post_in...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Atte...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...ig.mlp_dim, config.hidden_size, num_layers=config.num_hidden_layers         )         self.layer_norm3 = nn.LayerNorm...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ....hidden_size, config.mlp_dim, config.hidden_size, num_layers=config.num_hidden_layers         )         self.l...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_mask_tokens`

Occurrences: 6

Context: ...tputs = config.num_multimask_outputs         self.num_mask_tokens = config.num_multimask_outputs + 1          self....

[View in documentation](modeling_edgetam.py_docs.md)

### `num_masks`

Occurrences: 2

Context: ...tTensor` of shape `(batch_size, point_batch_size, num_masks)`):         The Intersection over Union (IoU) sco...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_multimask_outputs`

Occurrences: 3

Context: ...lf.hidden_size = config.hidden_size          self.num_multimask_outputs = config.num_multimask_outputs         self.num_m...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_point_embeddings`

Occurrences: 1

Context: ...e          self.point_embed = nn.Embedding(config.num_point_embeddings, config.hidden_size)         self.hidden_size = c...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_points`

Occurrences: 2

Context: ...oints (`torch.FloatTensor` of shape `(batch_size, num_points, 2)`):             Input 2D spatial points, this ...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_points_per_image`

Occurrences: 2

Context: ...tTensor` of shape `(batch_size, point_batch_size, num_points_per_image, 2)`):                 Optional input points for ...

[View in documentation](modeling_edgetam.py_docs.md)

### `num_pos_feats`

Occurrences: 6

Context: ... images.     """      def __init__(         self, num_pos_feats: int = 64, temperature: int = 10000, normalize: b...

[View in documentation](modeling_edgetam.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch import torch.nn as nn import t...

[View in documentation](modeling_edgetam.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...self.hidden_size, self.internal_dim)         self.o_proj = nn.Linear(self.internal_dim, self.hidden_size) ...

[View in documentation](modeling_edgetam.py_docs.md)

### `obj_score_token`

Occurrences: 2

Context: ...size // 4, kernel_size=1, stride=1)          self.obj_score_token = nn.Embedding(1, self.hidden_size)         self....

[View in documentation](modeling_edgetam.py_docs.md)

### `object_pointer_proj`

Occurrences: 1

Context: ...le.*",         r"spatial_perceiver.*",         r"^object_pointer_proj.*",         r"^temporal_positional_encoding_proje...

[View in documentation](modeling_edgetam.py_docs.md)

### `object_score_logits`

Occurrences: 7

Context: ...sor to be brought to the original image size.     object_score_logits (`torch.FloatTensor` of shape `(batch_size, point...

[View in documentation](modeling_edgetam.py_docs.md)

### `occlusion_spatial_embedding_parameter`

Occurrences: 1

Context: ..._encoding",         "no_object_pointer",         "occlusion_spatial_embedding_parameter",     ]      def __init__(self, config: EdgeTamCo...

[View in documentation](modeling_edgetam.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ..._labels is None:             input_labels = torch.ones_like(input_points[:, :, :, 0], dtype=torch.int, device...

[View in documentation](modeling_edgetam.py_docs.md)

### `original`

Occurrences: 4

Context: ....no_memory_embedding)   # copied and adapted from original implementation, also practically equal to DetrSin...

[View in documentation](modeling_edgetam.py_docs.md)

### `original_sizes`

Occurrences: 1

Context: ...asks(         ...     outputs.pred_masks, inputs["original_sizes"], inputs["reshaped_input_sizes"]         ... )  ...

[View in documentation](modeling_edgetam.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=in_channels,                     out_channels=config.fpn_hidden_size,                     kerne...

[View in documentation](modeling_edgetam.py_docs.md)

### `output_attentions`

Occurrences: 4

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_edgetam.py_docs.md)

### `output_channels`

Occurrences: 1

Context: ...dings (`torch.FloatTensor` of shape `(batch_size, output_channels, window_size, window_size)`):             Image e...

[View in documentation](modeling_edgetam.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ... input_dim: int,         hidden_dim: int,         output_dim: int,         num_layers: int,         activation...

[View in documentation](modeling_edgetam.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_edgetam.py_docs.md)

### `output_hypernetworks_mlps`

Occurrences: 2

Context: ...den_size, self.hidden_size // 8, 3)]         self.output_hypernetworks_mlps = nn.ModuleList(mlps_list)         self.iou_predi...

[View in documentation](modeling_edgetam.py_docs.md)

### `output_tokens`

Occurrences: 5

Context: ...pe[1]         # Concatenate output tokens         output_tokens = torch.cat(             [                 self.o...

[View in documentation](modeling_edgetam.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...age_embedding_size = (config.image_size // config.patch_size, config.image_size // config.patch_size)         ...

[View in documentation](modeling_edgetam.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ...e_model_prefix = "edgetam"     main_input_name = "pixel_values"     input_modalities = "image"     _supports_sdp...

[View in documentation](modeling_edgetam.py_docs.md)

### `point_batch_size`

Occurrences: 20

Context: ...:         # Input projections         batch_size, point_batch_size = query.shape[:2]         new_shape = (batch_size...

[View in documentation](modeling_edgetam.py_docs.md)

### `point_embed`

Occurrences: 4

Context: ...nput_image_size = config.image_size          self.point_embed = nn.Embedding(config.num_point_embeddings, confi...

[View in documentation](modeling_edgetam.py_docs.md)

### `point_embedding`

Occurrences: 9

Context: ....input_image_size, self.input_image_size)         point_embedding = self.shared_embedding(points, input_shape)     ...

[View in documentation](modeling_edgetam.py_docs.md)

### `point_embeddings`

Occurrences: 13

Context: ...ided, labels must also be provided.")             point_embeddings = self._embed_points(input_points, input_labels, ...

[View in documentation](modeling_edgetam.py_docs.md)

### `pos_x`

Occurrences: 5

Context: ...ding_mode="floor") / self.num_pos_feats)          pos_x = x_embed[:, :, :, None] / dim_t         pos_y = ...

[View in documentation](modeling_edgetam.py_docs.md)

### `pos_y`

Occurrences: 5

Context: ...   pos_x = x_embed[:, :, :, None] / dim_t         pos_y = y_embed[:, :, :, None] / dim_t         pos_x = ...

[View in documentation](modeling_edgetam.py_docs.md)

### `position_encoding`

Occurrences: 2

Context: ...it__()         self.config = config          self.position_encoding = EdgeTamSinePositionEmbedding(             num_p...

[View in documentation](modeling_edgetam.py_docs.md)

### `positional_embedding`

Occurrences: 9

Context: ...nit__()         self.scale = config.scale         positional_embedding = self.scale * torch.randn((2, config.hidden_size...

[View in documentation](modeling_edgetam.py_docs.md)

### `post_init`

Occurrences: 2

Context: ..._levels = config.num_feature_levels          self.post_init()      @check_model_inputs()     def forward(    ...

[View in documentation](modeling_edgetam.py_docs.md)

### `post_process_masks`

Occurrences: 1

Context: ...# Postprocess masks         >>> masks = processor.post_process_masks(         ...     outputs.pred_masks, inputs["orig...

[View in documentation](modeling_edgetam.py_docs.md)

### `pred_masks`

Occurrences: 4

Context: ...er Union (IoU) scores of the predicted masks.     pred_masks (`torch.FloatTensor` of shape `(batch_size, point...

[View in documentation](modeling_edgetam.py_docs.md)

### `pred_obj_score_head`

Occurrences: 2

Context: ... = nn.Embedding(1, self.hidden_size)         self.pred_obj_score_head = EdgeTamFeedForward(self.hidden_size, self.hidde...

[View in documentation](modeling_edgetam.py_docs.md)

### `prev_features`

Occurrences: 8

Context: ...lf.fpn_top_down_levels or i == n:                 prev_features = lateral_features             else:             ...

[View in documentation](modeling_edgetam.py_docs.md)

### `prev_position_encoding`

Occurrences: 2

Context: ...lateral_features + top_down_features              prev_position_encoding = self.position_encoding(                 prev_fe...

[View in documentation](modeling_edgetam.py_docs.md)

### `previous`

Occurrences: 1

Context: ...single token to indicate no memory embedding from previous frames         self.hidden_dim = config.vision_co...

[View in documentation](modeling_edgetam.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import compil...

[View in documentation](modeling_edgetam.py_docs.md)

### `proj_in`

Occurrences: 2

Context: ...self.activation = ACT2FN[activation]         self.proj_in = nn.Linear(input_dim, hidden_dim)         self.p...

[View in documentation](modeling_edgetam.py_docs.md)

### `proj_out`

Occurrences: 2

Context: ...n = nn.Linear(input_dim, hidden_dim)         self.proj_out = nn.Linear(hidden_dim, output_dim)         self....

[View in documentation](modeling_edgetam.py_docs.md)

### `prompt_encoder`

Occurrences: 6

Context: ...el.from_config(config.vision_config)         self.prompt_encoder = EdgeTamPromptEncoder(config.prompt_encoder_conf...

[View in documentation](modeling_edgetam.py_docs.md)

### `prompt_encoder_config`

Occurrences: 2

Context: ...age_embedding = EdgeTamPositionalEmbedding(config.prompt_encoder_config)         self.vision_encoder = AutoModel.from_con...

[View in documentation](modeling_edgetam.py_docs.md)

### `prompt_output`

Occurrences: 2

Context: ...masks for the prompt encoder.         """         prompt_output = self.prompt_encoder(             input_points=i...

[View in documentation](modeling_edgetam.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import compile_compatible_method_lru_cache from ....

[View in documentation](modeling_edgetam.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...-0.5         self.is_causal = False          self.q_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modeling_edgetam.py_docs.md)

### `query_point_embedding`

Occurrences: 6

Context: ...       Whether or not to skip the addition of the query_point_embedding on the first layer.         """         super()._...

[View in documentation](modeling_edgetam.py_docs.md)

### `raw_image`

Occurrences: 2

Context: ...n/transformers/model_doc/sam-car.png"         >>> raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](modeling_edgetam.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ....randn((2, config.hidden_size // 2))         self.register_buffer("positional_embedding", positional_embedding)    ...

[View in documentation](modeling_edgetam.py_docs.md)

### `repeat_interleave`

Occurrences: 4

Context: ...dings         image_embeddings = image_embeddings.repeat_interleave(point_batch_size, dim=0)         image_positional...

[View in documentation](modeling_edgetam.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoModel, A...

[View in documentation](modeling_edgetam.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 1

Context: ...uts.pred_masks, inputs["original_sizes"], inputs["reshaped_input_sizes"]         ... )         ```         """         i...

[View in documentation](modeling_edgetam.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ssor(images=raw_image, input_points=input_points, return_tensors="pt")          >>> # Get segmentation mask       ...

[View in documentation](modeling_edgetam.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ..._t = self.temperature ** (2 * torch.div(dim_t, 2, rounding_mode="floor") / self.num_pos_feats)          pos_x = x...

[View in documentation](modeling_edgetam.py_docs.md)

### `sam_tokens_out`

Occurrences: 2

Context: ...   iou_pred = iou_pred[:, :, mask_slice]          sam_tokens_out = mask_tokens_out[:, :, mask_slice]  # [b, 3, c] ...

[View in documentation](modeling_edgetam.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...ures.to(dtype=torch.float32),                     scale_factor=2.0,                     mode="nearest",         ...

[View in documentation](modeling_edgetam.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...      """         super().__init__()         self.self_attn = EdgeTamAttention(config, downsample_rate=1)    ...

[View in documentation](modeling_edgetam.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Attentions weights af...

[View in documentation](modeling_edgetam.py_docs.md)

### `shared_embedding`

Occurrences: 3

Context: ...rConfig):         super().__init__()         self.shared_embedding = EdgeTamPositionalEmbedding(config)         self...

[View in documentation](modeling_edgetam.py_docs.md)

### `shared_image_embedding`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.shared_image_embedding = EdgeTamPositionalEmbedding(config.prompt_encode...

[View in documentation](modeling_edgetam.py_docs.md)

### `sigmoid_output`

Occurrences: 5

Context: ...s: int,         activation: str = "relu",         sigmoid_output: bool = False,     ):         super().__init__() ...

[View in documentation](modeling_edgetam.py_docs.md)

### `singlemask`

Occurrences: 1

Context: ...queeze(-1))  # [B, P, 1]          # The mask from singlemask output token 0 and its stability score         si...

[View in documentation](modeling_edgetam.py_docs.md)

### `singlemask_iou_scores`

Occurrences: 3

Context: ...logits = all_mask_logits[:, :, 0:1, :, :]         singlemask_iou_scores = all_iou_scores[:, :, 0:1]         stability_sco...

[View in documentation](modeling_edgetam.py_docs.md)

### `singlemask_logits`

Occurrences: 4

Context: ...sk output token 0 and its stability score         singlemask_logits = all_mask_logits[:, :, 0:1, :, :]         single...

[View in documentation](modeling_edgetam.py_docs.md)

### `skip_first_layer_pe`

Occurrences: 6

Context: ... __init__(self, config: EdgeTamMaskDecoderConfig, skip_first_layer_pe: bool = False):         """         A transformer...

[View in documentation](modeling_edgetam.py_docs.md)

### `sparse_embeddings`

Occurrences: 9

Context: ...               masks to embed         """         sparse_embeddings = None         batch_size = 1         if input_po...

[View in documentation](modeling_edgetam.py_docs.md)

### `sparse_prompt_embeddings`

Occurrences: 6

Context: ...mage_positional_embeddings: torch.Tensor,         sparse_prompt_embeddings: torch.Tensor,         dense_prompt_embeddings: t...

[View in documentation](modeling_edgetam.py_docs.md)

### `spatial_perceiver`

Occurrences: 1

Context: ...ory_.*",         r"^mask_downsample.*",         r"spatial_perceiver.*",         r"^object_pointer_proj.*",         r"...

[View in documentation](modeling_edgetam.py_docs.md)

### `stability_delta`

Occurrences: 3

Context: ...    mask_logits = mask_logits.flatten(-2)         stability_delta = self.dynamic_multimask_stability_delta         ...

[View in documentation](modeling_edgetam.py_docs.md)

### `stability_scores`

Occurrences: 4

Context: ...ogits > -stability_delta, dim=-1).float()         stability_scores = torch.where(area_u > 0, area_i / area_u, 1.0)  ...

[View in documentation](modeling_edgetam.py_docs.md)

### `target_device`

Occurrences: 2

Context: ... self.prompt_encoder.image_embedding_size         target_device = self.shared_image_embedding.positional_embeddin...

[View in documentation](modeling_edgetam.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...age_embedding.positional_embedding.device         target_dtype = self.shared_image_embedding.positional_embeddin...

[View in documentation](modeling_edgetam.py_docs.md)

### `target_embedding`

Occurrences: 11

Context: ...or,         attention_similarity: Tensor,         target_embedding=None,         **kwargs: Unpack[TransformersKwargs...

[View in documentation](modeling_edgetam.py_docs.md)

### `temporal_positional_encoding_projection_layer`

Occurrences: 1

Context: ...*",         r"^object_pointer_proj.*",         r"^temporal_positional_encoding_projection_layer.*",         "no_memory_positional_encoding",     ...

[View in documentation](modeling_edgetam.py_docs.md)

### `timm_wrapper`

Occurrences: 1

Context: ... in modular if True:     from transformers.models.timm_wrapper.modeling_timm_wrapper import TimmWrapperModel   c...

[View in documentation](modeling_edgetam.py_docs.md)

### `top_down_features`

Occurrences: 2

Context: ...ateral_features             else:                 top_down_features = F.interpolate(                     prev_feature...

[View in documentation](modeling_edgetam.py_docs.md)

### `torch`

Occurrences: 177

Context: ...import Optional, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_edgetam.py_docs.md)

### `torch.nn`

Occurrences: 6

Context: ...al, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional as F from torch ...

[View in documentation](modeling_edgetam.py_docs.md)

### `torch.nn.functional`

Occurrences: 4

Context: ...y as np import torch import torch.nn as nn import torch.nn.functional as F from torch import Tensor  from transformers....

[View in documentation](modeling_edgetam.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...   This file was automatically generated from src/transformers/models/edgetam/modular_edgetam.py. #             ...

[View in documentation](modeling_edgetam.py_docs.md)

### `transformers.models.timm_wrapper.modeling_timm_wrapper`

Occurrences: 1

Context: ...nfig, )   # fix this in modular if True:     from transformers.models.timm_wrapper.modeling_timm_wrapper import TimmWrapperModel   class EdgeTamLayerNorm(...

[View in documentation](modeling_edgetam.py_docs.md)

### `transformers.utils.generic`

Occurrences: 1

Context: ...nn.functional as F from torch import Tensor  from transformers.utils.generic import OutputRecorder, TransformersKwargs, check_...

[View in documentation](modeling_edgetam.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_edgetam.py_docs.md)

### `upscale_layer_norm`

Occurrences: 2

Context: ..._size // 8, kernel_size=2, stride=2)         self.upscale_layer_norm = EdgeTamLayerNorm(self.hidden_size // 4, data_fo...

[View in documentation](modeling_edgetam.py_docs.md)

### `upscaled_embedding`

Occurrences: 9

Context: ...epeat_interleave(point_batch_size, dim=0)         upscaled_embedding = self.upscale_conv1(image_embeddings) + feat_s1 ...

[View in documentation](modeling_edgetam.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...self.hidden_size, self.internal_dim)         self.v_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modeling_edgetam.py_docs.md)

### `vision_attentions`

Occurrences: 7

Context: ...the vision model at the output of each stage.     vision_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_edgetam.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...elf.vision_encoder = AutoModel.from_config(config.vision_config)         self.prompt_encoder = EdgeTamPromptEncod...

[View in documentation](modeling_edgetam.py_docs.md)

### `vision_encoder`

Occurrences: 2

Context: ...edding(config.prompt_encoder_config)         self.vision_encoder = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_edgetam.py_docs.md)

### `vision_hidden_states`

Occurrences: 7

Context: ...hape `(batch_size, channels, height, width)`.     vision_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_edgetam.py_docs.md)

### `vision_outputs`

Occurrences: 5

Context: ...ghts from the vision encoder.         """         vision_outputs: EdgeTamVisionEncoderOutput = self.vision_encoder...

[View in documentation](modeling_edgetam.py_docs.md)

### `window_size`

Occurrences: 2

Context: ...atTensor` of shape `(batch_size, output_channels, window_size, window_size)`):             Image embeddings, th...

[View in documentation](modeling_edgetam.py_docs.md)

### `x_embed`

Occurrences: 9

Context: ...ype)         y_embed = not_mask.cumsum(1)         x_embed = not_mask.cumsum(2)         if self.normalize:  ...

[View in documentation](modeling_edgetam.py_docs.md)

### `y_embed`

Occurrences: 9

Context: ...ool)         not_mask = (~mask).to(dtype)         y_embed = not_mask.cumsum(1)         x_embed = not_mask.c...

[View in documentation](modeling_edgetam.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...0,             point_embedding,             torch.zeros_like(point_embedding),         )          # Add point ...

[View in documentation](modeling_edgetam.py_docs.md)

