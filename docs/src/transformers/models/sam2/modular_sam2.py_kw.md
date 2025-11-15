# Keywords: modular_sam2.py

**File**: `src/transformers/models/sam2/modular_sam2.py`
**Keywords extracted**: 386

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...image_processing_utils import BatchFeatur...

[View in documentation](modular_sam2.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...tCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_sam2.py_docs.md)

### `AutoImageProcessor`

Occurrences: 1

Context: ... Pixel values can be obtained using             [`AutoImageProcessor`]. See [`Sam2ImageProcessorFast.__call__`] for de...

[View in documentation](modular_sam2.py_docs.md)

### `AutoModel`

Occurrences: 5

Context: ...mersKwargs, check_model_inputs from ..auto import AutoModel from ..maskformer.modeling_maskformer import Mask...

[View in documentation](modular_sam2.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...s         >>> from transformers import AutoModel, AutoProcessor          >>> model = AutoModel.from_pretrained("d...

[View in documentation](modular_sam2.py_docs.md)

### `BaseImageProcessorFast`

Occurrences: 3

Context: ...e_dict from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_utils import (     IMAGENET_DEFAULT...

[View in documentation](modular_sam2.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...port ACT2FN from ...image_processing_utils import BatchFeature, get_size_dict from ...image_processing_utils_fas...

[View in documentation](modular_sam2.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...orch SAM 2 model."""  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modular_sam2.py_docs.md)

### `ChannelDimension`

Occurrences: 5

Context: ...GENET_DEFAULT_MEAN,     IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](modular_sam2.py_docs.md)

### `FloatTensor`

Occurrences: 61

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, height, width, hidden_siz...

[View in documentation](modular_sam2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...olation_mapping, ) from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_sam2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2025 The Meta AI Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_sam2.py_docs.md)

### `Image`

Occurrences: 3

Context: ...hannels, window_size, window_size)`):             Image embeddings, this is used by the mask decoder to g...

[View in documentation](modular_sam2.py_docs.md)

### `ImageInput`

Occurrences: 6

Context: ...  IMAGENET_DEFAULT_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict,     pil_to...

[View in documentation](modular_sam2.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ..., PreTrainedModel from ...processing_utils import ImagesKwargs, Unpack from ...utils import (     ModelOutput,  ...

[View in documentation](modular_sam2.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...er_stage[stage_idx]         self.layer_norm1 = nn.LayerNorm(self.dim, eps=config.layer_norm_eps)         # ta...

[View in documentation](modular_sam2.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...sor] = None,         input_labels: Optional[torch.LongTensor] = None,         input_boxes: Optional[torch.Floa...

[View in documentation](modular_sam2.py_docs.md)

### `MaskFormerSinePositionEmbedding`

Occurrences: 2

Context: ...odel from ..maskformer.modeling_maskformer import MaskFormerSinePositionEmbedding from ..sam.image_processing_sam_fast import SamIm...

[View in documentation](modular_sam2.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...t ImagesKwargs, Unpack from ...utils import (     ModelOutput,     TensorType,     auto_docstring,     logging,...

[View in documentation](modular_sam2.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...ize // 2, normalize=True)         self.convs = nn.ModuleList()         for in_channels in config.backbone_chan...

[View in documentation](modular_sam2.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...**kwargs)      def pad_image(self):         raise NotImplementedError("No pad_image for SAM 2.")      def _get_preproce...

[View in documentation](modular_sam2.py_docs.md)

### `Optional`

Occurrences: 41

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modular_sam2.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ImagesKwargs, Unp...

[View in documentation](modular_sam2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SAM 2 model."""  from collections.abc import Call...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2Attention`

Occurrences: 4

Context: ...:, 2, :])         return corner_embedding   class Sam2Attention(nn.Module):     """     SAM2's attention layer th...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2FastImageProcessorKwargs`

Occurrences: 5

Context: ...)   logger = logging.get_logger(__name__)   class Sam2FastImageProcessorKwargs(ImagesKwargs, total=False):     r"""     mask_siz...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2FeedForward`

Occurrences: 5

Context: ...(attn_output)          return attn_output   class Sam2FeedForward(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2HieraDetModel`

Occurrences: 3

Context: ...nit_weights(module)         if isinstance(module, Sam2HieraDetModel):             if module.pos_embed is not None:   ...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2HieraDetModelOutput`

Occurrences: 3

Context: ...ooling of the last hidden states.     """ ) class Sam2HieraDetModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2ImageProcessorFast`

Occurrences: 3

Context: ...mask_size: dict[str, int]   @auto_docstring class Sam2ImageProcessorFast(SamImageProcessorFast):     resample = PILImageRe...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2ImageSegmentationOutput`

Occurrences: 3

Context: ...="Base class for the Sam2 model's output.") class Sam2ImageSegmentationOutput(ModelOutput):     r"""     iou_scores (`torch.Flo...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2LayerNorm`

Occurrences: 1

Context: ...ansformer(SamTwoWayTransformer):     pass   class Sam2LayerNorm(SamLayerNorm):     pass   class Sam2MaskDecoder(S...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2MaskDecoder`

Occurrences: 2

Context: ...ass Sam2LayerNorm(SamLayerNorm):     pass   class Sam2MaskDecoder(SamMaskDecoder):     def __init__(self, config: S...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2MaskEmbedding`

Occurrences: 2

Context: ...inates), torch.cos(coordinates)], dim=-1)   class Sam2MaskEmbedding(SamMaskEmbedding):     pass   class Sam2PromptEnc...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2Model`

Occurrences: 3

Context: ...e.pos_embed_window)         if isinstance(module, Sam2Model):             if module.no_memory_embedding is no...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2MultiScaleAttention`

Occurrences: 4

Context: ...   x = x.permute(0, 2, 3, 1)     return x   class Sam2MultiScaleAttention(nn.Module):     def __init__(         self,      ...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2MultiScaleBlock`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class Sam2MultiScaleBlock(GradientCheckpointingLayer):     def __init__(   ...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2PatchEmbeddings`

Occurrences: 2

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class Sam2PatchEmbeddings(nn.Module):     r"""     Turns pixel values into ...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2PositionalEmbedding`

Occurrences: 3

Context: ...encoding=fpn_position_encoding,         )   class Sam2PositionalEmbedding(nn.Module):     def __init__(self, config: Sam2Pr...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2PreTrainedModel`

Occurrences: 4

Context: ...FloatTensor, ...]] = None   @auto_docstring class Sam2PreTrainedModel(PreTrainedModel):     config_class = Sam2Config  ...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2PromptEncoder`

Occurrences: 2

Context: ...MaskEmbedding(SamMaskEmbedding):     pass   class Sam2PromptEncoder(SamPromptEncoder):     def __init__(self, config:...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2SinePositionEmbedding`

Occurrences: 2

Context: ...ute(0, 2, 3, 1)         return embeddings   class Sam2SinePositionEmbedding(MaskFormerSinePositionEmbedding):     pass   clas...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2TwoWayAttentionBlock`

Occurrences: 1

Context: ...         return attn_output, attn_weights   class Sam2TwoWayAttentionBlock(SamTwoWayAttentionBlock, GradientCheckpointingLay...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2TwoWayTransformer`

Occurrences: 1

Context: ...skip_first_layer_pe = skip_first_layer_pe   class Sam2TwoWayTransformer(SamTwoWayTransformer):     pass   class Sam2Layer...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2VisionEncoderOutput`

Occurrences: 4

Context: ...e class for the vision encoder's outputs.") class Sam2VisionEncoderOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2VisionModel`

Occurrences: 2

