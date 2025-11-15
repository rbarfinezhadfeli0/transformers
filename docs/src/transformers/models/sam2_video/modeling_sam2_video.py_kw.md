# Keywords: modeling_sam2_video.py

**File**: `src/transformers/models/sam2_video/modeling_sam2_video.py`
**Keywords extracted**: 553

---

## Keyword Index

### `ACT2FN`

Occurrences: 7

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_sam2_video.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...ort BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...utRecorder, TransformersKwargs from ..auto import AutoModel from .configuration_sam2_video import Sam2VideoCo...

[View in documentation](modeling_sam2_video.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ns import OrderedDict from collections.abc import Callable, Iterator from dataclasses import dataclass from ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `ConvNeXt`

Occurrences: 1

Context: ...rom ConvNext (https://github.com/facebookresearch/ConvNeXt) class Sam2VideoMemoryFuserCXBlock(GradientCheckp...

[View in documentation](modeling_sam2_video.py_docs.md)

### `ConvNext`

Occurrences: 1

Context: ...    return normed_output   # Lightly adapted from ConvNext (https://github.com/facebookresearch/ConvNeXt) cl...

[View in documentation](modeling_sam2_video.py_docs.md)

### `DetrSinePositionEmbedding`

Occurrences: 1

Context: ...riginal implementation, also practically equal to DetrSinePositionEmbedding class Sam2VideoPositionEmbeddingSine(nn.Module): ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...2FN from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_sam2_video.py_docs.md)

### `FloatTensor`

Occurrences: 68

Context: ...state and cache.      Args:         video (`torch.FloatTensor`, *optional*):             The video to process. ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_sam2_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2025 The Meta AI Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_sam2_video.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...f.cache.clear_all()   class Sam2VideoLayerNorm(nn.LayerNorm):     r"""LayerNorm that supports two data format...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Llama`

Occurrences: 1

Context: ...of the hidden dims of the input. Differerent from Llama Half-Tensor Rotation.      This is an optimized v...

[View in documentation](modeling_sam2_video.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...sor] = None,         input_labels: Optional[torch.LongTensor] = None,         input_boxes: Optional[torch.Floa...

[View in documentation](modeling_sam2_video.py_docs.md)

### `MemDim`

Occurrences: 2

Context: ...ral_positional_encoding shape: (NumMaskMem, 1, 1, MemDim)             combined_memory_pos_embed = (       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ..._compatible_method_lru_cache from ...utils import ModelOutput, auto_docstring from ...utils.generic import Outp...

[View in documentation](modeling_sam2_video.py_docs.md)

### `ModuleList`

Occurrences: 6

Context: ...(hidden_dim, output_dim)         self.layers = nn.ModuleList([nn.Linear(hidden_dim, hidden_dim) for _ in range...

[View in documentation](modeling_sam2_video.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...nnels_last", "channels_first"]:             raise NotImplementedError(f"Unsupported data format: {data_format}")       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `NumMaskMem`

Occurrences: 1

Context: ... self.memory_temporal_positional_encoding shape: (NumMaskMem, 1, 1, MemDim)             combined_memory_pos_em...

[View in documentation](modeling_sam2_video.py_docs.md)

### `OrderedDict`

Occurrences: 3

Context: ...the License.  import math from collections import OrderedDict from collections.abc import Callable, Iterator fr...

[View in documentation](modeling_sam2_video.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...tput, auto_docstring from ...utils.generic import OutputRecorder, TransformersKwargs from ..auto import AutoModel ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_sam2_video.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...bfloat16 (or float16) to float32         # (older PyTorch versions before 2.1 don't support `interpolate` o...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoAttention`

Occurrences: 5

Context: ...s()      return attn_output, attn_weights   class Sam2VideoAttention(nn.Module):     """     SAM2_VIDEO's attention la...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoConfig`

Occurrences: 12

Context: ...t AutoModel from .configuration_sam2_video import Sam2VideoConfig, Sam2VideoMaskDecoderConfig, Sam2VideoPromptEncod...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoFeedForward`

Occurrences: 6

Context: ...LayerNorm(config.hidden_size)          self.mlp = Sam2VideoFeedForward(             config.hidden_size, config.mlp_dim, ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoImageSegmentationOutput`

Occurrences: 5

Context: ...e class for the Sam2Video model's output.") class Sam2VideoImageSegmentationOutput(ModelOutput):     r"""     iou_scores (`torch.Flo...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoInferenceCache`

Occurrences: 2

Context: ...coderConfig, Sam2VideoPromptEncoderConfig   class Sam2VideoInferenceCache:     """Cache for vision features and model const...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoInferenceSession`

Occurrences: 13

Context: ..."""         self._vision_features.clear()   class Sam2VideoInferenceSession:     r"""     Manages video inference session par...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoLayerNorm`

Occurrences: 6

Context: ...nputs = []         self.cache.clear_all()   class Sam2VideoLayerNorm(nn.LayerNorm):     r"""LayerNorm that supports tw...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoMaskDecoder`

Occurrences: 2

Context: ...ttn(queries)         return queries, keys   class Sam2VideoMaskDecoder(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoMaskDownSampler`

Occurrences: 2

Context: ...activation(self.layer_norm(self.conv(x)))   class Sam2VideoMaskDownSampler(nn.Module):     """     Progressively downsample ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoMaskDownSamplerLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Sam2VideoMaskDownSamplerLayer(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoMaskEmbedding`

Occurrences: 2

Context: ...inates), torch.cos(coordinates)], dim=-1)   class Sam2VideoMaskEmbedding(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoMemoryAttention`

Occurrences: 2

Context: ...lf.dropout3(query)         return queries   class Sam2VideoMemoryAttention(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoMemoryAttentionLayer`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Sam2VideoMemoryAttentionLayer(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoMemoryEncoder`

Occurrences: 2

Context: ...  x = self.final_conv(x)         return x   class Sam2VideoMemoryEncoder(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoMemoryFuser`

Occurrences: 2

Context: ...idden_states         return hidden_states   class Sam2VideoMemoryFuser(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoMemoryFuserCXBlock`

Occurrences: 3

Context: ...mbedding_parameter)         if isinstance(module, Sam2VideoMemoryFuserCXBlock):             if module.scale is not None:       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoModel`

Occurrences: 5

Context: ...pscaled to the original image size. Only used for Sam2VideoModel.     object_pointer (`torch.FloatTensor` of shape...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoPositionEmbeddingSine`

Occurrences: 2

Context: ...ctically equal to DetrSinePositionEmbedding class Sam2VideoPositionEmbeddingSine(nn.Module):     """     This is a more standard v...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoPositionalEmbedding`

Occurrences: 3

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class Sam2VideoPositionalEmbedding(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoPreTrainedModel`

Occurrences: 3

Context: ...idx: Optional[int] = None   @auto_docstring class Sam2VideoPreTrainedModel(PreTrainedModel):     config_class = Sam2VideoCon...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoPromptEncoder`

Occurrences: 2

Context: ...n_states)         return dense_embeddings   class Sam2VideoPromptEncoder(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoRoPEAttention`

Occurrences: 3

Context: ...2)     return q_embed.type_as(q), k_embed   class Sam2VideoRoPEAttention(nn.Module):     """Attention with rotary position...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoSegmentationOutput`

Occurrences: 5

Context: ...="Base class for the Sam2 model's output.") class Sam2VideoSegmentationOutput(ModelOutput):     r"""     pred_masks (`torch.Flo...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoTwoWayAttentionBlock`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class Sam2VideoTwoWayAttentionBlock(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoTwoWayTransformer`

Occurrences: 2

Context: ...eturn sparse_embeddings, dense_embeddings   class Sam2VideoTwoWayTransformer(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoVisionEncoderOutput`

Occurrences: 2

Context: ...e class for the vision encoder's outputs.") class Sam2VideoVisionEncoderOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Sam2VideoVisionRotaryEmbedding`

Occurrences: 2

Context: ...                init.zeros_(module.scale)   class Sam2VideoVisionRotaryEmbedding(nn.Module):     """     Vision Rotary Position Em...

[View in documentation](modeling_sam2_video.py_docs.md)

### `SeqLen`

Occurrences: 4

Context: ... if self.num_maskmem == 0:             # Permute (SeqLen, Batch, Channels) -> (Batch, Channels, SeqLen) th...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Tensor`

Occurrences: 138

Context: ...import torch.nn.functional as F from torch import Tensor from tqdm import tqdm  from ... import initializa...

[View in documentation](modeling_sam2_video.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ...ring from ...utils.generic import OutputRecorder, TransformersKwargs from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import compile_compatible_m...

[View in documentation](modeling_sam2_video.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...ot None and normalize is False:             raise ValueError("normalize should be True if scale is passed")   ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `__init__`

Occurrences: 42

Context: ... vision features and model constants."""      def __init__(         self,         inference_device: Union[to...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_build_memory_attention_inputs`

Occurrences: 2

Context: ... temporal_positions_and_previous_outputs      def _build_memory_attention_inputs(         self,         temporal_positions_and_pre...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_dynamic_multimask_via_stability`

Occurrences: 2

Context: ... = slice(0, 1)             masks, iou_pred = self._dynamic_multimask_via_stability(masks, iou_pred)         else:             mask_s...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_embed_boxes`

Occurrences: 2

Context: ...eeze(-1)          return point_embedding      def _embed_boxes(self, boxes: torch.Tensor) -> torch.Tensor:      ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_embed_points`

Occurrences: 2

Context: ...ed = nn.Embedding(1, config.hidden_size)      def _embed_points(self, points: torch.Tensor, labels: torch.Tensor,...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_encode_new_memory`

Occurrences: 2

Context: ...         maskmem_features, maskmem_pos_enc = self._encode_new_memory(                 current_vision_feats=current_vis...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_gather_memory_frame_outputs`

Occurrences: 2

Context: ...eatures + [backbone_features],         )      def _gather_memory_frame_outputs(         self,         inference_session: Sam2Vid...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_get_object_pointers`

Occurrences: 2

Context: ...ory_positional_embeddings_to_concatenate      def _get_object_pointers(         self,         inference_session: Sam2Vid...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_get_stability_scores`

Occurrences: 2

Context: ...red, sam_tokens_out, object_score_logits      def _get_stability_scores(self, mask_logits):         """         Compute s...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_prepare_memory_conditioned_features`

Occurrences: 2

Context: ...ject_pointers, object_pointers_pos_embed      def _prepare_memory_conditioned_features(         self,         inference_session: Sam2Vid...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_prepare_vision_features`

Occurrences: 2

Context: ...hidden_states, vision_outputs.attentions      def _prepare_vision_features(         self,         inference_session: Sam2Vid...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_process_object_pointers`

Occurrences: 2

Context: ...inter_tokens, max_object_pointers_to_use      def _process_object_pointers(         self,         temporal_offsets: list[int...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_run_single_frame_inference`

Occurrences: 2

Context: ...emove(obj_id)                  current_out = self._run_single_frame_inference(                     inference_session=inference_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_single_frame_forward`

Occurrences: 3

Context: ...  return vision_feats, vision_pos_embeds      def _single_frame_forward(         self,         pixel_values: Optional[tor...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_use_mask_as_output`

Occurrences: 3

Context: ..._attentions=vision_attentions,         )      def _use_mask_as_output(         self,         backbone_features: torch.T...

[View in documentation](modeling_sam2_video.py_docs.md)

### `_use_multimask`

Occurrences: 2

Context: ...)         return conditioned_feature_map      def _use_multimask(self, is_init_cond_frame: bool, point_inputs: Opt...

[View in documentation](modeling_sam2_video.py_docs.md)

### `add_mask_inputs`

Occurrences: 1

Context: ...ts_per_obj[obj_idx].pop(frame_idx, None)      def add_mask_inputs(self, obj_idx: int, frame_idx: int, inputs: torch...

[View in documentation](modeling_sam2_video.py_docs.md)

### `add_new_frame`

Occurrences: 2

Context: ...eturn value      # Video frame management     def add_new_frame(self, pixel_values: torch.Tensor, frame_idx: Opti...

[View in documentation](modeling_sam2_video.py_docs.md)

### `add_point_inputs`

Occurrences: 1

Context: ...  # Input management with device handling     def add_point_inputs(self, obj_idx: int, frame_idx: int, inputs: dict)...

[View in documentation](modeling_sam2_video.py_docs.md)

### `align_corners`

Occurrences: 3

Context: ...ompt_encoder.mask_input_size,                     align_corners=False,                     mode="bilinear",      ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `all_iou_scores`

Occurrences: 3

Context: ...ic_multimask_via_stability(self, all_mask_logits, all_iou_scores):         """         When outputting a single ma...

[View in documentation](modeling_sam2_video.py_docs.md)

### `all_mask_logits`

Occurrences: 3

Context: ...s      def _dynamic_multimask_via_stability(self, all_mask_logits, all_iou_scores):         """         When output...

[View in documentation](modeling_sam2_video.py_docs.md)

### `all_pred_masks`

Occurrences: 3

Context: ...      if len(pred_masks_per_obj) > 1:             all_pred_masks = torch.cat(pred_masks_per_obj, dim=0)         el...

[View in documentation](modeling_sam2_video.py_docs.md)

### `apply_rotary_pos_emb_2d`

Occurrences: 2

Context: ...mplex tensors in the original implementation. def apply_rotary_pos_emb_2d(     q: torch.Tensor,     k: torch.Tensor,     co...

[View in documentation](modeling_sam2_video.py_docs.md)

### `area_i`

Occurrences: 2

Context: ... = self.dynamic_multimask_stability_delta         area_i = torch.sum(mask_logits > stability_delta, dim=-1...

[View in documentation](modeling_sam2_video.py_docs.md)

### `area_u`

Occurrences: 3

Context: ...logits > stability_delta, dim=-1).float()         area_u = torch.sum(mask_logits > -stability_delta, dim=-...

[View in documentation](modeling_sam2_video.py_docs.md)

### `attention_downsample_rate`

Occurrences: 2

Context: ...per().__init__()         downsample_rate = config.attention_downsample_rate if downsample_rate is None else downsample_rate  ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...(value).view(*new_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_sam2_video.py_docs.md)

### `attention_mask`

Occurrences: 5

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `attention_similarity`

Occurrences: 16

Context: ...orch.Tensor,         value: torch.Tensor,         attention_similarity: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_sam2_video.py_docs.md)

### `attn_out`

Occurrences: 9

Context: ...ery = queries + query_point_embedding             attn_out, _ = self.self_attn(query=query, key=query, value...

[View in documentation](modeling_sam2_video.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_sam2_video.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_sam2_video.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...ethod_lru_cache from ...utils import ModelOutput, auto_docstring from ...utils.generic import OutputRecorder, Tran...

[View in documentation](modeling_sam2_video.py_docs.md)

### `backbone_feature_sizes`

Occurrences: 8

Context: ...fig.vision_config.num_feature_levels         self.backbone_feature_sizes = config.vision_config.backbone_feature_sizes    ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `backbone_features`

Occurrences: 8

Context: ...   def _use_mask_as_output(         self,         backbone_features: torch.Tensor,         high_res_features: list[to...

[View in documentation](modeling_sam2_video.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...nedModel):     config_class = Sam2VideoConfig     base_model_prefix = "sam2_video"     main_input_name = "pixel_value...

[View in documentation](modeling_sam2_video.py_docs.md)

### `batch_inds`

Occurrences: 4

Context: ...ds = torch.argmax(iou_scores, dim=-1)             batch_inds = torch.arange(batch_size, device=high_res_multim...

[View in documentation](modeling_sam2_video.py_docs.md)

### `batch_size`

Occurrences: 75

Context: .... channels_last corresponds to inputs with shape (batch_size, height,     width, channels) while channels_firs...

[View in documentation](modeling_sam2_video.py_docs.md)

### `best_iou_inds`

Occurrences: 4

Context: ...ion (with the highest IoU estimation)             best_iou_inds = torch.argmax(iou_scores, dim=-1)             ba...

[View in documentation](modeling_sam2_video.py_docs.md)

### `best_multimask_iou_scores`

Occurrences: 2

Context: ..._scores_inds_expanded)  # [B, P, 1, H, W]         best_multimask_iou_scores = torch.gather(multimask_iou_scores, 2, best_scor...

[View in documentation](modeling_sam2_video.py_docs.md)

### `best_multimask_logits`

Occurrences: 2

Context: ...(-2), multimask_logits.size(-1)         )         best_multimask_logits = torch.gather(multimask_logits, 2, best_scores_i...

[View in documentation](modeling_sam2_video.py_docs.md)

### `best_scores_inds`

Occurrences: 3

Context: ...ask_iou_scores = all_iou_scores[:, :, 1:]         best_scores_inds = torch.argmax(multimask_iou_scores, dim=-1)  # [...

[View in documentation](modeling_sam2_video.py_docs.md)

### `best_scores_inds_expanded`

Occurrences: 4

Context: ...x(multimask_iou_scores, dim=-1)  # [B, P]         best_scores_inds_expanded = best_scores_inds.unsqueeze(-1).unsqueeze(-1).un...

[View in documentation](modeling_sam2_video.py_docs.md)

### `both`

Occurrences: 3

Context: ...     Embeds different types of prompts, returning both sparse and dense embeddings.          Args:      ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `box_embeddings`

Occurrences: 3

Context: ...    batch_size = input_boxes.shape[0]             box_embeddings = self._embed_boxes(input_boxes)             if s...

[View in documentation](modeling_sam2_video.py_docs.md)

### `cache_vision_features`

Occurrences: 2

Context: ...size          self._vision_features = {}      def cache_vision_features(self, frame_idx: int, features: dict):         ""...

[View in documentation](modeling_sam2_video.py_docs.md)

### `cached_features`

Occurrences: 3

Context: ...        # Check if features are cached         if cached_features := inference_session.cache.get_vision_features(fr...

[View in documentation](modeling_sam2_video.py_docs.md)

### `channels_first`

Occurrences: 9

Context: ...orts two data formats: channels_last (default) or channels_first.     The ordering of the dimensions in the inputs...

[View in documentation](modeling_sam2_video.py_docs.md)

### `channels_last`

Occurrences: 4

Context: ...    r"""LayerNorm that supports two data formats: channels_last (default) or channels_first.     The ordering of ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `clear_all`

Occurrences: 2

Context: ... moved[key] = value         return moved      def clear_all(self):         """Clear all cached data."""      ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `collections`

Occurrences: 2

Context: ... limitations under the License.  import math from collections import OrderedDict from collections.abc import Ca...

[View in documentation](modeling_sam2_video.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ort math from collections import OrderedDict from collections.abc import Callable, Iterator from dataclasses import...

[View in documentation](modeling_sam2_video.py_docs.md)

### `combined_memory`

Occurrences: 2

Context: ... memories and their positional embeddings         combined_memory = torch.cat(memories_to_concatenate, dim=0)      ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `combined_memory_pos_embed`

Occurrences: 2

Context: ...ing shape: (NumMaskMem, 1, 1, MemDim)             combined_memory_pos_embed = (                 spatial_memory_pos_embed + se...

[View in documentation](modeling_sam2_video.py_docs.md)

### `combined_memory_positional_embeddings`

Occurrences: 2

Context: ...torch.cat(memories_to_concatenate, dim=0)         combined_memory_positional_embeddings = torch.cat(memory_positional_embeddings_to_conca...

[View in documentation](modeling_sam2_video.py_docs.md)

### `compile_compatible_method_lru_cache`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import compile_compatible_method_lru_cache from ...utils import ModelOutput, auto_docstring ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `cond_frame_outputs`

Occurrences: 7

Context: ...elf.output_dict_per_obj[obj_idx] = {             "cond_frame_outputs": {},             "non_cond_frame_outputs": {},  ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `conditioned_feature_map`

Occurrences: 4

Context: ...e to (Batch, Channels, Height, Width)             conditioned_feature_map = conditioned_feature_map_flat.permute(1, 2, 0).v...

[View in documentation](modeling_sam2_video.py_docs.md)

### `conditioned_feature_map_flat`

Occurrences: 4

Context: ...s has shape (SeqLen, Batch, Channels)             conditioned_feature_map_flat = current_vision_features + self.no_memory_embedd...

[View in documentation](modeling_sam2_video.py_docs.md)

### `conditioning`

Occurrences: 18

Context: ...tioning_frame (bool): Whether the output is for a conditioning frame.         """         storage_key = "cond_fr...

[View in documentation](modeling_sam2_video.py_docs.md)

### `conditioning_outputs`

Occurrences: 6

Context: ... is the case in the original checkpoints)         conditioning_outputs = inference_session.output_dict_per_obj[obj_idx][...

[View in documentation](modeling_sam2_video.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ss Sam2VideoPreTrainedModel(PreTrainedModel):     config_class = Sam2VideoConfig     base_model_prefix = "sam2_v...

[View in documentation](modeling_sam2_video.py_docs.md)

### `corner_embedding`

Occurrences: 6

Context: ..., (0, 0, 0, 1), mode="constant", value=0)         corner_embedding = self.shared_embedding(coords, (self.input_image...

[View in documentation](modeling_sam2_video.py_docs.md)

### `cos_k`

Occurrences: 3

Context: ...t_factor = k_rot.shape[-2] // q.shape[-2]         cos_k = cos.repeat(1, 1, repeat_factor, 1)         sin_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `cross_attn_image`

Occurrences: 2

Context: ...ttn = Sam2VideoRoPEAttention(config)         self.cross_attn_image = Sam2VideoRoPEAttention(config, kv_in_dim=64, ro...

[View in documentation](modeling_sam2_video.py_docs.md)

### `cross_attn_image_to_token`

Occurrences: 2

Context: ...4 = nn.LayerNorm(config.hidden_size)         self.cross_attn_image_to_token = Sam2VideoAttention(config)          self.skip_f...

[View in documentation](modeling_sam2_video.py_docs.md)

### `cross_attn_token_to_image`

Occurrences: 2

Context: ... = nn.LayerNorm(config.hidden_size)          self.cross_attn_token_to_image = Sam2VideoAttention(config)         self.layer_n...

[View in documentation](modeling_sam2_video.py_docs.md)

### `current_feature_map`

Occurrences: 2

Context: ...ight * Width for the last feature map             current_feature_map = current_vision_features.permute(1, 2, 0).view( ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `current_mlp`

Occurrences: 2

Context: ...for i in range(self.num_mask_tokens):             current_mlp = self.output_hypernetworks_mlps[i]             h...

[View in documentation](modeling_sam2_video.py_docs.md)

### `current_out`

Occurrences: 6

Context: ...j_with_new_inputs.remove(obj_id)                  current_out = self._run_single_frame_inference(              ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `current_vision_feats`

Occurrences: 10

Context: ...        # Retrieve correct image features         current_vision_feats, current_vision_pos_embeds = self._prepare_vision...

[View in documentation](modeling_sam2_video.py_docs.md)

### `current_vision_features`

Occurrences: 13

Context: ...g=config)      def forward(         self,         current_vision_features: torch.Tensor,         memory: torch.Tensor,     ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `current_vision_pos_embeds`

Occurrences: 2

Context: ...rect image features         current_vision_feats, current_vision_pos_embeds = self._prepare_vision_features(             infe...

[View in documentation](modeling_sam2_video.py_docs.md)

### `current_vision_position_embeddings`

Occurrences: 5

Context: ...rch.Tensor,         memory: torch.Tensor,         current_vision_position_embeddings: Optional[Tensor] = None,         memory_posision...

[View in documentation](modeling_sam2_video.py_docs.md)

### `current_vision_positional_embeddings`

Occurrences: 4

Context: ...rent_vision_features: list[torch.Tensor],         current_vision_positional_embeddings: list[torch.Tensor],         num_total_frames: in...

[View in documentation](modeling_sam2_video.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...return hidden_states   @dataclass @auto_docstring(custom_intro="Base class for the Sam2Video model's output.") c...

[View in documentation](modeling_sam2_video.py_docs.md)

### `data_format`

Occurrences: 11

Context: ...def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwargs):         super().__ini...

[View in documentation](modeling_sam2_video.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...import Callable, Iterator from dataclasses import dataclass from typing import Any, Optional, Union  import n...

[View in documentation](modeling_sam2_video.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...om collections.abc import Callable, Iterator from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_sam2_video.py_docs.md)

### `dense_embeddings`

Occurrences: 7

Context: ...n_states = self.activation(hidden_states)         dense_embeddings = self.conv3(hidden_states)         return dense_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `dense_prompt_embeddings`

Occurrences: 4

Context: ...  sparse_prompt_embeddings: torch.Tensor,         dense_prompt_embeddings: torch.Tensor,         multimask_output: bool,   ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ...oConfig):         super().__init__()         self.depthwise_conv = nn.Conv2d(             config.memory_fuser_embe...

[View in documentation](modeling_sam2_video.py_docs.md)

### `device_inputs`

Occurrences: 4

Context: ...nputs with automatic device placement."""         device_inputs = {}         for key, value in inputs.items():   ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `different`

Occurrences: 4

Context: ...le key tensor - may need to repeat frequencies if different sequence length     if repeat_freqs_k and k_rot.s...

[View in documentation](modeling_sam2_video.py_docs.md)

### `dim_t`

Occurrences: 9

Context: ... (x_embed[:, :, -1:] + eps) * self.scale          dim_t = torch.arange(self.num_pos_feats, dtype=torch.in...

[View in documentation](modeling_sam2_video.py_docs.md)

### `downsample_rate`

Occurrences: 6

Context: ...  values.     """      def __init__(self, config, downsample_rate=None):         super().__init__()         downsam...

[View in documentation](modeling_sam2_video.py_docs.md)

### `dropout_p`

Occurrences: 2

Context: ...  self.rope_k_repeat = rope_k_repeat         self.dropout_p = config.memory_attention_rope_dropout      def f...

[View in documentation](modeling_sam2_video.py_docs.md)

### `dynamic_multimask_stability_delta`

Occurrences: 3

Context: ...nfig.dynamic_multimask_via_stability         self.dynamic_multimask_stability_delta = config.dynamic_multimask_stability_delta       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `dynamic_multimask_stability_thresh`

Occurrences: 3

Context: ...ig.dynamic_multimask_stability_delta         self.dynamic_multimask_stability_thresh = config.dynamic_multimask_stability_thresh      ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `dynamic_multimask_via_stability`

Occurrences: 3

Context: ...idden_size, self.hidden_size, 1, 3)          self.dynamic_multimask_via_stability = config.dynamic_multimask_via_stability         ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...m=3).permute(0, 3, 1, 2)         return pos   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `earlier`

Occurrences: 1

Context: ...       # e.g. in demo where such logits come from earlier interaction instead of correction sampling       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `eligible_conditioning_outputs`

Occurrences: 3

Context: ...ct_per_obj[obj_idx]["cond_frame_outputs"]         eligible_conditioning_outputs = conditioning_outputs         if not self.traini...

[View in documentation](modeling_sam2_video.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...me factor.     In the end, we linearly project to embed_dim channels.     """      def __init__(self, config:...

[View in documentation](modeling_sam2_video.py_docs.md)

### `enable_occlusion_spatial_embedding`

Occurrences: 1

Context: ...None  # compatibility with Sam2         if config.enable_occlusion_spatial_embedding:             self.occlusion_spatial_embedding_par...

[View in documentation](modeling_sam2_video.py_docs.md)

### `enable_temporal_pos_encoding_for_object_pointers`

Occurrences: 2

Context: ..._dim, self.hidden_dim, 3)          if self.config.enable_temporal_pos_encoding_for_object_pointers:             # a linear projection on temporal po...

[View in documentation](modeling_sam2_video.py_docs.md)

### `end_frame_idx`

Occurrences: 4

Context: ...rack = num_frames         if reverse:             end_frame_idx = max(start_frame_idx - max_frame_num_to_track, 0...

[View in documentation](modeling_sam2_video.py_docs.md)

### `end_x`

Occurrences: 4

Context: ...n must be divisible by 4 for axial RoPE")         end_x, end_y = config.memory_attention_rope_feat_sizes ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `end_y`

Occurrences: 2

Context: ...be divisible by 4 for axial RoPE")         end_x, end_y = config.memory_attention_rope_feat_sizes        ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `expand_as`

Occurrences: 3

Context: ...dding[:, :, 2, :] = self.not_a_point_embed.weight.expand_as(corner_embedding[:, :, 2, :])         return corn...

[View in documentation](modeling_sam2_video.py_docs.md)

### `feat_size`

Occurrences: 4

Context: ...      feat.permute(1, 2, 0).view(batch_size, -1, *feat_size)             for feat, feat_size in zip(feature_m...

[View in documentation](modeling_sam2_video.py_docs.md)

### `feature_map`

Occurrences: 2

Context: ...flatten NxCxHxW to HWxNxC         feature_maps = [feature_map.flatten(2).permute(2, 0, 1) for feature_map in fe...

[View in documentation](modeling_sam2_video.py_docs.md)

### `feature_map_position_embedding`

Occurrences: 2

Context: ... feature_maps_position_embeddings = [             feature_map_position_embedding.flatten(2).permute(2, 0, 1)             for featu...

[View in documentation](modeling_sam2_video.py_docs.md)

### `feature_maps`

Occurrences: 19

Context: ...       batch_size = pixel_values.shape[0]         feature_maps, _, _, _ = self.get_image_features(pixel_values, ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `feature_maps_position_embeddings`

Occurrences: 5

Context: ...ure maps from different levels.                 - feature_maps_position_embeddings (`list[torch.Tensor]`): List of positional embedd...

[View in documentation](modeling_sam2_video.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...r = Sam2VideoMaskDownSampler(config)         self.feature_projection = nn.Conv2d(hidden_size, hidden_size, kernel_size...

[View in documentation](modeling_sam2_video.py_docs.md)

### `final_attn_token_to_image`

Occurrences: 2

Context: ...fig, skip_first_layer_pe=(i == 0)))          self.final_attn_token_to_image = Sam2VideoAttention(config)         self.layer_n...

[View in documentation](modeling_sam2_video.py_docs.md)

### `final_conv`

Occurrences: 2

Context: ...     mask_in_chans = mask_out_chans          self.final_conv = nn.Conv2d(mask_out_chans, config.mask_downsampl...

[View in documentation](modeling_sam2_video.py_docs.md)

### `flattened_indices`

Occurrences: 3

Context: ...sition indices for axial rotary embedding         flattened_indices = torch.arange(end_x * end_y, dtype=torch.long)  ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `forward`

Occurrences: 25

Context: ...)         self.data_format = data_format      def forward(self, features: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `fpn_hidden_size`

Occurrences: 2

Context: ...es         self.hidden_dim = config.vision_config.fpn_hidden_size         self.no_memory_embedding = torch.nn.Param...

[View in documentation](modeling_sam2_video.py_docs.md)

### `fpn_hidden_states`

Occurrences: 4

Context: ...at the output of the last layer of the model.     fpn_hidden_states (`tuple(torch.FloatTensor)`):         Tuple of `t...

[View in documentation](modeling_sam2_video.py_docs.md)

### `fpn_position_encoding`

Occurrences: 3

Context: ...e maps from the Feature Pyramid Network neck.     fpn_position_encoding (`tuple(torch.FloatTensor)`):         Tuple of `t...

[View in documentation](modeling_sam2_video.py_docs.md)

### `frame`

Occurrences: 48

Context: ...tures_cache_size:             # remove the oldest frame             self._vision_features.pop(min(self._v...

[View in documentation](modeling_sam2_video.py_docs.md)

### `frame_idx`

Occurrences: 75

Context: ...eatures = {}      def cache_vision_features(self, frame_idx: int, features: dict):         """Cache vision fe...

[View in documentation](modeling_sam2_video.py_docs.md)

### `frames_tracked_per_obj`

Occurrences: 6

Context: ...       self.output_dict_per_obj = {}         self.frames_tracked_per_obj = {}          # Session state flags         self....

[View in documentation](modeling_sam2_video.py_docs.md)

### `frames_with_inputs`

Occurrences: 3

Context: ... the earliest frame with input points             frames_with_inputs = [                 frame_idx                 for...

[View in documentation](modeling_sam2_video.py_docs.md)

### `freqs_x`

Occurrences: 2

Context: ...ed_indices, end_x, rounding_mode="floor")         freqs_x = torch.outer(x_positions, freqs).float()        ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `freqs_y`

Occurrences: 2

Context: ...= torch.outer(x_positions, freqs).float()         freqs_y = torch.outer(y_positions, freqs).float()        ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `from`

Occurrences: 62

Context: ...#           This file was automatically generated from src/transformers/models/sam2_video/modular_sam2_v...

[View in documentation](modeling_sam2_video.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...r_config)         self.vision_encoder = AutoModel.from_config(config.vision_config)         self.prompt_encoder...

[View in documentation](modeling_sam2_video.py_docs.md)

### `get_1d_sine_pe`

Occurrences: 2

Context: ... for missing objects NO_OBJ_SCORE = -1024.0   def get_1d_sine_pe(pos_inds, dim, temperature=10000):     """     Ge...

[View in documentation](modeling_sam2_video.py_docs.md)

### `get_frame`

Occurrences: 2

Context: ...= pixel_values          return frame_idx      def get_frame(self, frame_idx: int) -> torch.Tensor:         ""...

[View in documentation](modeling_sam2_video.py_docs.md)

### `get_image_embeddings`

Occurrences: 2

Context: ...el x height x width      @torch.no_grad()     def get_image_embeddings(         self,         pixel_values: torch.FloatT...

[View in documentation](modeling_sam2_video.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...ues.shape[0]         feature_maps, _, _, _ = self.get_image_features(pixel_values, **kwargs)          # add no memory ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `get_image_wide_positional_embeddings`

Occurrences: 2

Context: ...lf.vision_encoder.get_input_embeddings()      def get_image_wide_positional_embeddings(self) -> torch.Tensor:         size = self.prompt...

[View in documentation](modeling_sam2_video.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...self.mem_dim))          self.post_init()      def get_input_embeddings(self):         return self.vision_encoder.get_inp...

[View in documentation](modeling_sam2_video.py_docs.md)

### `get_obj_num`

Occurrences: 3

Context: ...     return self._obj_idx_to_id[obj_idx]      def get_obj_num(self) -> int:         """Get the total number of ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `get_output`

Occurrences: 4

Context: ...y][frame_idx][output_key] = output_value      def get_output(         self,         obj_idx: int,         fram...

[View in documentation](modeling_sam2_video.py_docs.md)

### `get_prompt_embeddings`

Occurrences: 1

Context: ...rn image_embeddings      @torch.no_grad()     def get_prompt_embeddings(         self,         input_points: Optional[tor...

[View in documentation](modeling_sam2_video.py_docs.md)

### `get_vision_features`

Occurrences: 2

Context: ...elf._vision_features[frame_idx] = cached      def get_vision_features(self, frame_idx: int) -> Optional[dict]:         ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `has_cond_output`

Occurrences: 2

Context: ...inference_session.obj_with_new_inputs             has_cond_output = frame_idx in inference_session.output_dict_per_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `has_new_inputs`

Occurrences: 3

Context: ...erence_session.obj_idx_to_id(obj_idx)             has_new_inputs = obj_id in inference_session.obj_with_new_inputs...

[View in documentation](modeling_sam2_video.py_docs.md)

### `head_dim`

Occurrences: 12

Context: ...n_heads = config.num_attention_heads         self.head_dim = self.internal_dim // config.num_attention_heads...

[View in documentation](modeling_sam2_video.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...nels // 4         self.activation = ACT2FN[config.hidden_act]         self.conv1 = nn.Conv2d(1, self.mask_inpu...

[View in documentation](modeling_sam2_video.py_docs.md)

### `hidden_dim`

Occurrences: 15

Context: ...__(         self,         input_dim: int,         hidden_dim: int,         output_dim: int,         num_layers...

[View in documentation](modeling_sam2_video.py_docs.md)

### `hidden_size`

Occurrences: 62

Context: ...le_rate         self.config = config         self.hidden_size = config.hidden_size         self.internal_dim = ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `hidden_states`

Occurrences: 53

Context: ...id_output = sigmoid_output      def forward(self, hidden_states):         hidden_states = self.proj_in(hidden_sta...

[View in documentation](modeling_sam2_video.py_docs.md)

### `high`

Occurrences: 3

Context: ...ch.FloatTensor` (one for each feature level, from high to low resolution) of shape         `(batch_size,...

[View in documentation](modeling_sam2_video.py_docs.md)

### `high_res_features`

Occurrences: 7

Context: ...         backbone_features: torch.Tensor,         high_res_features: list[torch.Tensor],         mask_inputs: torch.T...

[View in documentation](modeling_sam2_video.py_docs.md)

### `high_res_masks`

Occurrences: 13

Context: ...      Attentions weights of the mask decoder.     high_res_masks (`torch.FloatTensor` of shape `(batch_size, point...

[View in documentation](modeling_sam2_video.py_docs.md)

### `high_res_multimasks`

Occurrences: 5

Context: ... 2.1 don't support `interpolate` on bf16)         high_res_multimasks = (             F.interpolate(                 lo...

[View in documentation](modeling_sam2_video.py_docs.md)

### `high_resolution_features`

Occurrences: 4

Context: ...h.Tensor,         multimask_output: bool,         high_resolution_features: list[torch.Tensor],         attention_similarity...

[View in documentation](modeling_sam2_video.py_docs.md)

### `hyper_in`

Occurrences: 2

Context: ...current_mlp(mask_tokens_out[:, :, i, :])]         hyper_in = torch.stack(hyper_in_list, dim=2)          _, n...

[View in documentation](modeling_sam2_video.py_docs.md)

### `hyper_in_list`

Occurrences: 3

Context: ...ale_conv2(upscaled_embedding) + feat_s0)          hyper_in_list: list[torch.Tensor] = []         for i in range(s...

[View in documentation](modeling_sam2_video.py_docs.md)

### `image_batch`

Occurrences: 2

Context: ... Compute features using image encoder             image_batch = inference_session.get_frame(frame_idx).unsqueez...

[View in documentation](modeling_sam2_video.py_docs.md)

### `image_embedding`

Occurrences: 1

Context: ...         raise ValueError("You have to specify an image_embedding")          image_embeddings = image_embeddings.fl...

[View in documentation](modeling_sam2_video.py_docs.md)

### `image_embedding_size`

Occurrences: 4

Context: ...nn.Embedding(1, config.hidden_size)          self.image_embedding_size = (config.image_size // config.patch_size, config...

[View in documentation](modeling_sam2_video.py_docs.md)

### `image_embeddings`

Occurrences: 40

Context: ...ct score, indicating if an object is present.     image_embeddings (`tuple(torch.FloatTensor)`):         The feature...

[View in documentation](modeling_sam2_video.py_docs.md)

### `image_positional_embeddings`

Occurrences: 16

Context: ...Tensor,         image_embeddings: Tensor,         image_positional_embeddings: Tensor,         attention_similarity: Tensor,   ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `image_size`

Occurrences: 17

Context: ... shape `(batch_size, point_batch_size, num_masks, image_size, image_size)`, *optional*):         The predicted...

[View in documentation](modeling_sam2_video.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...:     def __init__(self, config: Sam2VideoConfig, in_channels: int, out_channels: int):         super().__init_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `inference_device`

Occurrences: 15

Context: ...ants."""      def __init__(         self,         inference_device: Union[torch.device, str] = "cpu",         infere...

[View in documentation](modeling_sam2_video.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...       )         return prompt_output      @torch.inference_mode()     @auto_docstring(custom_intro="Propagate the...

[View in documentation](modeling_sam2_video.py_docs.md)

### `inference_session`

Occurrences: 42

Context: ...o frame.")     def forward(         self,         inference_session: Sam2VideoInferenceSession,         frame_idx: Op...

[View in documentation](modeling_sam2_video.py_docs.md)

### `inference_state_device`

Occurrences: 12

Context: ...device: Union[torch.device, str] = "cpu",         inference_state_device: Union[torch.device, str] = "cpu",         max_vi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...ort Tensor from tqdm import tqdm  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_sam2_video.py_docs.md)

### `input_boxes`

Occurrences: 19

Context: ...    input_labels: Optional[torch.Tensor],         input_boxes: Optional[torch.Tensor],         input_masks: Opt...

[View in documentation](modeling_sam2_video.py_docs.md)

### `input_coords`

Occurrences: 2

Context: ...ng", positional_embedding)      def forward(self, input_coords, input_shape=None):         """Positionally encod...

[View in documentation](modeling_sam2_video.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ....Module):     def __init__(         self,         input_dim: int,         hidden_dim: int,         output_dim...

[View in documentation](modeling_sam2_video.py_docs.md)

### `input_image_size`

Occurrences: 5

Context: ...fig.image_size // config.patch_size)         self.input_image_size = config.image_size          self.point_embed = n...

[View in documentation](modeling_sam2_video.py_docs.md)

### `input_labels`

Occurrences: 15

Context: ...ional[tuple[torch.Tensor, torch.Tensor]],         input_labels: Optional[torch.Tensor],         input_boxes: Opt...

[View in documentation](modeling_sam2_video.py_docs.md)

### `input_masks`

Occurrences: 20

Context: ...     input_boxes: Optional[torch.Tensor],         input_masks: Optional[torch.Tensor],     ) -> tuple[torch.Ten...

[View in documentation](modeling_sam2_video.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...2_video"     main_input_name = "pixel_values"     input_modalities = "video"     _supports_sdpa = True     _supports...

[View in documentation](modeling_sam2_video.py_docs.md)

### `input_points`

Occurrences: 23

Context: ...embedding      def forward(         self,         input_points: Optional[tuple[torch.Tensor, torch.Tensor]],    ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...l_embedding)      def forward(self, input_coords, input_shape=None):         """Positionally encode points that...

[View in documentation](modeling_sam2_video.py_docs.md)

### `internal_dim`

Occurrences: 12

Context: ...elf.hidden_size = config.hidden_size         self.internal_dim = config.hidden_size // downsample_rate         s...

[View in documentation](modeling_sam2_video.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ...= torch.outer(y_positions, freqs).float()         inv_freq = torch.cat([freqs_x, freqs_y], dim=-1)         i...

[View in documentation](modeling_sam2_video.py_docs.md)

### `iou_head_depth`

Occurrences: 1

Context: ...         self.num_mask_tokens,             config.iou_head_depth,             sigmoid_output=True,         )      ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 1

Context: ...             self.hidden_size,             config.iou_head_hidden_dim,             self.num_mask_tokens,             co...

[View in documentation](modeling_sam2_video.py_docs.md)

### `iou_pred`

Occurrences: 8

Context: ...      # Generate mask quality predictions         iou_pred = self.iou_prediction_head(iou_token_out)        ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `iou_prediction_head`

Occurrences: 2

Context: ...orks_mlps = nn.ModuleList(mlps_list)         self.iou_prediction_head = Sam2VideoFeedForward(             self.hidden_s...

[View in documentation](modeling_sam2_video.py_docs.md)

### `iou_scores`

Occurrences: 9

Context: ...mageSegmentationOutput(ModelOutput):     r"""     iou_scores (`torch.FloatTensor` of shape `(batch_size, point...

[View in documentation](modeling_sam2_video.py_docs.md)

### `iou_scores_out`

Occurrences: 2

Context: ...         best_multimask_logits,         )         iou_scores_out = torch.where(             is_stable.expand_as(si...

[View in documentation](modeling_sam2_video.py_docs.md)

### `iou_token`

Occurrences: 3

Context: ... = config.num_multimask_outputs + 1          self.iou_token = nn.Embedding(1, self.hidden_size)         self....

[View in documentation](modeling_sam2_video.py_docs.md)

### `iou_token_out`

Occurrences: 2

Context: ...mbedding,             **kwargs,         )         iou_token_out = point_embeddings[:, :, 1, :]         mask_token...

[View in documentation](modeling_sam2_video.py_docs.md)

### `is_causal`

Occurrences: 6

Context: ...  self.scaling = self.head_dim**-0.5         self.is_causal = False          self.q_proj = nn.Linear(self.hid...

[View in documentation](modeling_sam2_video.py_docs.md)

### `is_conditioning_frame`

Occurrences: 9

Context: ...tional[Union[torch.Tensor, dict]] = None,         is_conditioning_frame: bool = True,     ):         """         Store ou...

[View in documentation](modeling_sam2_video.py_docs.md)

### `is_init_cond_frame`

Occurrences: 14

Context: ...sks", is_conditioning_frame=True)                 is_init_cond_frame = True             else:                 # Defaul...

[View in documentation](modeling_sam2_video.py_docs.md)

### `is_initial_conditioning_frame`

Occurrences: 5

Context: ... in conditioning outputs cannot be empty when not is_initial_conditioning_frame"             )          # Store (temporal_positio...

[View in documentation](modeling_sam2_video.py_docs.md)

### `is_mask_from_pts`

Occurrences: 3

Context: ...=sam_outputs.object_score_logits,                 is_mask_from_pts=(point_inputs is not None or mask_inputs is not N...

[View in documentation](modeling_sam2_video.py_docs.md)

### `is_obj_appearing`

Occurrences: 9

Context: ...bedding,             **kwargs,         )          is_obj_appearing = object_score_logits > 0         # Mask used for...

[View in documentation](modeling_sam2_video.py_docs.md)

### `is_stable`

Occurrences: 3

Context: ...._get_stability_scores(singlemask_logits)         is_stable = stability_scores >= self.dynamic_multimask_stab...

[View in documentation](modeling_sam2_video.py_docs.md)

### `k_embed`

Occurrences: 8

Context: ...e-07 max diff and ~1e-09 avg diff for q_embed and k_embed from the original implementation, most likely due...

[View in documentation](modeling_sam2_video.py_docs.md)

### `k_pass`

Occurrences: 3

Context: ...        Rotated (q, k) tensors     """     k_rot, k_pass = k[..., : k.shape[-2] - num_k_exclude_rope, :], ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...self.hidden_size, self.internal_dim)         self.k_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `k_rot`

Occurrences: 6

Context: ...turns:         Rotated (q, k) tensors     """     k_rot, k_pass = k[..., : k.shape[-2] - num_k_exclude_ro...

[View in documentation](modeling_sam2_video.py_docs.md)

### `kernel_size`

Occurrences: 13

Context: ...       config.memory_fuser_embed_dim,             kernel_size=config.memory_fuser_kernel_size,             padd...

[View in documentation](modeling_sam2_video.py_docs.md)

### `key_point_embedding`

Occurrences: 7

Context: ...r,         query_point_embedding: Tensor,         key_point_embedding: Tensor,         attention_similarity: Tensor,   ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `kv_in_dim`

Occurrences: 7

Context: ...   self,         config: Sam2VideoConfig,         kv_in_dim: Optional[int] = None,         rope_k_repeat=Fals...

[View in documentation](modeling_sam2_video.py_docs.md)

### `lambda_is_obj_appearing`

Occurrences: 7

Context: ...elf.object_pointer_proj(sam_output_token)         lambda_is_obj_appearing = is_obj_appearing.to(object_pointer.dtype)      ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...deoVisionEncoderOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, heigh...

[View in documentation](modeling_sam2_video.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...ory_attention_num_layers)]         )         self.layer_norm = nn.LayerNorm(config.memory_attention_hidden_siz...

[View in documentation](modeling_sam2_video.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...             self.mask_input_channels, eps=config.layer_norm_eps, data_format="channels_first"         )         s...

[View in documentation](modeling_sam2_video.py_docs.md)

### `layer_norm_final_attn`

Occurrences: 2

Context: ...o_image = Sam2VideoAttention(config)         self.layer_norm_final_attn = nn.LayerNorm(config.hidden_size)      def forwa...

[View in documentation](modeling_sam2_video.py_docs.md)

### `low_res_masks`

Occurrences: 6

Context: ...icted low-resolution masks. This is an alias for `low_res_masks`. These masks need to be post-processed         b...

[View in documentation](modeling_sam2_video.py_docs.md)

### `low_res_multimasks`

Occurrences: 7

Context: ...       input_masks=input_masks,         )         low_res_multimasks, iou_scores, sam_output_tokens, object_score_logi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...eoConfig     base_model_prefix = "sam2_video"     main_input_name = "pixel_values"     input_modalities = "video"  ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_decoder`

Occurrences: 4

Context: ...tation = config._attn_implementation         self.mask_decoder = Sam2VideoMaskDecoder(config.mask_decoder_config...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_decoder_attentions`

Occurrences: 3

Context: ...      Attentions weights of the vision model.     mask_decoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_decoder_config`

Occurrences: 2

Context: ...inedModel subclass so we need this         config.mask_decoder_config._attn_implementation = config._attn_implementatio...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_downsample`

Occurrences: 2

Context: ... mask decoder to generate a pointer.         self.mask_downsample = torch.nn.Conv2d(1, 1, kernel_size=4, stride=4) ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_downsampler`

Occurrences: 2

Context: ...onfig.memory_encoder_output_channels         self.mask_downsampler = Sam2VideoMaskDownSampler(config)         self.f...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_downsampler_embed_dim`

Occurrences: 1

Context: ...elf.final_conv = nn.Conv2d(mask_out_chans, config.mask_downsampler_embed_dim, kernel_size=1)      def forward(self, x):       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_downsampler_hidden_act`

Occurrences: 2

Context: ...s_first")         self.activation = ACT2FN[config.mask_downsampler_hidden_act]      def forward(self, x):         return self.a...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_downsampler_kernel_size`

Occurrences: 1

Context: ...     out_channels,             kernel_size=config.mask_downsampler_kernel_size,             stride=config.mask_downsampler_strid...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_downsampler_padding`

Occurrences: 1

Context: ...sk_downsampler_stride,             padding=config.mask_downsampler_padding,         )         self.layer_norm = Sam2VideoLay...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_downsampler_stride`

Occurrences: 3

Context: ...ownsampler_kernel_size,             stride=config.mask_downsampler_stride,             padding=config.mask_downsampler_padd...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_downsampler_total_stride`

Occurrences: 1

Context: ...it__()          num_layers = int(math.log2(config.mask_downsampler_total_stride) // math.log2(config.mask_downsampler_stride))   ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_embed`

Occurrences: 2

Context: ...Sam2VideoPositionalEmbedding(config)         self.mask_embed = Sam2VideoMaskEmbedding(config)         self.no_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_for_mem`

Occurrences: 7

Context: ...           # binarize the mask logits             mask_for_mem = (pred_masks_high_res > 0).to(pred_masks_high_re...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_in_chans`

Occurrences: 4

Context: ...CT2FN[config.mask_downsampler_hidden_act]         mask_in_chans, mask_out_chans = 1, 1         for _ in range(num...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_input`

Occurrences: 2

Context: ...pointer         # In this method, we are treating mask_input as output, e.g. using it directly to create spati...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_input_channels`

Occurrences: 8

Context: ...rConfig):         super().__init__()         self.mask_input_channels = config.mask_input_channels // 4         self.ac...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_input_size`

Occurrences: 3

Context: ...fig.image_size // config.patch_size)         self.mask_input_size = (4 * config.image_size // config.patch_size, 4 ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_inputs`

Occurrences: 22

Context: ...              point_inputs = None                 mask_inputs = None                  if has_new_inputs:       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_inputs_float`

Occurrences: 3

Context: ... 20.0, -10.0  # sigmoid(-10.0)=4.5398e-05         mask_inputs_float = mask_inputs.to(backbone_features[0].dtype)     ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_inputs_per_obj`

Occurrences: 7

Context: ...      self.point_inputs_per_obj = {}         self.mask_inputs_per_obj = {}          # Persistent model outputs/history ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_logits`

Occurrences: 5

Context: ...score_logits      def _get_stability_scores(self, mask_logits):         """         Compute stability scores of...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_logits_out`

Occurrences: 2

Context: ...ltimask output upon low stability scores.         mask_logits_out = torch.where(             is_stable[..., None, N...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_out_chans`

Occurrences: 5

Context: ...sk_downsampler_hidden_act]         mask_in_chans, mask_out_chans = 1, 1         for _ in range(num_layers):       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_slice`

Occurrences: 8

Context: ...r output         if multimask_output:             mask_slice = slice(1, None)             masks = masks[:, :, ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_tokens`

Occurrences: 2

Context: ... = nn.Embedding(1, self.hidden_size)         self.mask_tokens = nn.Embedding(self.num_mask_tokens, self.hidden_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mask_tokens_out`

Occurrences: 3

Context: ..._token_out = point_embeddings[:, :, 1, :]         mask_tokens_out = point_embeddings[:, :, 2 : (2 + self.num_mask_t...

[View in documentation](modeling_sam2_video.py_docs.md)

### `maskmem_features`

Occurrences: 14

Context: ...s:             raise ValueError(                 "maskmem_features in conditioning outputs cannot be empty when not ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `maskmem_pos_enc`

Occurrences: 10

Context: ...     spatial_memory_pos_embed = prev_output_data["maskmem_pos_enc"].to(device, non_blocking=True)              # Ad...

[View in documentation](modeling_sam2_video.py_docs.md)

### `math`

Occurrences: 4

Context: ...ions and # limitations under the License.  import math from collections import OrderedDict from collecti...

[View in documentation](modeling_sam2_video.py_docs.md)

### `max_frame_num_to_track`

Occurrences: 6

Context: ...   start_frame_idx: Optional[int] = None,         max_frame_num_to_track: Optional[int] = None,         reverse: bool = Fa...

[View in documentation](modeling_sam2_video.py_docs.md)

### `max_object_pointers_in_encoder`

Occurrences: 2

Context: ...         max_object_pointers_to_use = self.config.max_object_pointers_in_encoder         else:             max_object_pointers_to_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `max_object_pointers_to_use`

Occurrences: 10

Context: ...      Tuple of (temporal_offsets, pointer_tokens, max_object_pointers_to_use).         """         temporal_position_sign_mult...

[View in documentation](modeling_sam2_video.py_docs.md)

### `max_temporal_diff`

Occurrences: 2

Context: ...ral_pos_encoding_for_object_pointers:             max_temporal_diff = float(max_object_pointers_to_use - 1)          ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `max_vision_features_cache_size`

Occurrences: 10

Context: ...device: Union[torch.device, str] = "cpu",         max_vision_features_cache_size: int = 1,     ):         self.inference_device = ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mem_dim`

Occurrences: 9

Context: ...on_config.fpn_hidden_size)         )         self.mem_dim = config.memory_encoder_output_channels         s...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memories_to_concatenate`

Occurrences: 7

Context: ...s frames.          Returns:             Tuple of (memories_to_concatenate, memory_positional_embeddings_to_concatenate).   ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_attention`

Occurrences: 2

Context: ... self.image_size = config.image_size         self.memory_attention = Sam2VideoMemoryAttention(config)         self.m...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_attention_downsample_rate`

Occurrences: 2

Context: ...ory_attention_hidden_size // (             config.memory_attention_downsample_rate * config.memory_attention_num_attention_heads    ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_attention_dropout`

Occurrences: 4

Context: ...en_size)         self.dropout = nn.Dropout(config.memory_attention_dropout)         self.linear2 = nn.Linear(config.memory_a...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_attention_feed_forward_hidden_act`

Occurrences: 1

Context: ...dropout)          self.activation = ACT2FN[config.memory_attention_feed_forward_hidden_act]      def forward(         self,         queries:...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_attention_feed_forward_hidden_size`

Occurrences: 2

Context: ...     self.linear1 = nn.Linear(hidden_size, config.memory_attention_feed_forward_hidden_size)         self.dropout = nn.Dropout(config.memory_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_attention_hidden_size`

Occurrences: 4

Context: ...:         super().__init__()         dim = config.memory_attention_hidden_size // (             config.memory_attention_downsamp...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_attention_num_attention_heads`

Occurrences: 3

Context: ... config.memory_attention_downsample_rate * config.memory_attention_num_attention_heads         )         # Ensure even dimension for pro...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_attention_num_layers`

Occurrences: 1

Context: ...emoryAttentionLayer(config) for _ in range(config.memory_attention_num_layers)]         )         self.layer_norm = nn.LayerNor...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_attention_rope_dropout`

Occurrences: 1

Context: ...t = rope_k_repeat         self.dropout_p = config.memory_attention_rope_dropout      def forward(         self,         query: to...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_attention_rope_feat_sizes`

Occurrences: 1

Context: ... 4 for axial RoPE")         end_x, end_y = config.memory_attention_rope_feat_sizes         freqs = 1.0 / (config.memory_attention_ro...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_attention_rope_theta`

Occurrences: 1

Context: ...ion_rope_feat_sizes         freqs = 1.0 / (config.memory_attention_rope_theta ** (torch.arange(0, dim, 4)[: (dim // 4)].float()...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_encoder`

Occurrences: 2

Context: ...n = Sam2VideoMemoryAttention(config)         self.memory_encoder = Sam2VideoMemoryEncoder(config)         self.no_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_encoder_hidden_size`

Occurrences: 1

Context: ... super().__init__()          hidden_size = config.memory_encoder_hidden_size         output_channels = config.memory_encoder_o...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_encoder_output_channels`

Occurrences: 2

Context: ...oder_hidden_size         output_channels = config.memory_encoder_output_channels         self.mask_downsampler = Sam2VideoMaskDown...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_features`

Occurrences: 2

Context: ...nels, H, W) -> (H*W, Batch, Channels)             memory_features = prev_output_data["maskmem_features"].to(device,...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_fuser`

Occurrences: 2

Context: ...en_size, hidden_size, kernel_size=1)         self.memory_fuser = Sam2VideoMemoryFuser(config)         self.posit...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_fuser_embed_dim`

Occurrences: 7

Context: ...lf.depthwise_conv = nn.Conv2d(             config.memory_fuser_embed_dim,             config.memory_fuser_embed_dim,      ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_fuser_hidden_act`

Occurrences: 1

Context: ...s_first")         self.activation = ACT2FN[config.memory_fuser_hidden_act]         self.pointwise_conv1 = nn.Linear(       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_fuser_intermediate_dim`

Occurrences: 2

Context: ...            config.memory_fuser_embed_dim, config.memory_fuser_intermediate_dim         )  # pointwise/1x1 convs, implemented wit...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_fuser_kernel_size`

Occurrences: 1

Context: ...y_fuser_embed_dim,             kernel_size=config.memory_fuser_kernel_size,             padding=config.memory_fuser_padding,...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_fuser_layer_scale_init_value`

Occurrences: 1

Context: ...    self.scale = nn.Parameter(             config.memory_fuser_layer_scale_init_value * torch.ones(config.memory_fuser_embed_dim),     ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_fuser_num_layers`

Occurrences: 1

Context: ...oMemoryFuserCXBlock(config) for _ in range(config.memory_fuser_num_layers)]         )      def forward(self, hidden_states)...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_fuser_padding`

Occurrences: 1

Context: ...ory_fuser_kernel_size,             padding=config.memory_fuser_padding,             groups=config.memory_fuser_embed_dim...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_posision_embeddings`

Occurrences: 6

Context: ...tion_embeddings: Optional[Tensor] = None,         memory_posision_embeddings: Optional[Tensor] = None,         num_object_poin...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_positional_embeddings_to_concatenate`

Occurrences: 7

Context: ...s:             Tuple of (memories_to_concatenate, memory_positional_embeddings_to_concatenate).         """         memories_to_concatenate = [...

[View in documentation](modeling_sam2_video.py_docs.md)

### `memory_temporal_positional_encoding`

Occurrences: 5

Context: ...memory_positional_encoding)             if module.memory_temporal_positional_encoding is not None:                 init.zeros_(module.m...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mlp_dim`

Occurrences: 1

Context: ...edForward(             config.hidden_size, config.mlp_dim, config.hidden_size, num_layers=config.num_hidden...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mlp_out`

Occurrences: 2

Context: ...layer_norm2(queries)          # MLP block         mlp_out = self.mlp(queries)         queries = queries + m...

[View in documentation](modeling_sam2_video.py_docs.md)

### `mlps_list`

Occurrences: 3

Context: ...st")         self.activation = nn.GELU()          mlps_list = []         for _ in range(self.num_mask_tokens)...

[View in documentation](modeling_sam2_video.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_sam2_video.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_sam2_video.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modeling_sam2_video.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_sam2_video.py_docs.md)

### `multi`

Occurrences: 1

Context: ...below a threshold, we instead select from         multi-mask outputs (based on output token 1~3) the mask...

[View in documentation](modeling_sam2_video.py_docs.md)

### `multimask`

Occurrences: 3

Context: ...racking.         """         # The best mask from multimask output tokens (1~3)         multimask_logits = al...

[View in documentation](modeling_sam2_video.py_docs.md)

### `multimask_iou_scores`

Occurrences: 3

Context: ..._logits = all_mask_logits[:, :, 1:, :, :]         multimask_iou_scores = all_iou_scores[:, :, 1:]         best_scores_in...

[View in documentation](modeling_sam2_video.py_docs.md)

### `multimask_logits`

Occurrences: 4

Context: ...t mask from multimask output tokens (1~3)         multimask_logits = all_mask_logits[:, :, 1:, :, :]         multima...

[View in documentation](modeling_sam2_video.py_docs.md)

### `multimask_max_pt_num`

Occurrences: 1

Context: ...ig.multimask_min_pt_num <= num_pts <= self.config.multimask_max_pt_num)         )         return multimask_output      d...

[View in documentation](modeling_sam2_video.py_docs.md)

### `multimask_min_pt_num`

Occurrences: 1

Context: ...output_for_tracking)             and (self.config.multimask_min_pt_num <= num_pts <= self.config.multimask_max_pt_num)  ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `multimask_output`

Occurrences: 14

Context: ...   dense_prompt_embeddings: torch.Tensor,         multimask_output: bool,         high_resolution_features: list[tor...

[View in documentation](modeling_sam2_video.py_docs.md)

### `multimask_output_for_tracking`

Occurrences: 1

Context: ...           and (is_init_cond_frame or self.config.multimask_output_for_tracking)             and (self.config.multimask_min_pt_nu...

[View in documentation](modeling_sam2_video.py_docs.md)

### `multimask_output_in_sam`

Occurrences: 1

Context: ...     multimask_output = (             self.config.multimask_output_in_sam             and (is_init_cond_frame or self.confi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...under mask input         iou_scores = mask_inputs.new_ones(mask_inputs.size(0), 1).to(backbone_features[0].d...

[View in documentation](modeling_sam2_video.py_docs.md)

### `new_shape`

Occurrences: 8

Context: ..._size, point_batch_size = query.shape[:2]         new_shape = (batch_size * point_batch_size, -1, self.num_at...

[View in documentation](modeling_sam2_video.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...      object_pointers_pos_embed = object_pointers.new_zeros(                 len(temporal_offsets), batch_siz...

[View in documentation](modeling_sam2_video.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...   _supports_attention_backend = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modeling_sam2_video.py_docs.md)

### `no_mask_embed`

Occurrences: 2

Context: ...bed = Sam2VideoMaskEmbedding(config)         self.no_mask_embed = nn.Embedding(1, config.hidden_size)          se...

[View in documentation](modeling_sam2_video.py_docs.md)

### `no_memory_embedding`

Occurrences: 4

Context: ...config.vision_config.fpn_hidden_size         self.no_memory_embedding = torch.nn.Parameter(torch.zeros(1, 1, self.hidde...

[View in documentation](modeling_sam2_video.py_docs.md)

### `no_memory_positional_encoding`

Occurrences: 3

Context: ...ce(module, Sam2VideoModel):             if module.no_memory_positional_encoding is not None:                 init.zeros_(module.n...

[View in documentation](modeling_sam2_video.py_docs.md)

### `no_object_pointer`

Occurrences: 5

Context: ...mporal_positional_encoding)             if module.no_object_pointer is not None:                 init.zeros_(module.n...

[View in documentation](modeling_sam2_video.py_docs.md)

### `non_blocking`

Occurrences: 12

Context: ...ched[key] = value.to(self.inference_state_device, non_blocking=True)             elif isinstance(value, (list, t...

[View in documentation](modeling_sam2_video.py_docs.md)

### `non_cond_frame_outputs`

Occurrences: 5

Context: ...           "cond_frame_outputs": {},             "non_cond_frame_outputs": {},         }         self.frames_tracked_per_o...

[View in documentation](modeling_sam2_video.py_docs.md)

### `normalized_shape`

Occurrences: 2

Context: ..., height, width).     """      def __init__(self, normalized_shape, *, eps=1e-6, data_format="channels_last", **kwar...

[View in documentation](modeling_sam2_video.py_docs.md)

### `normalized_temporal_diffs`

Occurrences: 2

Context: ...ifferences before sine PE calculation             normalized_temporal_diffs = (                 torch.tensor(temporal_offsets...

[View in documentation](modeling_sam2_video.py_docs.md)

### `normed_output`

Occurrences: 4

Context: ...num_object_pointer_tokens,             )          normed_output = self.layer_norm(output)          # Convert back...

[View in documentation](modeling_sam2_video.py_docs.md)

### `not_a_point_embed`

Occurrences: 3

Context: ...elf.hidden_size = config.hidden_size         self.not_a_point_embed = nn.Embedding(1, config.hidden_size)      def _e...

[View in documentation](modeling_sam2_video.py_docs.md)

### `not_mask`

Occurrences: 3

Context: ...ape[3]), device=device, dtype=torch.bool)         not_mask = (~mask).to(dtype)         y_embed = not_mask.cu...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...onfig.hidden_size // downsample_rate         self.num_attention_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_boxes`

Occurrences: 1

Context: ...boxes (`torch.FloatTensor` of shape `(batch_size, num_boxes, 4)`):             Input boxes for the points, th...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_boxes_per_image`

Occurrences: 1

Context: ...boxes (`torch.FloatTensor` of shape `(batch_size, num_boxes_per_image, 4)`):                 Optional input boxes for t...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_channels`

Occurrences: 15

Context: ...target embedding.         """         batch_size, num_channels, height, width = image_embeddings.shape         p...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_feature_levels`

Occurrences: 2

Context: ...Decoder(config.mask_decoder_config)          self.num_feature_levels = config.vision_config.num_feature_levels        ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_frames`

Occurrences: 6

Context: ...f.obj_with_new_inputs = []      @property     def num_frames(self) -> Optional[int]:         return len(self.p...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length, sequence_length)`.         Atte...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...ig.mlp_dim, config.hidden_size, num_layers=config.num_hidden_layers         )         self.layer_norm3 = nn.LayerNorm...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_k_exclude_rope`

Occurrences: 10

Context: ...    cos: torch.Tensor,     sin: torch.Tensor,     num_k_exclude_rope: int = 0,     repeat_freqs_k: bool = False, ) -> ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ....hidden_size, config.mlp_dim, config.hidden_size, num_layers=config.num_hidden_layers         )         self.l...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_mask_tokens`

Occurrences: 6

Context: ...tputs = config.num_multimask_outputs         self.num_mask_tokens = config.num_multimask_outputs + 1          self....

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_maskmem`

Occurrences: 7

Context: ...onfig.memory_encoder_output_channels         self.num_maskmem = config.num_maskmem  # Number of memories access...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_masks`

Occurrences: 4

Context: ...tTensor` of shape `(batch_size, point_batch_size, num_masks)`):         The Intersection over Union (IoU) sco...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_multimask_outputs`

Occurrences: 3

Context: ...lf.hidden_size = config.hidden_size          self.num_multimask_outputs = config.num_multimask_outputs         self.num_m...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_object_pointer_tokens`

Occurrences: 7

Context: ...sion_embeddings: Optional[Tensor] = None,         num_object_pointer_tokens: int = 0,     ):         """         Args:       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_objects`

Occurrences: 8

Context: ...for tracking; please add inputs first.")          num_objects = inference_session.get_obj_num()         pred_ma...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_point_embeddings`

Occurrences: 1

Context: ...e          self.point_embed = nn.Embedding(config.num_point_embeddings, config.hidden_size)         self.hidden_size = c...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_points`

Occurrences: 2

Context: ...oints (`torch.FloatTensor` of shape `(batch_size, num_points, 2)`):             Input 2D spatial points, this ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_points_per_image`

Occurrences: 2

Context: ...tTensor` of shape `(batch_size, point_batch_size, num_points_per_image, 2)`):                 Optional input points for ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_pos_feats`

Occurrences: 6

Context: ... images.     """      def __init__(         self, num_pos_feats: int = 64, temperature: int = 10000, normalize: b...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_pts`

Occurrences: 2

Context: ... use multimask output in the SAM head."""         num_pts = 0 if point_inputs is None else point_inputs["po...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_splits`

Occurrences: 4

Context: ...inters and repeat positional encoding             num_splits = num_channels // self.mem_dim             object...

[View in documentation](modeling_sam2_video.py_docs.md)

### `num_total_frames`

Occurrences: 8

Context: ...    obj_idx: int,         frame_idx: int,         num_total_frames: int,         device: torch.device,         track...

[View in documentation](modeling_sam2_video.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...s from typing import Any, Optional, Union  import numpy as np import torch import torch.nn as nn import t...

[View in documentation](modeling_sam2_video.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...self.hidden_size, self.internal_dim)         self.o_proj = nn.Linear(self.internal_dim, self.hidden_size) ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `obj_id`

Occurrences: 7

Context: ...  # Object management     def obj_id_to_idx(self, obj_id: int) -> int:         """Map object ID to index, ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `obj_id_to_idx`

Occurrences: 1

Context: ...t None else None      # Object management     def obj_id_to_idx(self, obj_id: int) -> int:         """Map object ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `obj_ids`

Occurrences: 4

Context: ... self._obj_idx_to_id = OrderedDict()         self.obj_ids = []          # Persistent user inputs         se...

[View in documentation](modeling_sam2_video.py_docs.md)

### `obj_idx`

Occurrences: 57

Context: ...o index, creating new entry if needed."""         obj_idx = self._obj_id_to_idx.get(obj_id, None)         i...

[View in documentation](modeling_sam2_video.py_docs.md)

### `obj_idx_to_id`

Occurrences: 2

Context: ...     # Video Inference specific functions     def obj_idx_to_id(self, obj_idx: int) -> int:         """Map model-...

[View in documentation](modeling_sam2_video.py_docs.md)

### `obj_output_dict`

Occurrences: 2

Context: ...= [                 frame_idx                 for obj_output_dict in inference_session.output_dict_per_obj.values()...

[View in documentation](modeling_sam2_video.py_docs.md)

### `obj_score_token`

Occurrences: 2

Context: ...size // 4, kernel_size=1, stride=1)          self.obj_score_token = nn.Embedding(1, self.hidden_size)         self....

[View in documentation](modeling_sam2_video.py_docs.md)

### `obj_with_new_inputs`

Occurrences: 5

Context: ... = {}          # Session state flags         self.obj_with_new_inputs = []      @property     def num_frames(self) -> O...

[View in documentation](modeling_sam2_video.py_docs.md)

### `object_batch_inds`

Occurrences: 4

Context: ...e, device=high_res_multimasks.device)             object_batch_inds = torch.arange(num_objects, device=high_res_multi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `object_pointer`

Occurrences: 24

Context: ...inference state device         if output_key in ["object_pointer", "object_score_logits"]:  # Small tensors       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `object_pointer_proj`

Occurrences: 2

Context: ...ns to turn them into object pointers         self.object_pointer_proj = Sam2VideoFeedForward(self.hidden_dim, self.hidd...

[View in documentation](modeling_sam2_video.py_docs.md)

### `object_pointers`

Occurrences: 14

Context: ...beddings.          Returns:             Tuple of (object_pointers, object_pointers_pos_embed).         """         ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `object_pointers_pos_embed`

Occurrences: 8

Context: ...  Returns:             Tuple of (object_pointers, object_pointers_pos_embed).         """         if not pointer_tokens:     ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `object_score_logits`

Occurrences: 19

Context: ...vice         if output_key in ["object_pointer", "object_score_logits"]:  # Small tensors             self.output_dict_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `object_scores`

Occurrences: 1

Context: ...ppears or not instead of relying         # on the object_scores from the SAM decoder.         is_obj_appearing = ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `occlusion_spatial_embedding_parameter`

Occurrences: 6

Context: ..._(module.no_object_pointer)             if module.occlusion_spatial_embedding_parameter is not None:                 init.zeros_(module.o...

[View in documentation](modeling_sam2_video.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ..._labels is None:             input_labels = torch.ones_like(input_points[:, :, :, 0], dtype=torch.int, device...

[View in documentation](modeling_sam2_video.py_docs.md)

### `original`

Occurrences: 13

Context: ...      return features   # copied and adapted from original implementation, also practically equal to DetrSin...

[View in documentation](modeling_sam2_video.py_docs.md)

### `out_bias`

Occurrences: 3

Context: ...to 0/1 in prob after sigmoid).         out_scale, out_bias = 20.0, -10.0  # sigmoid(-10.0)=4.5398e-05       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `out_channels`

Occurrences: 3

Context: ...(self, config: Sam2VideoConfig, in_channels: int, out_channels: int):         super().__init__()         self.co...

[View in documentation](modeling_sam2_video.py_docs.md)

### `out_data`

Occurrences: 5

Context: ...ame_idx)             }          for temporal_idx, out_data in eligible_conditioning_outputs.items():        ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `out_scale`

Occurrences: 3

Context: ...very close to 0/1 in prob after sigmoid).         out_scale, out_bias = 20.0, -10.0  # sigmoid(-10.0)=4.5398e...

[View in documentation](modeling_sam2_video.py_docs.md)

### `output_attentions`

Occurrences: 4

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True`):         Tuple of `torch.FloatTensor` (one...

[View in documentation](modeling_sam2_video.py_docs.md)

### `output_channels`

Occurrences: 4

Context: ..._size = config.memory_encoder_hidden_size         output_channels = config.memory_encoder_output_channels         s...

[View in documentation](modeling_sam2_video.py_docs.md)

### `output_data`

Occurrences: 4

Context: ...s:             List of (relative_temporal_offset, output_data) tuples.         """         temporal_positions_a...

[View in documentation](modeling_sam2_video.py_docs.md)

### `output_dict_per_obj`

Occurrences: 15

Context: ...  # Persistent model outputs/history         self.output_dict_per_obj = {}         self.frames_tracked_per_obj = {}    ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ... input_dim: int,         hidden_dim: int,         output_dim: int,         num_layers: int,         activation...

[View in documentation](modeling_sam2_video.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True`):         Tuple of `torch.FloatTensor` (one...

[View in documentation](modeling_sam2_video.py_docs.md)

### `output_hypernetworks_mlps`

Occurrences: 2

Context: ...den_size, self.hidden_size // 8, 3)]         self.output_hypernetworks_mlps = nn.ModuleList(mlps_list)         self.iou_predi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `output_key`

Occurrences: 11

Context: ...    obj_idx: int,         frame_idx: int,         output_key: Optional[str] = None,         output_value: Opti...

[View in documentation](modeling_sam2_video.py_docs.md)

### `output_tokens`

Occurrences: 5

Context: ...pe[1]         # Concatenate output tokens         output_tokens = torch.cat(             [                 self.o...

[View in documentation](modeling_sam2_video.py_docs.md)

### `output_value`

Occurrences: 9

Context: ...        output_key: Optional[str] = None,         output_value: Optional[Union[torch.Tensor, dict]] = None,     ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `past`

Occurrences: 2

Context: ...ect pointers and their positional embeddings from past frames.          Returns:             Tuple of (t...

[View in documentation](modeling_sam2_video.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...age_embedding_size = (config.image_size // config.patch_size, config.image_size // config.patch_size)         ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pe_dim`

Occurrences: 3

Context: ...as in the original Transformer paper.     """     pe_dim = dim // 2     dim_t = torch.arange(pe_dim, dtype...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pix_feat`

Occurrences: 8

Context: ... a SAM prompt encoder + mask decoder.             pix_feat = current_vision_feats[-1].permute(1, 2, 0)      ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pixel_features`

Occurrences: 1

Context: ...ks = self.mask_downsampler(masks)         ## Fuse pixel_features and downsampled masks          vision_features = ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pixel_values`

Occurrences: 25

Context: ...ideo frame management     def add_new_frame(self, pixel_values: torch.Tensor, frame_idx: Optional[int] = None) -...

[View in documentation](modeling_sam2_video.py_docs.md)

### `point_batch_size`

Occurrences: 25

Context: ...:         # Input projections         batch_size, point_batch_size = query.shape[:2]         new_shape = (batch_size...

[View in documentation](modeling_sam2_video.py_docs.md)

### `point_coords`

Occurrences: 1

Context: ...mputed                 input_points=point_inputs["point_coords"] if point_inputs is not None else None,         ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `point_embed`

Occurrences: 4

Context: ...nput_image_size = config.image_size          self.point_embed = nn.Embedding(config.num_point_embeddings, confi...

[View in documentation](modeling_sam2_video.py_docs.md)

### `point_embedding`

Occurrences: 9

Context: ....input_image_size, self.input_image_size)         point_embedding = self.shared_embedding(points, input_shape)     ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `point_embeddings`

Occurrences: 13

Context: ...ided, labels must also be provided.")             point_embeddings = self._embed_points(input_points, input_labels, ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `point_inputs`

Occurrences: 18

Context: ...       is_init_cond_frame = False                 point_inputs = None                 mask_inputs = None        ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `point_inputs_per_obj`

Occurrences: 7

Context: ...[]          # Persistent user inputs         self.point_inputs_per_obj = {}         self.mask_inputs_per_obj = {}       ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `point_labels`

Occurrences: 2

Context: ...ts = 0 if point_inputs is None else point_inputs["point_labels"].size(2)         multimask_output = (           ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pointer_tokens`

Occurrences: 11

Context: ... Returns:             Tuple of (temporal_offsets, pointer_tokens, max_object_pointers_to_use).         """        ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pointer_tpos_dim`

Occurrences: 2

Context: ...poral positional encoding of pointers             pointer_tpos_dim = num_channels              # Normalize temporal ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pos_embed`

Occurrences: 5

Context: ...= temperature ** (2 * (dim_t // 2) / pe_dim)      pos_embed = pos_inds.unsqueeze(-1) / dim_t     pos_embed = ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pos_inds`

Occurrences: 3

Context: ...jects NO_OBJ_SCORE = -1024.0   def get_1d_sine_pe(pos_inds, dim, temperature=10000):     """     Get 1D sine...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pos_x`

Occurrences: 5

Context: ...ding_mode="floor") / self.num_pos_feats)          pos_x = x_embed[:, :, :, None] / dim_t         pos_y = ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pos_y`

Occurrences: 5

Context: ...   pos_x = x_embed[:, :, :, None] / dim_t         pos_y = y_embed[:, :, :, None] / dim_t         pos_x = ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...orch.Tensor,         value: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         num_k...

[View in documentation](modeling_sam2_video.py_docs.md)

### `position_encoding`

Occurrences: 2

Context: ...fuser = Sam2VideoMemoryFuser(config)         self.position_encoding = Sam2VideoPositionEmbeddingSine(num_pos_feats=ou...

[View in documentation](modeling_sam2_video.py_docs.md)

### `positional_embedding`

Occurrences: 12

Context: ...nit__()         self.scale = config.scale         positional_embedding = self.scale * torch.randn((2, config.hidden_size...

[View in documentation](modeling_sam2_video.py_docs.md)

### `possibly`

Occurrences: 1

Context: ...BJ_SCORE,         )          # convert masks from possibly bfloat16 (or float16) to float32         # (older...

[View in documentation](modeling_sam2_video.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...meter(torch.zeros(1, self.mem_dim))          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pred_masks`

Occurrences: 15

Context: ...er Union (IoU) scores of the predicted masks.     pred_masks (`torch.FloatTensor` of shape `(batch_size, point...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pred_masks_high_res`

Occurrences: 6

Context: ...n_feats=current_vision_feats[-1],                 pred_masks_high_res=sam_outputs.high_res_masks,                 objec...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pred_masks_per_obj`

Occurrences: 5

Context: ...objects = inference_session.get_obj_num()         pred_masks_per_obj = [None] * num_objects         # Note: We avoid b...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pred_obj_score_head`

Occurrences: 2

Context: ... = nn.Embedding(1, self.hidden_size)         self.pred_obj_score_head = Sam2VideoFeedForward(self.hidden_size, self.hid...

[View in documentation](modeling_sam2_video.py_docs.md)

### `prev_output_data`

Occurrences: 4

Context: ...enate = []          for relative_temporal_offset, prev_output_data in temporal_positions_and_previous_outputs:      ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `prev_sam_mask_logits`

Occurrences: 4

Context: ...rse: bool,         run_mem_encoder: bool,         prev_sam_mask_logits: Optional[torch.Tensor] = None,         streaming...

[View in documentation](modeling_sam2_video.py_docs.md)

### `previous`

Occurrences: 5

Context: ...single token to indicate no memory embedding from previous frames         self.hidden_dim = config.vision_co...

[View in documentation](modeling_sam2_video.py_docs.md)

### `previous_frame_idx`

Occurrences: 3

Context: ...    if not track_in_reverse_time:                 previous_frame_idx = frame_idx - relative_temporal_offset           ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `processed_frames`

Occurrences: 9

Context: ...ith torch.cat when adding new frames         self.processed_frames = (             dict(enumerate(video.to(video_sto...

[View in documentation](modeling_sam2_video.py_docs.md)

### `processing_order`

Occurrences: 4

Context: ...          if start_frame_idx > 0:                 processing_order = range(start_frame_idx, end_frame_idx - 1, -1)  ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import compil...

[View in documentation](modeling_sam2_video.py_docs.md)

### `proj_in`

Occurrences: 2

Context: ...self.activation = ACT2FN[activation]         self.proj_in = nn.Linear(input_dim, hidden_dim)         self.p...

[View in documentation](modeling_sam2_video.py_docs.md)

### `proj_out`

Occurrences: 2

Context: ...n = nn.Linear(input_dim, hidden_dim)         self.proj_out = nn.Linear(hidden_dim, output_dim)         self....

[View in documentation](modeling_sam2_video.py_docs.md)

### `projected_sine_pe`

Occurrences: 2

Context: ...r_tpos_dim).to(object_pointers.dtype)             projected_sine_pe = self.temporal_positional_encoding_projection_la...

[View in documentation](modeling_sam2_video.py_docs.md)

### `prompt_encoder`

Occurrences: 8

Context: ...expected = []     _tied_weights_keys = {         "prompt_encoder.shared_embedding.positional_embedding": "shared_i...

[View in documentation](modeling_sam2_video.py_docs.md)

### `prompt_encoder_config`

Occurrences: 2

Context: ...e_embedding = Sam2VideoPositionalEmbedding(config.prompt_encoder_config)         self.vision_encoder = AutoModel.from_con...

[View in documentation](modeling_sam2_video.py_docs.md)

### `prompt_output`

Occurrences: 2

Context: ...masks for the prompt encoder.         """         prompt_output = self.prompt_encoder(             input_points=i...

[View in documentation](modeling_sam2_video.py_docs.md)

### `propagate_in_video_iterator`

Occurrences: 1

Context: ...nOutput for each frame.         """     )     def propagate_in_video_iterator(         self,         inference_session: Sam2Vid...

[View in documentation](modeling_sam2_video.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import compile_compatible_method_lru_cache from ....

[View in documentation](modeling_sam2_video.py_docs.md)

### `q_embed`

Occurrences: 7

Context: ... leads to ~1e-07 max diff and ~1e-09 avg diff for q_embed and k_embed from the original implementation, mos...

[View in documentation](modeling_sam2_video.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...-0.5         self.is_causal = False          self.q_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `query_point_embedding`

Occurrences: 6

Context: ...       Whether or not to skip the addition of the query_point_embedding on the first layer.         """         super()._...

[View in documentation](modeling_sam2_video.py_docs.md)

### `ref_frame_idx`

Occurrences: 4

Context: ...range(1, max_object_pointers_to_use):             ref_frame_idx = frame_idx + t_diff_offset if track_in_reverse_t...

[View in documentation](modeling_sam2_video.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...ngs as we have a fixed feature shape         self.register_buffer("rope_embeddings_cos", inv_freq.cos(), persistent...

[View in documentation](modeling_sam2_video.py_docs.md)

### `relative_temporal_offset`

Occurrences: 8

Context: ...g outputs.          Returns:             List of (relative_temporal_offset, output_data) tuples.         """         tempora...

[View in documentation](modeling_sam2_video.py_docs.md)

### `remove_mask_inputs`

Occurrences: 1

Context: ...=self.dtype, non_blocking=True         )      def remove_mask_inputs(self, obj_idx: int, frame_idx: int):         """R...

[View in documentation](modeling_sam2_video.py_docs.md)

### `remove_point_inputs`

Occurrences: 1

Context: ..._obj[obj_idx][frame_idx] = device_inputs      def remove_point_inputs(self, obj_idx: int, frame_idx: int):         """R...

[View in documentation](modeling_sam2_video.py_docs.md)

### `repeat_factor`

Occurrences: 3

Context: ...peat cos/sin to match key sequence length         repeat_factor = k_rot.shape[-2] // q.shape[-2]         cos_k = ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `repeat_freqs_k`

Occurrences: 4

Context: ...orch.Tensor,     num_k_exclude_rope: int = 0,     repeat_freqs_k: bool = False, ) -> tuple[torch.Tensor, torch.Ten...

[View in documentation](modeling_sam2_video.py_docs.md)

### `repeat_interleave`

Occurrences: 6

Context: ..._x, freqs_y], dim=-1)         inv_freq = inv_freq.repeat_interleave(2, dim=-1)         # directly register the cos an...

[View in documentation](modeling_sam2_video.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ....ones(config.memory_fuser_embed_dim),             requires_grad=True,         )      def forward(self, hidden_sta...

[View in documentation](modeling_sam2_video.py_docs.md)

### `reset_inference_session`

Occurrences: 1

Context: ...Note: cache and video data are preserved      def reset_inference_session(self):         """Reset tracking data and cache."...

[View in documentation](modeling_sam2_video.py_docs.md)

### `reset_tracking_data`

Occurrences: 1

Context: ...elf.inference_device, non_blocking=True)      def reset_tracking_data(self):         """Reset tracking data but keep ca...

[View in documentation](modeling_sam2_video.py_docs.md)

### `rope_embeddings_cos`

Occurrences: 2

Context: ...fixed feature shape         self.register_buffer("rope_embeddings_cos", inv_freq.cos(), persistent=False)         self....

[View in documentation](modeling_sam2_video.py_docs.md)

### `rope_embeddings_sin`

Occurrences: 2

Context: ..., persistent=False)         self.register_buffer("rope_embeddings_sin", inv_freq.sin(), persistent=False)      @torch.n...

[View in documentation](modeling_sam2_video.py_docs.md)

### `rope_k_repeat`

Occurrences: 5

Context: ...         kv_in_dim: Optional[int] = None,         rope_k_repeat=False,     ):         super().__init__()         ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `rope_position_embeddings`

Occurrences: 6

Context: ...sor,         key_point_embedding: Tensor,         rope_position_embeddings: tuple[Tensor, Tensor],         num_k_exclude_rop...

[View in documentation](modeling_sam2_video.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...config.memory_attention_hidden_size)         self.rotary_emb = Sam2VideoVisionRotaryEmbedding(config=config)  ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `rotate_pairwise`

Occurrences: 3

Context: ...pe_embeddings_cos, self.rope_embeddings_sin   def rotate_pairwise(x):     """     pairwise rotation of the hidden d...

[View in documentation](modeling_sam2_video.py_docs.md)

### `rounding_mode`

Occurrences: 2

Context: ..._t = self.temperature ** (2 * torch.div(dim_t, 2, rounding_mode="floor") / self.num_pos_feats)          pos_x = x...

[View in documentation](modeling_sam2_video.py_docs.md)

### `run_mem_encoder`

Occurrences: 4

Context: ...             reverse=reverse,                     run_mem_encoder=True,                     streaming=frame is not ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sam_output_token`

Occurrences: 3

Context: ...  .to(low_res_multimasks.dtype)         )         sam_output_token = sam_output_tokens[:, :, 0]         if multimask...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sam_output_tokens`

Occurrences: 4

Context: ...        )         low_res_multimasks, iou_scores, sam_output_tokens, object_score_logits = self.mask_decoder(        ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sam_outputs`

Occurrences: 7

Context: ...im, *self.backbone_feature_sizes[-1])             sam_outputs = self._use_mask_as_output(pix_feat, high_res_fea...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sam_tokens_out`

Occurrences: 2

Context: ...   iou_pred = iou_pred[:, :, mask_slice]          sam_tokens_out = mask_tokens_out[:, :, mask_slice]  # [b, 3, c] ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `selected`

Occurrences: 2

Context: ...l without direct user input.         # Frames are selected with a stride, prioritizing the most recent ones....

[View in documentation](modeling_sam2_video.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...      """         super().__init__()         self.self_attn = Sam2VideoAttention(config, downsample_rate=1)  ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...     Args:         q: Query tensor of shape (..., seq_len, head_dim)         k: Key tensor of shape (..., s...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length, sequence_length)`.         Attentions weights of...

[View in documentation](modeling_sam2_video.py_docs.md)

### `shared_embedding`

Occurrences: 5

Context: ...rConfig):         super().__init__()         self.shared_embedding = Sam2VideoPositionalEmbedding(config)         se...

[View in documentation](modeling_sam2_video.py_docs.md)

### `shared_image_embedding`

Occurrences: 5

Context: ..._encoder.shared_embedding.positional_embedding": "shared_image_embedding.positional_embedding"     }     # need to be igno...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sigmoid_bias_for_mem_enc`

Occurrences: 1

Context: ...        mask_for_mem = mask_for_mem + self.config.sigmoid_bias_for_mem_enc          maskmem_features, maskmem_pos_enc = self...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sigmoid_output`

Occurrences: 5

Context: ...s: int,         activation: str = "relu",         sigmoid_output: bool = False,     ):         super().__init__() ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sigmoid_scale_for_mem_enc`

Occurrences: 1

Context: ...        mask_for_mem = mask_for_mem * self.config.sigmoid_scale_for_mem_enc         mask_for_mem = mask_for_mem + self.config...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sin_k`

Occurrences: 3

Context: ...os_k = cos.repeat(1, 1, repeat_factor, 1)         sin_k = sin.repeat(1, 1, repeat_factor, 1)     else:   ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sine_pe`

Occurrences: 2

Context: ...32) / max_temporal_diff             )             sine_pe = get_1d_sine_pe(normalized_temporal_diffs, dim=p...

[View in documentation](modeling_sam2_video.py_docs.md)

### `singlemask`

Occurrences: 1

Context: ...queeze(-1))  # [B, P, 1]          # The mask from singlemask output token 0 and its stability score         si...

[View in documentation](modeling_sam2_video.py_docs.md)

### `singlemask_iou_scores`

Occurrences: 3

Context: ...logits = all_mask_logits[:, :, 0:1, :, :]         singlemask_iou_scores = all_iou_scores[:, :, 0:1]         stability_sco...

[View in documentation](modeling_sam2_video.py_docs.md)

### `singlemask_logits`

Occurrences: 4

Context: ...sk output token 0 and its stability score         singlemask_logits = all_mask_logits[:, :, 0:1, :, :]         single...

[View in documentation](modeling_sam2_video.py_docs.md)

### `skip_first_layer_pe`

Occurrences: 6

Context: ..._init__(self, config: Sam2VideoMaskDecoderConfig, skip_first_layer_pe: bool = False):         """         A transformer...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sparse_embeddings`

Occurrences: 9

Context: ...               masks to embed         """         sparse_embeddings = None         batch_size = 1         if input_po...

[View in documentation](modeling_sam2_video.py_docs.md)

### `sparse_prompt_embeddings`

Occurrences: 6

Context: ...mage_positional_embeddings: torch.Tensor,         sparse_prompt_embeddings: torch.Tensor,         dense_prompt_embeddings: t...

[View in documentation](modeling_sam2_video.py_docs.md)

### `spatial_memory_pos_embed`

Occurrences: 2

Context: ...ncoding (potentially from CPU to GPU)             spatial_memory_pos_embed = prev_output_data["maskmem_pos_enc"].to(device, ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `stability_delta`

Occurrences: 3

Context: ...    mask_logits = mask_logits.flatten(-2)         stability_delta = self.dynamic_multimask_stability_delta         ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `stability_scores`

Occurrences: 4

Context: ...ogits > -stability_delta, dim=-1).float()         stability_scores = torch.where(area_u > 0, area_i / area_u, 1.0)  ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `start_dim`

Occurrences: 1

Context: ...rch.stack((-x2, x1), dim=-1)     return x.flatten(start_dim=-2)   # TODO: This leads to ~1e-07 max diff and ~...

[View in documentation](modeling_sam2_video.py_docs.md)

### `start_frame_idx`

Occurrences: 9

Context: ...rence_session: Sam2VideoInferenceSession,         start_frame_idx: Optional[int] = None,         max_frame_num_to_t...

[View in documentation](modeling_sam2_video.py_docs.md)

### `storage_key`

Occurrences: 7

Context: ... is for a conditioning frame.         """         storage_key = "cond_frame_outputs" if is_conditioning_frame e...

[View in documentation](modeling_sam2_video.py_docs.md)

### `store_output`

Occurrences: 3

Context: ...ut management with smart device placement     def store_output(         self,         obj_idx: int,         fram...

[View in documentation](modeling_sam2_video.py_docs.md)

### `t_diff_offset`

Occurrences: 4

Context: ...up to max_object_pointers_to_use - 1)         for t_diff_offset in range(1, max_object_pointers_to_use):         ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `target_device`

Occurrences: 2

Context: ... self.prompt_encoder.image_embedding_size         target_device = self.shared_image_embedding.positional_embeddin...

[View in documentation](modeling_sam2_video.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...age_embedding.positional_embedding.device         target_dtype = self.shared_image_embedding.positional_embeddin...

[View in documentation](modeling_sam2_video.py_docs.md)

### `target_embedding`

Occurrences: 11

Context: ...or,         attention_similarity: Tensor,         target_embedding=None,         **kwargs: Unpack[TransformersKwargs...

[View in documentation](modeling_sam2_video.py_docs.md)

### `temporal_difference`

Occurrences: 2

Context: ...ligible_conditioning_outputs.items():             temporal_difference = (frame_idx - temporal_idx) * temporal_position_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `temporal_idx`

Occurrences: 6

Context: ...eligible_conditioning_outputs = {                 temporal_idx: out                 for temporal_idx, out in con...

[View in documentation](modeling_sam2_video.py_docs.md)

### `temporal_offsets`

Occurrences: 10

Context: ...t frames.          Returns:             Tuple of (temporal_offsets, pointer_tokens, max_object_pointers_to_use).    ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `temporal_position`

Occurrences: 1

Context: ...nditioning_frame"             )          # Store (temporal_position, output_data) tuples         temporal_positions_a...

[View in documentation](modeling_sam2_video.py_docs.md)

### `temporal_position_sign_multiplier`

Occurrences: 2

Context: ... max_object_pointers_to_use).         """         temporal_position_sign_multiplier = -1 if track_in_reverse_time else 1          # D...

[View in documentation](modeling_sam2_video.py_docs.md)

### `temporal_positional_encoding_projection_layer`

Occurrences: 3

Context: ...with spatial positional encoding             self.temporal_positional_encoding_projection_layer = torch.nn.Linear(self.hidden_dim, self.mem_dim) ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `temporal_positions_and_previous_outputs`

Occurrences: 8

Context: ..._offset, output_data) tuples.         """         temporal_positions_and_previous_outputs = []          # Add conditioning frame outputs (n...

[View in documentation](modeling_sam2_video.py_docs.md)

### `torch`

Occurrences: 304

Context: ...t Any, Optional, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `torch.nn`

Occurrences: 13

Context: ...al, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional as F from torch ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `torch.nn.functional`

Occurrences: 4

Context: ...y as np import torch import torch.nn as nn import torch.nn.functional as F from torch import Tensor from tqdm import tq...

[View in documentation](modeling_sam2_video.py_docs.md)

### `total_stride`

Occurrences: 1

Context: ...):     """     Progressively downsample a mask by total_stride, each time by stride.     Note that LayerNorm is ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ....nn.functional as F from torch import Tensor from tqdm import tqdm  from ... import initialization as in...

[View in documentation](modeling_sam2_video.py_docs.md)

### `track_in_reverse_time`

Occurrences: 11

Context: ...    obj_idx: int,         frame_idx: int,         track_in_reverse_time: bool = False,     ) -> list[tuple[int, dict]]:  ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `type_as`

Occurrences: 3

Context: ...ht be empty due to dropout         return q_embed.type_as(q), torch.cat([k_rot, k_pass], dim=-2)      # Han...

[View in documentation](modeling_sam2_video.py_docs.md)

### `typing`

Occurrences: 1

Context: ..., Iterator from dataclasses import dataclass from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modeling_sam2_video.py_docs.md)

### `upscale_layer_norm`

Occurrences: 2

Context: ..._size // 8, kernel_size=2, stride=2)         self.upscale_layer_norm = Sam2VideoLayerNorm(self.hidden_size // 4, data_...

[View in documentation](modeling_sam2_video.py_docs.md)

### `upscaled_embedding`

Occurrences: 9

Context: ...epeat_interleave(point_batch_size, dim=0)         upscaled_embedding = self.upscale_conv1(image_embeddings) + feat_s1 ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...self.hidden_size, self.internal_dim)         self.v_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `video.`

Occurrences: 1

Context: ...f.processed_frames = (             dict(enumerate(video.to(video_storage_device, dtype=dtype))) if video i...

[View in documentation](modeling_sam2_video.py_docs.md)

### `video_height`

Occurrences: 4

Context: ...ocess. No need to provide when streaming.         video_height (`int`, *optional*):             The height of th...

[View in documentation](modeling_sam2_video.py_docs.md)

### `video_storage_device`

Occurrences: 6

Context: ...e device to store the inference state on.         video_storage_device (`torch.device`, *optional*, defaults to `"cpu"`)...

[View in documentation](modeling_sam2_video.py_docs.md)

### `video_width`

Occurrences: 4

Context: ...l*):             The height of the video.         video_width (`int`, *optional*):             The width of the...

[View in documentation](modeling_sam2_video.py_docs.md)

### `vision_attentions`

Occurrences: 7

Context: ...the vision model at the output of each stage.     vision_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_sam2_video.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ...elf.vision_encoder = AutoModel.from_config(config.vision_config)         self.prompt_encoder = Sam2VideoPromptEnc...

[View in documentation](modeling_sam2_video.py_docs.md)

### `vision_encoder`

Occurrences: 3

Context: ...edding(config.prompt_encoder_config)         self.vision_encoder = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `vision_feats`

Occurrences: 8

Context: ...cache.get_vision_features(frame_idx):             vision_feats = cached_features["vision_feats"]             vis...

[View in documentation](modeling_sam2_video.py_docs.md)

### `vision_features`

Occurrences: 13

Context: ...l_size=1)      def forward(         self,         vision_features: torch.Tensor,         masks: torch.Tensor,     )...

[View in documentation](modeling_sam2_video.py_docs.md)

### `vision_hidden_states`

Occurrences: 7

Context: ...hape `(batch_size, channels, height, width)`.     vision_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_sam2_video.py_docs.md)

### `vision_outputs`

Occurrences: 5

Context: ...ghts from the vision encoder.         """         vision_outputs: Sam2VideoVisionEncoderOutput = self.vision_encod...

[View in documentation](modeling_sam2_video.py_docs.md)

### `vision_pos_embeds`

Occurrences: 8

Context: ...ats = cached_features["vision_feats"]             vision_pos_embeds = cached_features["vision_pos_embeds"]         el...

[View in documentation](modeling_sam2_video.py_docs.md)

### `vision_pos_enc`

Occurrences: 2

Context: ...tures = self.projection(vision_features)          vision_pos_enc = self.position_encoding(vision_features.shape, v...

[View in documentation](modeling_sam2_video.py_docs.md)

### `window_size`

Occurrences: 2

Context: ...atTensor` of shape `(batch_size, output_channels, window_size, window_size)`):             Image embeddings, th...

[View in documentation](modeling_sam2_video.py_docs.md)

### `x_embed`

Occurrences: 9

Context: ...ype)         y_embed = not_mask.cumsum(1)         x_embed = not_mask.cumsum(2)         if self.normalize:  ...

[View in documentation](modeling_sam2_video.py_docs.md)

### `x_positions`

Occurrences: 2

Context: ...h.arange(end_x * end_y, dtype=torch.long)         x_positions = flattened_indices % end_x         y_positions =...

[View in documentation](modeling_sam2_video.py_docs.md)

### `x_rotated`

Occurrences: 4

Context: ...g more explicit implementation:     ```python     x_rotated = torch.zeros_like(x, dtype=x.dtype, device=x.dev...

[View in documentation](modeling_sam2_video.py_docs.md)

### `y_embed`

Occurrences: 9

Context: ...ool)         not_mask = (~mask).to(dtype)         y_embed = not_mask.cumsum(1)         x_embed = not_mask.c...

[View in documentation](modeling_sam2_video.py_docs.md)

### `y_positions`

Occurrences: 2

Context: ...  x_positions = flattened_indices % end_x         y_positions = torch.div(flattened_indices, end_x, rounding_mo...

[View in documentation](modeling_sam2_video.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...plementation:     ```python     x_rotated = torch.zeros_like(x, dtype=x.dtype, device=x.device)     x_rotated[...

[View in documentation](modeling_sam2_video.py_docs.md)