Context: ...ut any head or projection on top.     """ ) class Sam2VisionModel(Sam2PreTrainedModel):     config_class = Sam2Visi...

[View in documentation](modular_sam2.py_docs.md)

### `Sam2VisionNeck`

Occurrences: 2

Context: ...askFormerSinePositionEmbedding):     pass   class Sam2VisionNeck(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modular_sam2.py_docs.md)

### `SamImageProcessorFast`

Occurrences: 2

Context: ...dding from ..sam.image_processing_sam_fast import SamImageProcessorFast from ..sam.modeling_sam import (     SamLayerNorm...

[View in documentation](modular_sam2.py_docs.md)

### `SamLayerNorm`

Occurrences: 2

Context: ...rocessorFast from ..sam.modeling_sam import (     SamLayerNorm,     SamMaskDecoder,     SamMaskEmbedding,     Sa...

[View in documentation](modular_sam2.py_docs.md)

### `SamMaskDecoder`

Occurrences: 2

Context: .....sam.modeling_sam import (     SamLayerNorm,     SamMaskDecoder,     SamMaskEmbedding,     SamModel,     SamPromp...

[View in documentation](modular_sam2.py_docs.md)

### `SamMaskEmbedding`

Occurrences: 2

Context: ...mport (     SamLayerNorm,     SamMaskDecoder,     SamMaskEmbedding,     SamModel,     SamPromptEncoder,     SamTwoWa...

[View in documentation](modular_sam2.py_docs.md)

### `SamModel`

Occurrences: 2

Context: ...rm,     SamMaskDecoder,     SamMaskEmbedding,     SamModel,     SamPromptEncoder,     SamTwoWayAttentionBloc...

[View in documentation](modular_sam2.py_docs.md)

### `SamPromptEncoder`

Occurrences: 2

Context: ...kDecoder,     SamMaskEmbedding,     SamModel,     SamPromptEncoder,     SamTwoWayAttentionBlock,     SamTwoWayTransf...

[View in documentation](modular_sam2.py_docs.md)

### `SamTwoWayAttentionBlock`

Occurrences: 2

Context: ...mbedding,     SamModel,     SamPromptEncoder,     SamTwoWayAttentionBlock,     SamTwoWayTransformer,     eager_attention_fo...

[View in documentation](modular_sam2.py_docs.md)

### `SamTwoWayTransformer`

Occurrences: 2

Context: ...amPromptEncoder,     SamTwoWayAttentionBlock,     SamTwoWayTransformer,     eager_attention_forward, ) from ..vitdet.mod...

[View in documentation](modular_sam2.py_docs.md)

### `SizeDict`

Occurrences: 5

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict,     pil_torch_interpolation_mapping, ) from ...m...

[View in documentation](modular_sam2.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...npack from ...utils import (     ModelOutput,     TensorType,     auto_docstring,     logging, ) from ...utils...

[View in documentation](modular_sam2.py_docs.md)

### `TransformersKwargs`

Occurrences: 9

Context: ...ring,     logging, ) from ...utils.generic import TransformersKwargs, check_model_inputs from ..auto import AutoModel ...

[View in documentation](modular_sam2.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...Checking PILImageResampling will fail with error `TypeError: isinstance() arg 2 must be a type or tuple of ty...

[View in documentation](modular_sam2.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...       if pixel_values is None:             raise ValueError("You have to specify pixel_values")          hidd...

[View in documentation](modular_sam2.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...pad_size = None     mask_pad_size = None      def __init__(self, **kwargs: Unpack[Sam2FastImageProcessorKwar...

[View in documentation](modular_sam2.py_docs.md)

### `_apply_non_overlapping_constraints`

Occurrences: 2

Context: ...esample         )          return kwargs      def _apply_non_overlapping_constraints(self, pred_masks: torch.Tensor) -> torch.Tensor: ...

[View in documentation](modular_sam2.py_docs.md)

### `_dynamic_multimask_via_stability`

Occurrences: 2

Context: ..._u, 1.0)         return stability_scores      def _dynamic_multimask_via_stability(self, all_mask_logits, all_iou_scores):         "...

[View in documentation](modular_sam2.py_docs.md)

### `_embed_boxes`

Occurrences: 1

Context: ...eeze(-1)          return point_embedding      def _embed_boxes(self, boxes: torch.Tensor) -> torch.Tensor:      ...

[View in documentation](modular_sam2.py_docs.md)

### `_embed_points`

Occurrences: 1

Context: ...ed = nn.Embedding(1, config.hidden_size)      def _embed_points(self, points: torch.Tensor, labels: torch.Tensor,...

[View in documentation](modular_sam2.py_docs.md)

### `_further_process_kwargs`

Occurrences: 1

Context: ...a, tensor_type=kwargs["return_tensors"])      def _further_process_kwargs(         self,         size: Optional[SizeDict] =...

[View in documentation](modular_sam2.py_docs.md)

### `_get_pos_embed`

Occurrences: 2

Context: ...s(self):         return self.patch_embed      def _get_pos_embed(self, hw: tuple[int, int]) -> torch.Tensor:      ...

[View in documentation](modular_sam2.py_docs.md)

### `_get_preprocess_shape`

Occurrences: 2

Context: ...lementedError("No pad_image for SAM 2.")      def _get_preprocess_shape(self):         raise NotImplementedError("No _get...

[View in documentation](modular_sam2.py_docs.md)

### `_get_stability_scores`

Occurrences: 2

Context: ...onfig.dynamic_multimask_stability_thresh      def _get_stability_scores(self, mask_logits):         """         Compute s...

[View in documentation](modular_sam2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_sam2.py_docs.md)

### `_preprocess`

Occurrences: 4

Context: ..."No need to override resize for SAM 2.")      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](modular_sam2.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...ess(images, segmentation_maps, **kwargs)      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](modular_sam2.py_docs.md)

### `align_corners`

Occurrences: 3

Context: ...rpolate(masks[i], original_size, mode="bilinear", align_corners=False)             if apply_non_overlapping_const...

[View in documentation](modular_sam2.py_docs.md)

### `all_iou_scores`

Occurrences: 3

Context: ...ic_multimask_via_stability(self, all_mask_logits, all_iou_scores):         """         When outputting a single ma...

[View in documentation](modular_sam2.py_docs.md)

### `all_mask_logits`

Occurrences: 3

Context: ...s      def _dynamic_multimask_via_stability(self, all_mask_logits, all_iou_scores):         """         When output...

[View in documentation](modular_sam2.py_docs.md)

### `apply_non_overlapping_constraints`

Occurrences: 3

Context: ..._area=0.0,         max_sprinkle_area=0.0,         apply_non_overlapping_constraints=False,         **kwargs,     ):         """      ...

[View in documentation](modular_sam2.py_docs.md)

### `area_i`

Occurrences: 2

Context: ... = self.dynamic_multimask_stability_delta         area_i = torch.sum(mask_logits > stability_delta, dim=-1...

[View in documentation](modular_sam2.py_docs.md)

### `area_u`

Occurrences: 3

Context: ...logits > stability_delta, dim=-1).float()         area_u = torch.sum(mask_logits > -stability_delta, dim=-...

[View in documentation](modular_sam2.py_docs.md)

### `attention_downsample_rate`

Occurrences: 1

Context: ...per().__init__()         downsample_rate = config.attention_downsample_rate if downsample_rate is None else downsample_rate  ...

[View in documentation](modular_sam2.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...2)         value = value.transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_sam2.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...,             key,             value,             attention_mask=None,             is_causal=self.is_causal,      ...

[View in documentation](modular_sam2.py_docs.md)

### `attention_similarity`

Occurrences: 10

Context: ...orch.Tensor,         value: torch.Tensor,         attention_similarity: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_sam2.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ...NCTIONS[self.config._attn_implementation]         attn_output, _ = attention_interface(             self,      ...

[View in documentation](modular_sam2.py_docs.md)

### `attn_weights`

Occurrences: 5

Context: ...query, key, value = torch.unbind(qkv, 2)          attn_weights = (query * self.scale) @ key.transpose(-2, -1)   ...

[View in documentation](modular_sam2.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...ils import (     ModelOutput,     TensorType,     auto_docstring,     logging, ) from ...utils.generic import Tran...

[View in documentation](modular_sam2.py_docs.md)

### `backbone_channel_list`

Occurrences: 1

Context: ...nn.ModuleList()         for in_channels in config.backbone_channel_list:             self.convs.append(                 n...

[View in documentation](modular_sam2.py_docs.md)

### `backbone_config`

Occurrences: 1

Context: ...     self.backbone = AutoModel.from_config(config.backbone_config)          self.neck = Sam2VisionNeck(config)     ...

[View in documentation](modular_sam2.py_docs.md)

### `backbone_feature_sizes`

Occurrences: 4

Context: ...fig.vision_config.num_feature_levels         self.backbone_feature_sizes = config.vision_config.backbone_feature_sizes    ...

[View in documentation](modular_sam2.py_docs.md)

### `backbone_output`

Occurrences: 3

Context: ...ues")          # Forward through backbone         backbone_output = self.backbone(pixel_values, **kwargs)         h...

[View in documentation](modular_sam2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config_class = Sam2Config     base_model_prefix = "sam2"     main_input_name = "pixel_values"    ...

[View in documentation](modular_sam2.py_docs.md)

### `batch_obj_inds`

Occurrences: 3

Context: ...rgmax(pred_masks, dim=0, keepdim=True)         # "batch_obj_inds": object index of each object slice (along dim 0)...

[View in documentation](modular_sam2.py_docs.md)

### `batch_size`

Occurrences: 49

Context: ...atial location in pred_masks.         """         batch_size = pred_masks.size(0)         if batch_size == 1: ...

[View in documentation](modular_sam2.py_docs.md)

### `best_multimask_iou_scores`

Occurrences: 2

Context: ..._scores_inds_expanded)  # [B, P, 1, H, W]         best_multimask_iou_scores = torch.gather(multimask_iou_scores, 2, best_scor...

[View in documentation](modular_sam2.py_docs.md)

### `best_multimask_logits`

Occurrences: 2

Context: ...(-2), multimask_logits.size(-1)         )         best_multimask_logits = torch.gather(multimask_logits, 2, best_scores_i...

[View in documentation](modular_sam2.py_docs.md)

### `best_scores_inds`

Occurrences: 3

Context: ...ask_iou_scores = all_iou_scores[:, :, 1:]         best_scores_inds = torch.argmax(multimask_iou_scores, dim=-1)  # [...

[View in documentation](modular_sam2.py_docs.md)

### `best_scores_inds_expanded`

Occurrences: 4

Context: ...x(multimask_iou_scores, dim=-1)  # [B, P]         best_scores_inds_expanded = best_scores_inds.unsqueeze(-1).unsqueeze(-1).un...

[View in documentation](modular_sam2.py_docs.md)

### `block_idx`

Occurrences: 7

Context: ...m2HieraDetConfig,         stage_idx: int,         block_idx: int,         total_block_idx: int,     ):       ...

[View in documentation](modular_sam2.py_docs.md)

### `block_module`

Occurrences: 2

Context: ...   intermediate_hidden_states = ()         for i, block_module in enumerate(self.blocks):             hidden_sta...

[View in documentation](modular_sam2.py_docs.md)

### `blocks_per_stage`

Occurrences: 4

Context: ...    )         self.stage_ends = (np.cumsum(config.blocks_per_stage) - 1).tolist()         self.blocks = nn.ModuleLis...

[View in documentation](modular_sam2.py_docs.md)

### `ceil_mode`

Occurrences: 1

Context: ...x, kernel_size=query_stride, stride=query_stride, ceil_mode=False)     # (B, C, H', W') -> (B, H', W', C)    ...

[View in documentation](modular_sam2.py_docs.md)

### `check_model_inputs`

Occurrences: 4

Context: ... from ...utils.generic import TransformersKwargs, check_model_inputs from ..auto import AutoModel from ..maskformer.mo...

[View in documentation](modular_sam2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...der the License. """PyTorch SAM 2 model."""  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modular_sam2.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...g class Sam2PreTrainedModel(PreTrainedModel):     config_class = Sam2Config     base_model_prefix = "sam2"     m...

[View in documentation](modular_sam2.py_docs.md)

### `corner_embedding`

Occurrences: 6

Context: ..., (0, 0, 0, 1), mode="constant", value=0)         corner_embedding = self.shared_embedding(coords, (self.input_image...

[View in documentation](modular_sam2.py_docs.md)

### `cross_attn_image_to_token`

Occurrences: 1

Context: ...4 = nn.LayerNorm(config.hidden_size)         self.cross_attn_image_to_token = Sam2Attention(config)          self.skip_first_...

[View in documentation](modular_sam2.py_docs.md)

### `cross_attn_token_to_image`

Occurrences: 1

Context: ... = nn.LayerNorm(config.hidden_size)          self.cross_attn_token_to_image = Sam2Attention(config)         self.layer_norm2 ...

[View in documentation](modular_sam2.py_docs.md)

### `current_mlp`

Occurrences: 2

Context: ...for i in range(self.num_mask_tokens):             current_mlp = self.output_hypernetworks_mlps[i]             h...

[View in documentation](modular_sam2.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ... return output_masks   @dataclass @auto_docstring(custom_intro="Base class for the vision encoder's outputs.") c...

[View in documentation](modular_sam2.py_docs.md)

### `data_format`

Occurrences: 5

Context: ...tional[Union[float, list[float]]] = None,         data_format: Optional[ChannelDimension] = None,         **kwa...

[View in documentation](modular_sam2.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modular_sam2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_sam2.py_docs.md)

### `default_to_square`

Occurrences: 3

Context: ...    mask_size: Optional[SizeDict] = None,         default_to_square: Optional[bool] = None,         image_mean: Optio...

[View in documentation](modular_sam2.py_docs.md)

### `dense_embeddings`

Occurrences: 2

Context: ...to(input_masks.dtype)          sparse_embeddings, dense_embeddings = self.prompt_encoder(             input_points=i...

[View in documentation](modular_sam2.py_docs.md)

### `dense_prompt_embeddings`

Occurrences: 4

Context: ...  sparse_prompt_embeddings: torch.Tensor,         dense_prompt_embeddings: torch.Tensor,         multimask_output: bool,   ...

[View in documentation](modular_sam2.py_docs.md)

### `different`

Occurrences: 2

Context: ...(`list[torch.Tensor]`): List of feature maps from different levels.                 - feature_maps_position_e...

[View in documentation](modular_sam2.py_docs.md)

### `dim_out`

Occurrences: 16

Context: ...ig: Sam2HieraDetConfig,         dim: int,         dim_out: int,         num_attention_heads: int,         q...

[View in documentation](modular_sam2.py_docs.md)

### `do_convert_rgb`

Occurrences: 5

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True      valid_kwargs = Sam2FastImageProcessor...

[View in documentation](modular_sam2.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...6}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True      valid_kwarg...

[View in documentation](modular_sam2.py_docs.md)

### `do_pad`

Occurrences: 1

Context: ...ImageProcessorKwargs      # modular artefacts     do_pad = None     pad_size = None     mask_pad_size = No...

[View in documentation](modular_sam2.py_docs.md)

### `do_pool`

Occurrences: 3

Context: ...rn fpn_hidden_states, fpn_position_encoding   def do_pool(x: torch.Tensor, query_stride: Optional[int] = No...

[View in documentation](modular_sam2.py_docs.md)

### `do_rescale`

Occurrences: 2

Context: ...ght": 256, "width": 256}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](modular_sam2.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...    mask_size = {"height": 256, "width": 256}     do_resize = True     do_rescale = True     do_normalize = T...

[View in documentation](modular_sam2.py_docs.md)

### `downsample_rate`

Occurrences: 6

Context: ...  values.     """      def __init__(self, config, downsample_rate=None):         super().__init__()         downsam...

[View in documentation](modular_sam2.py_docs.md)

### `dynamic_multimask_stability_delta`

Occurrences: 3

Context: ...nfig.dynamic_multimask_via_stability         self.dynamic_multimask_stability_delta = config.dynamic_multimask_stability_delta       ...

[View in documentation](modular_sam2.py_docs.md)

### `dynamic_multimask_stability_thresh`

Occurrences: 3

Context: ...ig.dynamic_multimask_stability_delta         self.dynamic_multimask_stability_thresh = config.dynamic_multimask_stability_thresh      ...

[View in documentation](modular_sam2.py_docs.md)

### `dynamic_multimask_via_stability`

Occurrences: 3

Context: ...idden_size, self.hidden_size, 1, 3)          self.dynamic_multimask_via_stability = config.dynamic_multimask_via_stability         ...

[View in documentation](modular_sam2.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...oWayAttentionBlock,     SamTwoWayTransformer,     eager_attention_forward, ) from ..vitdet.modeling_vitdet import window_pa...

[View in documentation](modular_sam2.py_docs.md)

### `embed_dim_per_stage`

Occurrences: 3

Context: ... of stage         self.dim = (             config.embed_dim_per_stage[stage_idx - 1]             if stage_idx > 0 and b...

[View in documentation](modular_sam2.py_docs.md)

### `expand_as`

Occurrences: 3

Context: ...dding[:, :, 2, :] = self.not_a_point_embed.weight.expand_as(corner_embedding[:, :, 2, :])         return corn...

[View in documentation](modular_sam2.py_docs.md)

### `expected_ndims`

Occurrences: 1

Context: ...        images=segmentation_maps,                 expected_ndims=2,                 do_convert_rgb=False,         ...

[View in documentation](modular_sam2.py_docs.md)

### `feat_size`

Occurrences: 4

Context: ...      feat.permute(1, 2, 0).view(batch_size, -1, *feat_size)             for feat, feat_size in zip(feature_m...

[View in documentation](modular_sam2.py_docs.md)

### `feature_map`

Occurrences: 2

Context: ...flatten NxCxHxW to HWxNxC         feature_maps = [feature_map.flatten(2).permute(2, 0, 1) for feature_map in fe...

[View in documentation](modular_sam2.py_docs.md)

### `feature_map_position_embedding`

Occurrences: 2

Context: ... feature_maps_position_embeddings = [             feature_map_position_embedding.flatten(2).permute(2, 0, 1)             for featu...

[View in documentation](modular_sam2.py_docs.md)

### `feature_maps`

Occurrences: 19

Context: ...       batch_size = pixel_values.shape[0]         feature_maps, _, _, _ = self.get_image_features(pixel_values, ...

[View in documentation](modular_sam2.py_docs.md)

### `feature_maps_position_embeddings`

Occurrences: 5

Context: ...ure maps from different levels.                 - feature_maps_position_embeddings (`list[torch.Tensor]`): List of positional embedd...

[View in documentation](modular_sam2.py_docs.md)

### `forward`

Occurrences: 13

Context: ... padding=config.patch_padding,         )      def forward(self, pixel_values):         _, num_channels, hei...

[View in documentation](modular_sam2.py_docs.md)

### `fpn_hidden_size`

Occurrences: 3

Context: ... = Sam2SinePositionEmbedding(num_pos_feats=config.fpn_hidden_size // 2, normalize=True)         self.convs = nn.Mod...

[View in documentation](modular_sam2.py_docs.md)

### `fpn_hidden_states`

Occurrences: 12

Context: ...at the output of the last layer of the model.     fpn_hidden_states (`tuple(torch.FloatTensor)`):         Tuple of `t...

[View in documentation](modular_sam2.py_docs.md)

### `fpn_kernel_size`

Occurrences: 1

Context: ...dden_size,                     kernel_size=config.fpn_kernel_size,                     stride=config.fpn_stride,   ...

[View in documentation](modular_sam2.py_docs.md)

### `fpn_padding`

Occurrences: 1

Context: ...ig.fpn_stride,                     padding=config.fpn_padding,                 ),             )         self.fp...

[View in documentation](modular_sam2.py_docs.md)

### `fpn_position_encoding`

Occurrences: 11

Context: ...e maps from the Feature Pyramid Network neck.     fpn_position_encoding (`tuple(torch.FloatTensor)`):         Tuple of `t...

[View in documentation](modular_sam2.py_docs.md)

### `fpn_stride`

Occurrences: 1

Context: ...pn_kernel_size,                     stride=config.fpn_stride,                     padding=config.fpn_padding, ...

[View in documentation](modular_sam2.py_docs.md)

### `fpn_top_down_levels`

Occurrences: 3

Context: ...ng,                 ),             )         self.fpn_top_down_levels = config.fpn_top_down_levels      def forward(sel...

[View in documentation](modular_sam2.py_docs.md)

### `from`

Occurrences: 42

Context: ...ns under the License. """PyTorch SAM 2 model."""  from collections.abc import Callable from dataclasses ...

[View in documentation](modular_sam2.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...onfig = config          self.backbone = AutoModel.from_config(config.backbone_config)          self.neck = Sam2...

[View in documentation](modular_sam2.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...i], np.ndarray):                 masks[i] = torch.from_numpy(masks[i])             elif not isinstance(masks[i...

[View in documentation](modular_sam2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...del, AutoProcessor          >>> model = AutoModel.from_pretrained("danelcsb/sam2.1_hiera_tiny")         >>> process...

[View in documentation](modular_sam2.py_docs.md)

### `get_image_embeddings`

Occurrences: 2

Context: ...el x height x width      @torch.no_grad()     def get_image_embeddings(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_sam2.py_docs.md)

### `get_image_features`

Occurrences: 3

Context: ...ues.shape[0]         feature_maps, _, _, _ = self.get_image_features(pixel_values, **kwargs)          # add no memory ...

[View in documentation](modular_sam2.py_docs.md)

### `get_image_wide_positional_embeddings`

Occurrences: 2

Context: ...f.hidden_dim))          self.post_init()      def get_image_wide_positional_embeddings(self) -> torch.Tensor:         size = self.prompt...

[View in documentation](modular_sam2.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...ck)                 total_block_idx += 1      def get_input_embeddings(self):         return self.patch_embed      def _...

[View in documentation](modular_sam2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...onfig,     Sam2VisionConfig, )   logger = logging.get_logger(__name__)   class Sam2FastImageProcessorKwargs(Im...

[View in documentation](modular_sam2.py_docs.md)

### `get_size_dict`

Occurrences: 3

Context: ...om ...image_processing_utils import BatchFeature, get_size_dict from ...image_processing_utils_fast import BaseIm...

[View in documentation](modular_sam2.py_docs.md)

### `global_attention_blocks`

Occurrences: 1

Context: ...self.window_size = 0 if total_block_idx in config.global_attention_blocks else self.window_size         # use query stride ...

[View in documentation](modular_sam2.py_docs.md)

### `head_dim`

Occurrences: 6

Context: ...num_attention_heads = num_attention_heads         head_dim = dim_out // num_attention_heads         self.sca...

[View in documentation](modular_sam2.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...      num_layers=2,             activation=config.hidden_act,         )         if self.dim != self.dim_out:  ...

[View in documentation](modular_sam2.py_docs.md)

### `hidden_dim`

Occurrences: 7

Context: ...__(         self,         input_dim: int,         hidden_dim: int,         output_dim: int,         num_layers...

[View in documentation](modular_sam2.py_docs.md)

### `hidden_size`

Occurrences: 39

Context: ...loatTensor` of shape `(batch_size, height, width, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modular_sam2.py_docs.md)

### `hidden_states`

Occurrences: 52

Context: ...ngs corresponding to the `fpn_hidden_states`.     hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modular_sam2.py_docs.md)

### `high`

Occurrences: 5

Context: ...ch.FloatTensor` (one for each feature level, from high to low resolution) of shape         `(batch_size,...

[View in documentation](modular_sam2.py_docs.md)

### `high_resolution_features`

Occurrences: 4

Context: ...h.Tensor,         multimask_output: bool,         high_resolution_features: list[torch.Tensor],         attention_similarity...

[View in documentation](modular_sam2.py_docs.md)

### `hyper_in`

Occurrences: 2

Context: ...current_mlp(mask_tokens_out[:, :, i, :])]         hyper_in = torch.stack(hyper_in_list, dim=2)          _, n...

[View in documentation](modular_sam2.py_docs.md)

### `hyper_in_list`

Occurrences: 3

Context: ...ale_conv2(upscaled_embedding) + feat_s0)          hyper_in_list: list[torch.Tensor] = []         for i in range(s...

[View in documentation](modular_sam2.py_docs.md)

### `image_embedding_size`

Occurrences: 2

Context: ...nn.Embedding(1, config.hidden_size)          self.image_embedding_size = (config.image_size // config.patch_size, config...

[View in documentation](modular_sam2.py_docs.md)

### `image_embeddings`

Occurrences: 32

Context: ...ct score, indicating if an object is present.     image_embeddings (`tuple(torch.FloatTensor)`):         The feature...

[View in documentation](modular_sam2.py_docs.md)

### `image_mean`

Occurrences: 7

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_...

[View in documentation](modular_sam2.py_docs.md)

### `image_positional_embeddings`

Occurrences: 11

Context: ...,         image_embeddings: torch.Tensor,         image_positional_embeddings: torch.Tensor,         sparse_prompt_embeddings: ...

[View in documentation](modular_sam2.py_docs.md)

### `image_processing_sam_fast`

Occurrences: 1

Context: ...import MaskFormerSinePositionEmbedding from ..sam.image_processing_sam_fast import SamImageProcessorFast from ..sam.modeling_...

[View in documentation](modular_sam2.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...image_processing_utils import BatchFeature, get_size_dict from ...image_...

[View in documentation](modular_sam2.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ..._utils import BatchFeature, get_size_dict from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_utils...

[View in documentation](modular_sam2.py_docs.md)

### `image_size`

Occurrences: 10

Context: ...tTensor`):             Patch embeddings depend on image_size, patch_kernel_size, patch_stride and patch_paddin...

[View in documentation](modular_sam2.py_docs.md)

### `image_std`

Occurrences: 7

Context: ...LINEAR     image_mean = IMAGENET_DEFAULT_MEAN     image_std = IMAGENET_DEFAULT_STD     size = {"height": 1024...

[View in documentation](modular_sam2.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._utils_fast import BaseImageProcessorFast from ...image_utils import (     IMAGENET_DEFAULT_MEAN,     IMAGENET_...

[View in documentation](modular_sam2.py_docs.md)

### `images_kwargs`

Occurrences: 2

Context: ... = [image.shape[-2:] for image in images]         images_kwargs = kwargs.copy()         pixel_values = self._prep...

[View in documentation](modular_sam2.py_docs.md)

### `img_url`

Occurrences: 2

Context: ...rained("danelcsb/sam2.1_hiera_tiny")          >>> img_url = "https://huggingface.co/datasets/huggingface/do...

[View in documentation](modular_sam2.py_docs.md)

### `in_channels`

Occurrences: 3

Context: ...         self.convs = nn.ModuleList()         for in_channels in config.backbone_channel_list:             self...

[View in documentation](modular_sam2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ... import torch.nn.functional as F  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_sam2.py_docs.md)

### `input_boxes`

Occurrences: 8

Context: ...abels: Optional[torch.LongTensor] = None,         input_boxes: Optional[torch.FloatTensor] = None,         inpu...

[View in documentation](modular_sam2.py_docs.md)

### `input_coords`

Occurrences: 2

Context: ...ng", positional_embedding)      def forward(self, input_coords, input_shape=None):         """Positionally encod...

[View in documentation](modular_sam2.py_docs.md)

### `input_data_format`

Occurrences: 4

Context: ...mageInput],         do_convert_rgb: bool,         input_data_format: ChannelDimension,         device: Optional[Union...

[View in documentation](modular_sam2.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ....Module):     def __init__(         self,         input_dim: int,         hidden_dim: int,         output_dim...

[View in documentation](modular_sam2.py_docs.md)

### `input_image_size`

Occurrences: 5

Context: ...fig.image_size // config.patch_size)         self.input_image_size = config.image_size          self.point_embed = n...

[View in documentation](modular_sam2.py_docs.md)

### `input_labels`

Occurrences: 7

Context: ...ints: Optional[torch.FloatTensor] = None,         input_labels: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_sam2.py_docs.md)

### `input_masks`

Occurrences: 9

Context: ...oxes: Optional[torch.FloatTensor] = None,         input_masks: Optional[torch.LongTensor] = None,         image...

[View in documentation](modular_sam2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...= "sam2"     main_input_name = "pixel_values"     input_modalities = "image"     _supports_sdpa = True     _supports...

[View in documentation](modular_sam2.py_docs.md)

### `input_points`

Occurrences: 15

Context: ...lues: Optional[torch.FloatTensor] = None,         input_points: Optional[torch.FloatTensor] = None,         inpu...

[View in documentation](modular_sam2.py_docs.md)

### `input_shape`

Occurrences: 6

Context: ...l_embedding)      def forward(self, input_coords, input_shape=None):         """Positionally encode points that...

[View in documentation](modular_sam2.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 10

Context: ...at the output of the last layer of the model.     intermediate_hidden_states (`tuple[torch.FloatTensor]` of shape `(batch_size...

[View in documentation](modular_sam2.py_docs.md)

### `internal_dim`

Occurrences: 6

Context: ...elf.hidden_size = config.hidden_size         self.internal_dim = config.hidden_size // downsample_rate         s...

[View in documentation](modular_sam2.py_docs.md)

### `interpolated_mask`

Occurrences: 6

Context: ....tensors` or a list of `np.ndarray`")             interpolated_mask = F.interpolate(masks[i], original_size, mode="bi...

[View in documentation](modular_sam2.py_docs.md)

### `iou_head_depth`

Occurrences: 1

Context: ...         self.num_mask_tokens,             config.iou_head_depth,             sigmoid_output=True,         )      ...

[View in documentation](modular_sam2.py_docs.md)

### `iou_head_hidden_dim`

Occurrences: 1

Context: ...             self.hidden_size,             config.iou_head_hidden_dim,             self.num_mask_tokens,             co...

[View in documentation](modular_sam2.py_docs.md)

### `iou_pred`

Occurrences: 8

Context: ...      # Generate mask quality predictions         iou_pred = self.iou_prediction_head(iou_token_out)        ...

[View in documentation](modular_sam2.py_docs.md)

### `iou_prediction_head`

Occurrences: 3

Context: ...        super().__init__(config)         del self.iou_prediction_head         self.iou_prediction_head = Sam2FeedForwar...

[View in documentation](modular_sam2.py_docs.md)

### `iou_scores`

Occurrences: 5

Context: ...mageSegmentationOutput(ModelOutput):     r"""     iou_scores (`torch.FloatTensor` of shape `(batch_size, point...

[View in documentation](modular_sam2.py_docs.md)

### `iou_scores_out`

Occurrences: 2

Context: ...         best_multimask_logits,         )         iou_scores_out = torch.where(             is_stable.expand_as(si...

[View in documentation](modular_sam2.py_docs.md)

### `iou_token`

Occurrences: 2

Context: ...self.obj_score_token.weight,                 self.iou_token.weight,                 self.mask_tokens.weight, ...

[View in documentation](modular_sam2.py_docs.md)

### `iou_token_out`

Occurrences: 2

Context: ...mbedding,             **kwargs,         )         iou_token_out = point_embeddings[:, :, 1, :]         mask_token...

[View in documentation](modular_sam2.py_docs.md)

### `is_causal`

Occurrences: 6

Context: ....proj = nn.Linear(dim_out, dim_out)          self.is_causal = False      def forward(self, hidden_states: tor...

[View in documentation](modular_sam2.py_docs.md)

### `is_stable`

Occurrences: 3

Context: ...._get_stability_scores(singlemask_logits)         is_stable = stability_scores >= self.dynamic_multimask_stab...

[View in documentation](modular_sam2.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...self.hidden_size, self.internal_dim)         self.k_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modular_sam2.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...um_channels,             hidden_size,             kernel_size=config.patch_kernel_size,             stride=conf...

[View in documentation](modular_sam2.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...am2VisionEncoderOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, heigh...

[View in documentation](modular_sam2.py_docs.md)

### `lateral_features`

Occurrences: 6

Context: ... 1         for i in range(n, -1, -1):             lateral_features = hidden_states[i].permute(0, 3, 1, 2)           ...

[View in documentation](modular_sam2.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...f.layer_norm1 = nn.LayerNorm(self.dim, eps=config.layer_norm_eps)         # take window size from previous stage i...

[View in documentation](modular_sam2.py_docs.md)

### `layernorm_output`

Occurrences: 2

Context: ... hidden_states = residual + hidden_states         layernorm_output = self.layer_norm2(hidden_states)         hidden_...

[View in documentation](modular_sam2.py_docs.md)

### `low_res_masks`

Occurrences: 1

Context: ...icted low-resolution masks. This is an alias for `low_res_masks`. These masks need to be post-processed         b...

[View in documentation](modular_sam2.py_docs.md)

### `low_res_multimasks`

Occurrences: 2

Context: ...       input_masks=input_masks,         )         low_res_multimasks, iou_scores, _, object_score_logits = self.mask_d...

[View in documentation](modular_sam2.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...s = Sam2Config     base_model_prefix = "sam2"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modular_sam2.py_docs.md)

### `mask_decoder`

Occurrences: 5

Context: ...array]]`):                 Batched masks from the mask_decoder in (batch_size, num_channels, height, width) form...

[View in documentation](modular_sam2.py_docs.md)

### `mask_decoder_attentions`

Occurrences: 2

Context: ...      Attentions weights of the vision model.     mask_decoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modular_sam2.py_docs.md)

### `mask_decoder_config`

Occurrences: 2

Context: ...inedModel subclass so we need this         config.mask_decoder_config._attn_implementation = config._attn_implementatio...

[View in documentation](modular_sam2.py_docs.md)

### `mask_downsample`

Occurrences: 1

Context: ..._unexpected = [         r"^memory_.*",         r"^mask_downsample.*",         r"^object_pointer_proj.*",         r"...

[View in documentation](modular_sam2.py_docs.md)

### `mask_embed`

Occurrences: 1

Context: ...ng = Sam2PositionalEmbedding(config)         self.mask_embed = Sam2MaskEmbedding(config)         self.no_mask_...

[View in documentation](modular_sam2.py_docs.md)

### `mask_input_size`

Occurrences: 3

Context: ...fig.image_size // config.patch_size)         self.mask_input_size = (4 * config.image_size // config.patch_size, 4 ...

[View in documentation](modular_sam2.py_docs.md)

### `mask_inputs`

Occurrences: 1

Context: ...     if input_masks is not None:             # If mask_inputs is provided, downsize it into low-res mask input ...

[View in documentation](modular_sam2.py_docs.md)

### `mask_logits`

Occurrences: 5

Context: ...ility_thresh      def _get_stability_scores(self, mask_logits):         """         Compute stability scores of...

[View in documentation](modular_sam2.py_docs.md)

### `mask_logits_out`

Occurrences: 2

Context: ...ltimask output upon low stability scores.         mask_logits_out = torch.where(             is_stable[..., None, N...

[View in documentation](modular_sam2.py_docs.md)

### `mask_pad_size`

Occurrences: 1

Context: ...tefacts     do_pad = None     pad_size = None     mask_pad_size = None      def __init__(self, **kwargs: Unpack[S...

[View in documentation](modular_sam2.py_docs.md)

### `mask_size`

Occurrences: 11

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     mask_size (`dict[str, int]`, *optional*):         The size ...

[View in documentation](modular_sam2.py_docs.md)

### `mask_slice`

Occurrences: 8

Context: ...r output         if multimask_output:             mask_slice = slice(1, None)             masks = masks[:, :, ...

[View in documentation](modular_sam2.py_docs.md)

### `mask_threshold`

Occurrences: 3

Context: ...f,         masks,         original_sizes,         mask_threshold=0.0,         binarize=True,         max_hole_area...

[View in documentation](modular_sam2.py_docs.md)

### `mask_tokens`

Occurrences: 1

Context: ...      self.iou_token.weight,                 self.mask_tokens.weight,             ],             dim=0,        ...

[View in documentation](modular_sam2.py_docs.md)

### `mask_tokens_out`

Occurrences: 3

Context: ..._token_out = point_embeddings[:, :, 1, :]         mask_tokens_out = point_embeddings[:, :, 2 : (2 + self.num_mask_t...

[View in documentation](modular_sam2.py_docs.md)

### `max_hole_area`

Occurrences: 2

Context: ...ask_threshold=0.0,         binarize=True,         max_hole_area=0.0,         max_sprinkle_area=0.0,         apply...

[View in documentation](modular_sam2.py_docs.md)

### `max_obj_inds`

Occurrences: 3

Context: ...ks          device = pred_masks.device         # "max_obj_inds": object index of the object with the highest sco...

[View in documentation](modular_sam2.py_docs.md)

### `max_sprinkle_area`

Occurrences: 2

Context: ...binarize=True,         max_hole_area=0.0,         max_sprinkle_area=0.0,         apply_non_overlapping_constraints=Fa...

[View in documentation](modular_sam2.py_docs.md)

### `mlp_dim`

Occurrences: 1

Context: ...edForward(             config.hidden_size, config.mlp_dim, config.hidden_size, num_layers=config.num_hidden...

[View in documentation](modular_sam2.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...lf.dim_out,             int(self.dim_out * config.mlp_ratio),             self.dim_out,             num_layer...

[View in documentation](modular_sam2.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...ce/documentation-images/resolve/main/transformers/model_doc/sam-car.png"         >>> raw_image = Image.open(r...

[View in documentation](modular_sam2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...t,     pil_torch_interpolation_mapping, ) from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_sam2.py_docs.md)

### `modeling_maskformer`

Occurrences: 1

Context: ...ts from ..auto import AutoModel from ..maskformer.modeling_maskformer import MaskFormerSinePositionEmbedding from ..sam...

[View in documentation](modular_sam2.py_docs.md)

### `modeling_sam`

Occurrences: 1

Context: ..._sam_fast import SamImageProcessorFast from ..sam.modeling_sam import (     SamLayerNorm,     SamMaskDecoder,   ...

[View in documentation](modular_sam2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_sam2.py_docs.md)

### `modeling_vitdet`

Occurrences: 1

Context: ...mer,     eager_attention_forward, ) from ..vitdet.modeling_vitdet import window_partition, window_unpartition from ...

[View in documentation](modular_sam2.py_docs.md)

### `multi`

Occurrences: 1

Context: ...below a threshold, we instead select from         multi-mask outputs (based on output token 1~3) the mask...

[View in documentation](modular_sam2.py_docs.md)

### `multimask`

Occurrences: 2

Context: ...racking.         """         # The best mask from multimask output tokens (1~3)         multimask_logits = al...

[View in documentation](modular_sam2.py_docs.md)

### `multimask_iou_scores`

Occurrences: 3

Context: ..._logits = all_mask_logits[:, :, 1:, :, :]         multimask_iou_scores = all_iou_scores[:, :, 1:]         best_scores_in...

[View in documentation](modular_sam2.py_docs.md)

### `multimask_logits`

Occurrences: 4

Context: ...t mask from multimask output tokens (1~3)         multimask_logits = all_mask_logits[:, :, 1:, :, :]         multima...

[View in documentation](modular_sam2.py_docs.md)

### `multimask_output`

Occurrences: 8

Context: ...   dense_prompt_embeddings: torch.Tensor,         multimask_output: bool,         high_resolution_features: list[tor...

[View in documentation](modular_sam2.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ..._size, point_batch_size = query.shape[:2]         new_shape = (batch_size * point_batch_size, -1, self.num_at...

[View in documentation](modular_sam2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...   _supports_attention_backend = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modular_sam2.py_docs.md)

### `no_mask_embed`

Occurrences: 1

Context: ...sk_embed = Sam2MaskEmbedding(config)         self.no_mask_embed = nn.Embedding(1, config.hidden_size)          se...

[View in documentation](modular_sam2.py_docs.md)

### `no_memory_embedding`

Occurrences: 5

Context: ...nstance(module, Sam2Model):             if module.no_memory_embedding is not None:                 init.zeros_(module.n...

[View in documentation](modular_sam2.py_docs.md)

### `no_memory_positional_encoding`

Occurrences: 1

Context: ...positional_encoding_projection_layer.*",         "no_memory_positional_encoding",         "no_object_pointer",         "occlusion...

[View in documentation](modular_sam2.py_docs.md)

### `no_object_pointer`

Occurrences: 1

Context: ...        "no_memory_positional_encoding",         "no_object_pointer",         "occlusion_spatial_embedding_parameter"...

[View in documentation](modular_sam2.py_docs.md)

### `not_a_point_embed`

Occurrences: 3

Context: ...elf.hidden_size = config.hidden_size         self.not_a_point_embed = nn.Embedding(1, config.hidden_size)      def _e...

[View in documentation](modular_sam2.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...,         dim: int,         dim_out: int,         num_attention_heads: int,         query_stride: Optional[tuple[int, i...

[View in documentation](modular_sam2.py_docs.md)

### `num_attention_heads_per_stage`

Occurrences: 1

Context: ...f.dim_out,             num_attention_heads=config.num_attention_heads_per_stage[stage_idx],             query_stride=self.query_s...

[View in documentation](modular_sam2.py_docs.md)

### `num_boxes`

Occurrences: 1

Context: ...boxes (`torch.FloatTensor` of shape `(batch_size, num_boxes, 4)`):             Input boxes for the points, th...

[View in documentation](modular_sam2.py_docs.md)

### `num_channels`

Occurrences: 13

Context: ...tched masks from the mask_decoder in (batch_size, num_channels, height, width) format.             original_size...

[View in documentation](modular_sam2.py_docs.md)

### `num_feature_levels`

Occurrences: 7

Context: ...  self.neck = Sam2VisionNeck(config)         self.num_feature_levels = config.num_feature_levels          self.post_in...

[View in documentation](modular_sam2.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Atte...

[View in documentation](modular_sam2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ig.mlp_dim, config.hidden_size, num_layers=config.num_hidden_layers         )         self.layer_norm3 = nn.LayerNorm...

[View in documentation](modular_sam2.py_docs.md)

### `num_layers`

Occurrences: 6

Context: ...hidden_dim: int,         output_dim: int,         num_layers: int,         activation: str = "relu",         s...

[View in documentation](modular_sam2.py_docs.md)

### `num_mask_tokens`

Occurrences: 3

Context: ...     config.iou_head_hidden_dim,             self.num_mask_tokens,             config.iou_head_depth,             s...

[View in documentation](modular_sam2.py_docs.md)

### `num_masks`

Occurrences: 2

Context: ...tTensor` of shape `(batch_size, point_batch_size, num_masks)`):         The Intersection over Union (IoU) sco...

[View in documentation](modular_sam2.py_docs.md)

### `num_point_embeddings`

Occurrences: 1

Context: ...e          self.point_embed = nn.Embedding(config.num_point_embeddings, config.hidden_size)         self.hidden_size = c...

[View in documentation](modular_sam2.py_docs.md)

### `num_points`

Occurrences: 2

Context: ...oints (`torch.FloatTensor` of shape `(batch_size, num_points, 2)`):             Input 2D spatial points, this ...

[View in documentation](modular_sam2.py_docs.md)

### `num_pos_feats`

Occurrences: 1

Context: ...elf.position_encoding = Sam2SinePositionEmbedding(num_pos_feats=config.fpn_hidden_size // 2, normalize=True)     ...

[View in documentation](modular_sam2.py_docs.md)

### `num_query_pool_stages`

Occurrences: 1

Context: ...   config.query_stride if 0 < stage_idx <= config.num_query_pool_stages and block_idx == 0 else None         )          s...

[View in documentation](modular_sam2.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch import torch.nn as nn import t...

[View in documentation](modular_sam2.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...self.hidden_size, self.internal_dim)         self.o_proj = nn.Linear(self.internal_dim, self.hidden_size) ...

[View in documentation](modular_sam2.py_docs.md)

### `obj_score_token`

Occurrences: 2

Context: ...size // 4, kernel_size=1, stride=1)          self.obj_score_token = nn.Embedding(1, self.hidden_size)         self....

[View in documentation](modular_sam2.py_docs.md)

### `object_pointer_proj`

Occurrences: 1

Context: ...ry_.*",         r"^mask_downsample.*",         r"^object_pointer_proj.*",         r"^temporal_positional_encoding_proje...

[View in documentation](modular_sam2.py_docs.md)

### `object_score_logits`

Occurrences: 7

Context: ...sor to be brought to the original image size.     object_score_logits (`torch.FloatTensor` of shape `(batch_size, point...

[View in documentation](modular_sam2.py_docs.md)

### `occlusion_spatial_embedding_parameter`

Occurrences: 1

Context: ..._encoding",         "no_object_pointer",         "occlusion_spatial_embedding_parameter",     ]      def __init__(self, config: Sam2Confi...

[View in documentation](modular_sam2.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ..._labels is None:             input_labels = torch.ones_like(input_points[:, :, :, 0], dtype=torch.int, device...

[View in documentation](modular_sam2.py_docs.md)

### `original_size`

Occurrences: 3

Context: ...at, where (height, width)             is given by original_size.         """         if isinstance(original_sizes...

[View in documentation](modular_sam2.py_docs.md)

### `original_sizes`

Occurrences: 10

Context: ...nput_data_format, device=device         )         original_sizes = [image.shape[-2:] for image in images]         ...

[View in documentation](modular_sam2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=in_channels,                     out_channels=config.fpn_hidden_size,                     kerne...

[View in documentation](modular_sam2.py_docs.md)

### `output_attentions`

Occurrences: 4

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modular_sam2.py_docs.md)

### `output_channels`

Occurrences: 1

Context: ...dings (`torch.FloatTensor` of shape `(batch_size, output_channels, window_size, window_size)`):             Image e...

[View in documentation](modular_sam2.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ... input_dim: int,         hidden_dim: int,         output_dim: int,         num_layers: int,         activation...

[View in documentation](modular_sam2.py_docs.md)

### `output_hidden_states`

Occurrences: 3

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modular_sam2.py_docs.md)

### `output_hypernetworks_mlps`

Occurrences: 1

Context: ....num_mask_tokens):             current_mlp = self.output_hypernetworks_mlps[i]             hyper_in_list += [current_mlp(mask...

[View in documentation](modular_sam2.py_docs.md)

### `output_masks`

Occurrences: 3

Context: ...cted components kernel for postprocessing         output_masks = []         for i, original_size in enumerate(or...

[View in documentation](modular_sam2.py_docs.md)

### `output_tokens`

Occurrences: 5

Context: ...pe[1]         # Concatenate output tokens         output_tokens = torch.cat(             [                 self.o...

[View in documentation](modular_sam2.py_docs.md)

### `pad_h`

Occurrences: 2

Context: ...          H, W = residual.shape[1:3]              pad_h = (window_size - H % window_size) % window_size  ...

[View in documentation](modular_sam2.py_docs.md)

### `pad_hw`

Occurrences: 3

Context: ...hidden_states.shape[2]             hidden_states, pad_hw = window_partition(hidden_states, window_size)   ...

[View in documentation](modular_sam2.py_docs.md)

### `pad_image`

Occurrences: 2

Context: ...geProcessorFast.__init__(self, **kwargs)      def pad_image(self):         raise NotImplementedError("No pad_...

[View in documentation](modular_sam2.py_docs.md)

### `pad_size`

Occurrences: 1

Context: ...gs      # modular artefacts     do_pad = None     pad_size = None     mask_pad_size = None      def __init__...

[View in documentation](modular_sam2.py_docs.md)

### `pad_w`

Occurrences: 2

Context: ...size - H % window_size) % window_size             pad_w = (window_size - W % window_size) % window_size  ...

[View in documentation](modular_sam2.py_docs.md)

### `param_name`

Occurrences: 1

Context: ...  mask_size = SizeDict(**get_size_dict(mask_size, param_name="mask_size"))         if isinstance(image_mean, l...

[View in documentation](modular_sam2.py_docs.md)

### `patch_embed`

Occurrences: 3

Context: ...):         super().__init__(config)          self.patch_embed = Sam2PatchEmbeddings(config)         # Windowed ...

[View in documentation](modular_sam2.py_docs.md)

### `patch_kernel_size`

Occurrences: 2

Context: ...           Patch embeddings depend on image_size, patch_kernel_size, patch_stride and patch_padding     """      def ...

[View in documentation](modular_sam2.py_docs.md)

### `patch_padding`

Occurrences: 2

Context: ...n image_size, patch_kernel_size, patch_stride and patch_padding     """      def __init__(self, config: Sam2Hiera...

[View in documentation](modular_sam2.py_docs.md)

### `patch_size`

Occurrences: 4

Context: ...age_embedding_size = (config.image_size // config.patch_size, config.image_size // config.patch_size)         ...

[View in documentation](modular_sam2.py_docs.md)

### `patch_stride`

Occurrences: 2

Context: ...beddings depend on image_size, patch_kernel_size, patch_stride and patch_padding     """      def __init__(self,...

[View in documentation](modular_sam2.py_docs.md)

### `pil_torch_interpolation_mapping`

Occurrences: 3

Context: ...eInput,     PILImageResampling,     SizeDict,     pil_torch_interpolation_mapping, ) from ...modeling_layers import GradientCheckpo...

[View in documentation](modular_sam2.py_docs.md)

### `pixel_values`

Occurrences: 34

Context: ... images, return_tensors=return_tensors, **kwargs).pixel_values      @auto_docstring     def preprocess(         ...

[View in documentation](modular_sam2.py_docs.md)

### `point_batch_size`

Occurrences: 16

Context: ...cores (`torch.FloatTensor` of shape `(batch_size, point_batch_size, num_masks)`):         The Intersection over Unio...

[View in documentation](modular_sam2.py_docs.md)

### `point_embed`

Occurrences: 4

Context: ...nput_image_size = config.image_size          self.point_embed = nn.Embedding(config.num_point_embeddings, confi...

[View in documentation](modular_sam2.py_docs.md)

### `point_embedding`

Occurrences: 9

Context: ....input_image_size, self.input_image_size)         point_embedding = self.shared_embedding(points, input_shape)     ...

[View in documentation](modular_sam2.py_docs.md)

### `point_embeddings`

Occurrences: 7

Context: ... else:             tokens = output_tokens         point_embeddings = tokens.to(self.iou_token.weight.dtype)         ...

[View in documentation](modular_sam2.py_docs.md)

### `pos_embed`

Occurrences: 11

Context: ...module, Sam2HieraDetModel):             if module.pos_embed is not None:                 init.zeros_(module.p...

[View in documentation](modular_sam2.py_docs.md)

### `pos_embed_window`

Occurrences: 4

Context: ...it.zeros_(module.pos_embed)             if module.pos_embed_window is not None:                 init.zeros_(module.p...

[View in documentation](modular_sam2.py_docs.md)

### `position_encoding`

Occurrences: 2

Context: ...it__()         self.config = config          self.position_encoding = Sam2SinePositionEmbedding(num_pos_feats=config....

[View in documentation](modular_sam2.py_docs.md)

### `positional_embedding`

Occurrences: 9

Context: ...nit__()         self.scale = config.scale         positional_embedding = self.scale * torch.randn((2, config.hidden_size...

[View in documentation](modular_sam2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ..._levels = config.num_feature_levels          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modular_sam2.py_docs.md)

### `post_process_masks`

Occurrences: 2

Context: ...s, max=-10.0))         return pred_masks      def post_process_masks(         self,         masks,         original_si...

[View in documentation](modular_sam2.py_docs.md)

### `pred_masks`

Occurrences: 16

Context: ...     def _apply_non_overlapping_constraints(self, pred_masks: torch.Tensor) -> torch.Tensor:         """      ...

[View in documentation](modular_sam2.py_docs.md)

### `pred_obj_score_head`

Occurrences: 2

Context: ... = nn.Embedding(1, self.hidden_size)         self.pred_obj_score_head = Sam2FeedForward(self.hidden_size, self.hidden_s...

[View in documentation](modular_sam2.py_docs.md)

### `preprocess`

Occurrences: 4

Context: ...kwargs).pixel_values      @auto_docstring     def preprocess(         self,         images: ImageInput,       ...

[View in documentation](modular_sam2.py_docs.md)

### `prev_features`

Occurrences: 8

Context: ...lf.fpn_top_down_levels or i == n:                 prev_features = lateral_features             else:             ...

[View in documentation](modular_sam2.py_docs.md)

### `prev_position_encoding`

Occurrences: 2

Context: ...lateral_features + top_down_features              prev_position_encoding = self.position_encoding(                 prev_fe...

[View in documentation](modular_sam2.py_docs.md)

### `previous`

Occurrences: 3

Context: ...super().__init__()          # take embed dim from previous stage if first block of stage         self.dim = ...

[View in documentation](modular_sam2.py_docs.md)

### `processed_segmentation_maps`

Occurrences: 4

Context: ...    if segmentation_maps is not None:             processed_segmentation_maps = self._prepare_image_like_inputs(               ...

[View in documentation](modular_sam2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ImagesKwargs, Unpack from ...utils import ...

[View in documentation](modular_sam2.py_docs.md)

### `proj_in`

Occurrences: 2

Context: ...self.activation = ACT2FN[activation]         self.proj_in = nn.Linear(input_dim, hidden_dim)         self.p...

[View in documentation](modular_sam2.py_docs.md)

### `proj_out`

Occurrences: 2

Context: ...n = nn.Linear(input_dim, hidden_dim)         self.proj_out = nn.Linear(hidden_dim, output_dim)         self....

[View in documentation](modular_sam2.py_docs.md)

### `prompt_encoder`

Occurrences: 5

Context: ...el.from_config(config.vision_config)         self.prompt_encoder = Sam2PromptEncoder(config.prompt_encoder_config)...

[View in documentation](modular_sam2.py_docs.md)

### `prompt_encoder_config`

Occurrences: 2

Context: ..._image_embedding = Sam2PositionalEmbedding(config.prompt_encoder_config)         self.vision_encoder = AutoModel.from_con...

[View in documentation](modular_sam2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...-0.5         self.is_causal = False          self.q_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modular_sam2.py_docs.md)

### `query_stride`

Occurrences: 16

Context: ..._position_encoding   def do_pool(x: torch.Tensor, query_stride: Optional[int] = None) -> torch.Tensor:     if qu...

[View in documentation](modular_sam2.py_docs.md)

### `raw_image`

Occurrences: 2

Context: ...n/transformers/model_doc/sam-car.png"         >>> raw_image = Image.open(requests.get(img_url, stream=True).r...

[View in documentation](modular_sam2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ....randn((2, config.hidden_size // 2))         self.register_buffer("positional_embedding", positional_embedding)    ...

[View in documentation](modular_sam2.py_docs.md)

### `repeat_interleave`

Occurrences: 4

Context: ...dings         image_embeddings = image_embeddings.repeat_interleave(point_batch_size, dim=0)         image_positional...

[View in documentation](modular_sam2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoModel, A...

[View in documentation](modular_sam2.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 4

Context: ...self._preprocess(images, **images_kwargs)         reshaped_input_sizes = [image.shape[-2:] for image in images]         ...

[View in documentation](modular_sam2.py_docs.md)

### `resize`

Occurrences: 4

Context: ...      The size `{"height": int, "width": int}` to resize the segmentation maps to.     """      mask_size:...

[View in documentation](modular_sam2.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...lf,         images: list["torch.Tensor"],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](modular_sam2.py_docs.md)

### `sam_tokens_out`

Occurrences: 2

Context: ...   iou_pred = iou_pred[:, :, mask_slice]          sam_tokens_out = mask_tokens_out[:, :, mask_slice]  # [b, 3, c] ...

[View in documentation](modular_sam2.py_docs.md)

### `scale_factor`

Occurrences: 1

Context: ...ures.to(dtype=torch.float32),                     scale_factor=2.0,                     mode="nearest",         ...

[View in documentation](modular_sam2.py_docs.md)

### `segmentation_maps`

Occurrences: 6

Context: ...        self,         images: ImageInput,         segmentation_maps: Optional[ImageInput] = None,         **kwargs: U...

[View in documentation](modular_sam2.py_docs.md)

### `segmentation_maps_kwargs`

Occurrences: 4

Context: ...hannelDimension.FIRST,             )              segmentation_maps_kwargs = kwargs.copy()             segmentation_maps_kwa...

[View in documentation](modular_sam2.py_docs.md)

### `self_attn`

Occurrences: 1

Context: ...e):         nn.Module.__init__(self)         self.self_attn = Sam2Attention(config, downsample_rate=1)       ...

[View in documentation](modular_sam2.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Attentions weights af...

[View in documentation](modular_sam2.py_docs.md)

### `shared_embedding`

Occurrences: 3

Context: ...g):         nn.Module.__init__(self)         self.shared_embedding = Sam2PositionalEmbedding(config)         self.ma...

[View in documentation](modular_sam2.py_docs.md)

### `shared_image_embedding`

Occurrences: 4

Context: ...eTrainedModel.__init__(self, config)         self.shared_image_embedding = Sam2PositionalEmbedding(config.prompt_encoder_c...

[View in documentation](modular_sam2.py_docs.md)

### `sigmoid_output`

Occurrences: 5

Context: ...s: int,         activation: str = "relu",         sigmoid_output: bool = False,     ):         super().__init__() ...

[View in documentation](modular_sam2.py_docs.md)

### `singlemask`

Occurrences: 1

Context: ...queeze(-1))  # [B, P, 1]          # The mask from singlemask output token 0 and its stability score         si...

[View in documentation](modular_sam2.py_docs.md)

### `singlemask_iou_scores`

Occurrences: 3

Context: ...logits = all_mask_logits[:, :, 0:1, :, :]         singlemask_iou_scores = all_iou_scores[:, :, 0:1]         stability_sco...

[View in documentation](modular_sam2.py_docs.md)

### `singlemask_logits`

Occurrences: 4

Context: ...sk output token 0 and its stability score         singlemask_logits = all_mask_logits[:, :, 0:1, :, :]         single...

[View in documentation](modular_sam2.py_docs.md)

### `skip_first_layer_pe`

Occurrences: 3

Context: ...def __init__(self, config: Sam2MaskDecoderConfig, skip_first_layer_pe: bool = False):         nn.Module.__init__(self) ...

[View in documentation](modular_sam2.py_docs.md)

### `sparse_embeddings`

Occurrences: 2

Context: ...                 ).to(input_masks.dtype)          sparse_embeddings, dense_embeddings = self.prompt_encoder(         ...

[View in documentation](modular_sam2.py_docs.md)

### `sparse_prompt_embeddings`

Occurrences: 6

Context: ...mage_positional_embeddings: torch.Tensor,         sparse_prompt_embeddings: torch.Tensor,         dense_prompt_embeddings: t...

[View in documentation](modular_sam2.py_docs.md)

### `stability_delta`

Occurrences: 3

Context: ...    mask_logits = mask_logits.flatten(-2)         stability_delta = self.dynamic_multimask_stability_delta         ...

[View in documentation](modular_sam2.py_docs.md)

### `stability_scores`

Occurrences: 4

Context: ...ogits > -stability_delta, dim=-1).float()         stability_scores = torch.where(area_u > 0, area_i / area_u, 1.0)  ...

[View in documentation](modular_sam2.py_docs.md)

### `stage_ends`

Occurrences: 2

Context: ....window_size_per_stage[0])         )         self.stage_ends = (np.cumsum(config.blocks_per_stage) - 1).tolist...

[View in documentation](modular_sam2.py_docs.md)

### `stage_idx`

Occurrences: 13

Context: ...self,         config: Sam2HieraDetConfig,         stage_idx: int,         block_idx: int,         total_block...

[View in documentation](modular_sam2.py_docs.md)

### `target_device`

Occurrences: 2

Context: ... self.prompt_encoder.image_embedding_size         target_device = self.shared_image_embedding.positional_embeddin...

[View in documentation](modular_sam2.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...age_embedding.positional_embedding.device         target_dtype = self.shared_image_embedding.positional_embeddin...

[View in documentation](modular_sam2.py_docs.md)

### `target_embedding`

Occurrences: 8

Context: ...imilarity: Optional[torch.Tensor] = None,         target_embedding: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_sam2.py_docs.md)

### `temporal_positional_encoding_projection_layer`

Occurrences: 1

Context: ...*",         r"^object_pointer_proj.*",         r"^temporal_positional_encoding_projection_layer.*",         "no_memory_positional_encoding",     ...

[View in documentation](modular_sam2.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...ch.int64)          return BatchFeature(data=data, tensor_type=kwargs["return_tensors"])      def _further_proce...

[View in documentation](modular_sam2.py_docs.md)

### `top_down_features`

Occurrences: 2

Context: ...ateral_features             else:                 top_down_features = F.interpolate(                     prev_feature...

[View in documentation](modular_sam2.py_docs.md)

### `torch`

Occurrences: 174

Context: ...import Optional, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_sam2.py_docs.md)

### `torch.nn`

Occurrences: 7

Context: ...al, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional as F  from ... i...

[View in documentation](modular_sam2.py_docs.md)

### `torch.nn.functional`

Occurrences: 5

Context: ...y as np import torch import torch.nn as nn import torch.nn.functional as F  from ... import initialization as init from...

[View in documentation](modular_sam2.py_docs.md)

### `total_block_idx`

Occurrences: 6

Context: ...  stage_idx: int,         block_idx: int,         total_block_idx: int,     ):         super().__init__()          ...

[View in documentation](modular_sam2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...mage         >>> import requests         >>> from transformers import AutoModel, AutoProcessor          >>> mode...

[View in documentation](modular_sam2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modular_sam2.py_docs.md)

### `upscale_layer_norm`

Occurrences: 1

Context: ...        upscaled_embedding = self.activation(self.upscale_layer_norm(upscaled_embedding))         upscaled_embedding =...

[View in documentation](modular_sam2.py_docs.md)

### `upscaled_embedding`

Occurrences: 9

Context: ...epeat_interleave(point_batch_size, dim=0)         upscaled_embedding = self.upscale_conv1(image_embeddings) + feat_s1 ...

[View in documentation](modular_sam2.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...self.hidden_size, self.internal_dim)         self.v_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modular_sam2.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...o_normalize = True     do_convert_rgb = True      valid_kwargs = Sam2FastImageProcessorKwargs      # modular art...

[View in documentation](modular_sam2.py_docs.md)

### `vision_attentions`

Occurrences: 7

Context: ...the vision model at the output of each stage.     vision_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modular_sam2.py_docs.md)

### `vision_config`

Occurrences: 4

Context: ...elf.vision_encoder = AutoModel.from_config(config.vision_config)         self.prompt_encoder = Sam2PromptEncoder(...

[View in documentation](modular_sam2.py_docs.md)

### `vision_encoder`

Occurrences: 2

Context: ...edding(config.prompt_encoder_config)         self.vision_encoder = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modular_sam2.py_docs.md)

### `vision_hidden_states`

Occurrences: 7

Context: ...hape `(batch_size, channels, height, width)`.     vision_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modular_sam2.py_docs.md)

### `vision_outputs`

Occurrences: 5

Context: ...ghts from the vision encoder.         """         vision_outputs: Sam2VisionEncoderOutput = self.vision_encoder(  ...

[View in documentation](modular_sam2.py_docs.md)

### `window_embed`

Occurrences: 3

Context: ... int]) -> torch.Tensor:         h, w = hw         window_embed = self.pos_embed_window         pos_embed = F.int...

[View in documentation](modular_sam2.py_docs.md)

### `window_partition`

Occurrences: 2

Context: ...n_forward, ) from ..vitdet.modeling_vitdet import window_partition, window_unpartition from .configuration_sam2 impo...

[View in documentation](modular_sam2.py_docs.md)

### `window_positional_embedding_background_size`

Occurrences: 1

Context: ...       torch.zeros(1, config.hidden_size, *config.window_positional_embedding_background_size)         )         self.pos_embed_window = nn.Par...

[View in documentation](modular_sam2.py_docs.md)

### `window_size`

Occurrences: 19

Context: ...evious stage if first block of stage         self.window_size = (             config.window_size_per_stage[stag...

[View in documentation](modular_sam2.py_docs.md)

### `window_size_per_stage`

Occurrences: 4

Context: ...e         self.window_size = (             config.window_size_per_stage[stage_idx - 1]             if stage_idx > 0 and b...

[View in documentation](modular_sam2.py_docs.md)

### `window_unpartition`

Occurrences: 2

Context: .....vitdet.modeling_vitdet import window_partition, window_unpartition from .configuration_sam2 import (     Sam2Config,...

[View in documentation](modular_sam2.py_docs.md)

### `x_embed`

Occurrences: 4

Context: ...       y_embed = grid.cumsum(dim=0) - 0.5         x_embed = grid.cumsum(dim=1) - 0.5         y_embed = y_em...

[View in documentation](modular_sam2.py_docs.md)

### `y_embed`

Occurrences: 4

Context: ...device=target_device, dtype=target_dtype)         y_embed = grid.cumsum(dim=0) - 0.5         x_embed = grid...

[View in documentation](modular_sam2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...0,             point_embedding,             torch.zeros_like(point_embedding),         )          # Add point ...

[View in documentation](modular_sam2.py_docs.md)

