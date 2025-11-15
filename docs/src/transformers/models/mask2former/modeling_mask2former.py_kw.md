# Keywords: modeling_mask2former.py

**File**: `src/transformers/models/mask2former/modeling_mask2former.py`
**Keywords extracted**: 472

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...file_utils import ModelOutput, is_scipy_a...

[View in documentation](modeling_mask2former.py_docs.md)

### `AutoImageProcessor`

Occurrences: 6

Context: ...   ```python         >>> from transformers import AutoImageProcessor, Mask2FormerForUniversalSegmentation         >>> ...

[View in documentation](modeling_mask2former.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossAttentions from ...model...

[View in documentation](modeling_mask2former.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossAttentions from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_mask2former.py_docs.md)

### `CityScapes`

Occurrences: 1

Context: ... torch          >>> # Load Mask2Former trained on CityScapes panoptic segmentation dataset         >>> image_p...

[View in documentation](modeling_mask2former.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...ies, _ = pred_logits.shape         criterion = nn.CrossEntropyLoss(weight=self.empty_weight)         idx = self._get...

[View in documentation](modeling_mask2former.py_docs.md)

### `DeformableDetrEncoder`

Occurrences: 2

Context: ...transformers.models.detr.modeling_deformable_detr.DeformableDetrEncoder with DeformableDetrEncoder->Mask2FormerPixelDecod...

[View in documentation](modeling_mask2former.py_docs.md)

### `DeformableDetrModel`

Occurrences: 2

Context: ...transformers.models.detr.modeling_deformable_detr.DeformableDetrModel with DeformableDetrModel->Mask2FormerPixelDecoder...

[View in documentation](modeling_mask2former.py_docs.md)

### `DeformableDetrMultiscaleDeformableAttention`

Occurrences: 2

Context: ...transformers.models.detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention class Mask2FormerPixelDecoderEncoderMultiscaleDef...

[View in documentation](modeling_mask2former.py_docs.md)

### `DetrAttention`

Occurrences: 1

Context: ...ified from transformers.models.detr.modeling_detr.DetrAttention with Detr->Mask2Former class Mask2FormerAttention...

[View in documentation](modeling_mask2former.py_docs.md)

### `DetrDecoder`

Occurrences: 1

Context: ...rmerMaskedAttentionDecoder compared to a standard DetrDecoder as an optimization     improvement.      Args:   ...

[View in documentation](modeling_mask2former.py_docs.md)

### `FloatTensor`

Occurrences: 95

Context: ...:     r"""     multi_scale_features (`tuple(torch.FloatTensor)`):         Tuple of multi-scale features of scal...

[View in documentation](modeling_mask2former.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ... requires_backends from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_mask2former.py_docs.md)

### `GroupNorm`

Occurrences: 5

Context: ...e_dim, kernel_size=1),                         nn.GroupNorm(32, feature_dim),                     )          ...

[View in documentation](modeling_mask2former.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2022 Meta Platforms, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_mask2former.py_docs.md)

### `Image`

Occurrences: 7

Context: ... [Masked-attention Mask Transformer for Universal Image         Segmentation](https://huggingface.co/pape...

[View in documentation](modeling_mask2former.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...        )          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_mask2former.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ... of tuples.             level_start_index (`torch.LongTensor`, *optional*):                 Level start index....

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerAttention`

Occurrences: 2

Context: ...g_detr.DetrAttention with Detr->Mask2Former class Mask2FormerAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerConfig`

Occurrences: 19

Context: ...d_backbone from .configuration_mask2former import Mask2FormerConfig   if is_scipy_available():     from scipy.optimiz...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerForUniversalSegmentation`

Occurrences: 8

Context: ...e/semantic/panoptic segmentation.     """ ) class Mask2FormerForUniversalSegmentation(Mask2FormerPreTrainedModel):     main_input_name ...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerForUniversalSegmentationOutput`

Occurrences: 4

Context: ...(     custom_intro="""     Class for outputs of [`Mask2FormerForUniversalSegmentationOutput`].      This output can be directly passed to [`~...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerHungarianMatcher`

Occurrences: 2

Context: ...r/blob/main/mask2former/modeling/matcher.py class Mask2FormerHungarianMatcher(nn.Module):     """This class computes an assignm...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerLoss`

Occurrences: 2

Context: ...blob/main/mask2former/modeling/criterion.py class Mask2FormerLoss(nn.Module):     def __init__(self, config: Mask2F...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerMLPPredictionHead`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class Mask2FormerMLPPredictionHead(nn.Module):     def __init__(self, input_dim: int...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerMaskPredictor`

Occurrences: 2

Context: ...config.hidden_dim)          self.mask_predictor = Mask2FormerMaskPredictor(             hidden_size=config.hidden_dim,      ...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerMaskedAttentionDecoder`

Occurrences: 9

Context: ...gits from                 the inner layers of the Mask2FormerMaskedAttentionDecoder.          Returns:             losses (`dict[str,...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerMaskedAttentionDecoderLayer`

Occurrences: 6

Context: ...return attn_output, attn_weights_reshaped   class Mask2FormerMaskedAttentionDecoderLayer(GradientCheckpointingLayer):     """     The Mask...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerMaskedAttentionDecoderOutput`

Occurrences: 3

Context: ...of them gone through a layernorm.     """ ) class Mask2FormerMaskedAttentionDecoderOutput(BaseModelOutputWithCrossAttentions):     r"""    ...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerModel`

Occurrences: 4

Context: ...(     custom_intro="""     Class for outputs of [`Mask2FormerModel`]. This class returns all the needed hidden state...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerModelOutput`

Occurrences: 3

Context: ...den states to compute the logits.     """ ) class Mask2FormerModelOutput(ModelOutput):     r"""     encoder_last_hidden_st...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerPixelDecoder`

Occurrences: 4

Context: ...etr.DeformableDetrModel with DeformableDetrModel->Mask2FormerPixelDecoder class Mask2FormerPixelDecoder(nn.Module):     def...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerPixelDecoderEncoderLayer`

Occurrences: 3

Context: ...         return output, attention_weights   class Mask2FormerPixelDecoderEncoderLayer(nn.Module):     def __init__(self, config: Mask2F...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerPixelDecoderEncoderMultiscaleDeformableAttention`

Occurrences: 3

Context: ...DeformableDetrMultiscaleDeformableAttention class Mask2FormerPixelDecoderEncoderMultiscaleDeformableAttention(nn.Module):     """     Multiscale deformable att...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerPixelDecoderEncoderOnly`

Occurrences: 3

Context: ...DeformableDetrEncoder with DeformableDetrEncoder->Mask2FormerPixelDecoderEncoderOnly class Mask2FormerPixelDecoderEncoderOnly(nn.Modul...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerPixelDecoderOutput`

Occurrences: 2

Context: ...ures and the multiscale features.     """ ) class Mask2FormerPixelDecoderOutput(ModelOutput):     r"""     multi_scale_features (...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerPixelLevelModule`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class Mask2FormerPixelLevelModule(nn.Module):     def __init__(self, config: Mask2F...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerPixelLevelModuleOutput`

Occurrences: 3

Context: ... strategy** defined in the paper.     """ ) class Mask2FormerPixelLevelModuleOutput(ModelOutput):     r"""     encoder_last_hidden_st...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerPreTrainedModel`

Occurrences: 4

Context: ...    return decoder_output   @auto_docstring class Mask2FormerPreTrainedModel(PreTrainedModel):     config: Mask2FormerConfig  ...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerPredictionBlock`

Occurrences: 2

Context: ...redictionBlock with MaskFormer->Mask2Former class Mask2FormerPredictionBlock(nn.Module):     def __init__(self, in_dim: int, o...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerSinePositionEmbedding`

Occurrences: 3

Context: ...itionEmbedding with MaskFormer->Mask2Former class Mask2FormerSinePositionEmbedding(nn.Module):     """     This is a more standard v...

[View in documentation](modeling_mask2former.py_docs.md)

### `Mask2FormerTransformerModule`

Occurrences: 3

Context: ...      return outputs_mask, attention_mask   class Mask2FormerTransformerModule(nn.Module):     """     The Mask2Former's transfo...

[View in documentation](modeling_mask2former.py_docs.md)

### `MaskFormer`

Occurrences: 2

Context: ...g_maskformer.MaskFormerSinePositionEmbedding with MaskFormer->Mask2Former class Mask2FormerSinePositionEmbeddi...

[View in documentation](modeling_mask2former.py_docs.md)

### `MaskFormerSinePositionEmbedding`

Occurrences: 1

Context: ...ransformers.models.maskformer.modeling_maskformer.MaskFormerSinePositionEmbedding with MaskFormer->Mask2Former class Mask2FormerSin...

[View in documentation](modeling_mask2former.py_docs.md)

### `ModelOutput`

Occurrences: 7

Context: ...tivations import ACT2FN from ...file_utils import ModelOutput, is_scipy_available, requires_backends from ...mo...

[View in documentation](modeling_mask2former.py_docs.md)

### `ModuleList`

Occurrences: 4

Context: ...dropout = config.dropout         self.layers = nn.ModuleList(             [Mask2FormerPixelDecoderEncoderLayer...

[View in documentation](modeling_mask2former.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...Norm(self.embed_dim)         self.cross_attn = nn.MultiheadAttention(self.embed_dim, self.config.num_attention_heads, ...

[View in documentation](modeling_mask2former.py_docs.md)

### `Optional`

Occurrences: 90

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_mask2former.py_docs.md)

### `PartialState`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import PartialState     from accelerate.utils import reduce  logger =...

[View in documentation](modeling_mask2former.py_docs.md)

### `PointRend`

Occurrences: 1

Context: ...om/facebookresearch/detectron2/blob/main/projects/PointRend/point_rend/point_features.py def sample_point(   ...

[View in documentation](modeling_mask2former.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...WithCrossAttentions from ...modeling_utils import PreTrainedModel from ...pytorch_utils import compile_compatible_m...

[View in documentation](modeling_mask2former.py_docs.md)

### `PredictionBlock`

Occurrences: 1

Context: ...ransformers.models.maskformer.modeling_maskformer.PredictionBlock with MaskFormer->Mask2Former class Mask2FormerPre...

[View in documentation](modeling_mask2former.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Mask2Former model."""  import math import warning...

[View in documentation](modeling_mask2former.py_docs.md)

### `Tensor`

Occurrences: 166

Context: ...import numpy as np import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_mask2former.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...t_mask == 0 and cost_dice == 0:             raise ValueError("All costs can't be 0")          self.num_points ...

[View in documentation](modeling_mask2former.py_docs.md)

### `__init__`

Occurrences: 34

Context: ...nd thus treated as non-objects).     """      def __init__(         self, cost_class: float = 1.0, cost_mask...

[View in documentation](modeling_mask2former.py_docs.md)

### `_get_predictions_permutation_indices`

Occurrences: 3

Context: ...Loss(weight=self.empty_weight)         idx = self._get_predictions_permutation_indices(indices)  # shape of (batch_size, num_queries)   ...

[View in documentation](modeling_mask2former.py_docs.md)

### `_get_targets_permutation_indices`

Occurrences: 2

Context: ...rmutation_indices(indices)         tgt_idx = self._get_targets_permutation_indices(indices)         # shape (batch_size * num_querie...

[View in documentation](modeling_mask2former.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...odalities = "image"      @torch.no_grad()     def _init_weights(self, module: nn.Module):         xavier_std = se...

[View in documentation](modeling_mask2former.py_docs.md)

### `_max_by_axis`

Occurrences: 2

Context: ...   num_points=self.num_points,         )      def _max_by_axis(self, sizes: list[list[int]]) -> list[int]:      ...

[View in documentation](modeling_mask2former.py_docs.md)

### `_pad_images_to_max_in_batch`

Occurrences: 2

Context: ..._tensor_list() in original implementation     def _pad_images_to_max_in_batch(self, tensors: list[Tensor]) -> tuple[Tensor, Ten...

[View in documentation](modeling_mask2former.py_docs.md)

### `_shape`

Occurrences: 6

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_s...

[View in documentation](modeling_mask2former.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...ssignment  if is_accelerate_available():     from accelerate import PartialState     from accelerate.utils imp...

[View in documentation](modeling_mask2former.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...     from accelerate import PartialState     from accelerate.utils import reduce  logger = logging.get_logger(__name...

[View in documentation](modeling_mask2former.py_docs.md)

### `activation_dropout`

Occurrences: 5

Context: ...f.activation_fn = nn.functional.relu         self.activation_dropout = config.dropout         self.fc1 = nn.Linear(sel...

[View in documentation](modeling_mask2former.py_docs.md)

### `activation_fn`

Occurrences: 5

Context: ...       self.dropout = config.dropout         self.activation_fn = nn.functional.relu         self.activation_drop...

[View in documentation](modeling_mask2former.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...t         self.activation_fn = ACT2FN[self.config.activation_function]         self.activation_dropout = self.config.dr...

[View in documentation](modeling_mask2former.py_docs.md)

### `add_dim`

Occurrences: 4

Context: ...s: torch.Tensor, point_coordinates: torch.Tensor, add_dim=False, **kwargs ) -> torch.Tensor:     """     A ...

[View in documentation](modeling_mask2former.py_docs.md)

### `add_module`

Occurrences: 4

Context: ...        nn.ReLU(),             )             self.add_module(f"adapter_{idx + 1}", lateral_conv)             s...

[View in documentation](modeling_mask2former.py_docs.md)

### `adds`

Occurrences: 1

Context: ...or outputs of the Transformer decoder. This class adds two attributes to     BaseModelOutputWithCrossAtt...

[View in documentation](modeling_mask2former.py_docs.md)

### `align_corners`

Occurrences: 8

Context: ...k = sample_point(target_mask, target_coordinates, align_corners=False).squeeze(1)              pred_coordinates =...

[View in documentation](modeling_mask2former.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_mask2former.py_docs.md)

### `all_hidden_states`

Occurrences: 9

Context: ...lid_ratios, device=inputs_embeds.device)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_mask2former.py_docs.md)

### `as_tensor`

Occurrences: 4

Context: ...or         matched_indices = [             (torch.as_tensor(i, dtype=torch.int64), torch.as_tensor(j, dtype=t...

[View in documentation](modeling_mask2former.py_docs.md)

### `assigned_indices`

Occurrences: 2

Context: ...sing the hungarian algorithm in scipy             assigned_indices: tuple[np.array] = linear_sum_assignment(cost_mat...

[View in documentation](modeling_mask2former.py_docs.md)

### `attention_mask`

Occurrences: 41

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_mask2former.py_docs.md)

### `attention_mask_target_size`

Occurrences: 2

Context: ...ts: torch.Tensor, pixel_embeddings: torch.Tensor, attention_mask_target_size: Optional[int] = None     ):         mask_embeddi...

[View in documentation](modeling_mask2former.py_docs.md)

### `attention_weights`

Occurrences: 13

Context: ...list[tuple]],     sampling_locations: Tensor,     attention_weights: Tensor, ) -> Tensor:     batch_size, _, num_head...

[View in documentation](modeling_mask2former.py_docs.md)

### `attn_mask`

Occurrences: 2

Context: ...e=encoder_hidden_states[level_index],             attn_mask=encoder_attention_mask,             key_padding_m...

[View in documentation](modeling_mask2former.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_mask2former.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_mask2former.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ... multi-scale feature maps.         hidden_states, attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_mask2former.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(batch_size, self.num_heads, t...

[View in documentation](modeling_mask2former.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ..._compatible_method_lru_cache from ...utils import auto_docstring, is_accelerate_available, logging from ...utils.b...

[View in documentation](modeling_mask2former.py_docs.md)

### `aux_binary_masks`

Occurrences: 2

Context: ...logits: list[dict[str, Tensor]] = []          for aux_binary_masks, aux_classes in zip(output_masks[:-1], classes[:-...

[View in documentation](modeling_mask2former.py_docs.md)

### `aux_classes`

Occurrences: 2

Context: ...str, Tensor]] = []          for aux_binary_masks, aux_classes in zip(output_masks[:-1], classes[:-1]):         ...

[View in documentation](modeling_mask2former.py_docs.md)

### `aux_outputs`

Occurrences: 3

Context: ...ary_predictions is not None:             for idx, aux_outputs in enumerate(auxiliary_predictions):             ...

[View in documentation](modeling_mask2former.py_docs.md)

### `auxiliary_logits`

Occurrences: 11

Context: ...ng the proposed masks for each         query.     auxiliary_logits (`list[Dict(str, torch.FloatTensor)]`, *optional*...

[View in documentation](modeling_mask2former.py_docs.md)

### `auxiliary_predictions`

Occurrences: 8

Context: ...        class_labels: list[torch.Tensor],         auxiliary_predictions: Optional[dict[str, torch.Tensor]] = None,     ) ...

[View in documentation](modeling_mask2former.py_docs.md)

### `backbone_features`

Occurrences: 4

Context: ...se) -> Mask2FormerPixelLevelModuleOutput:         backbone_features = self.encoder(pixel_values).feature_maps        ...

[View in documentation](modeling_mask2former.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...g, is_accelerate_available, logging from ...utils.backbone_utils import load_backbone from .configuration_mask2for...

[View in documentation](modeling_mask2former.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: Mask2FormerConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_mask2former.py_docs.md)

### `batch_indices`

Occurrences: 4

Context: ...  # Permute predictions following indices         batch_indices = torch.cat([torch.full_like(src, i) for i, (src,...

[View in documentation](modeling_mask2former.py_docs.md)

### `batch_shape`

Occurrences: 3

Context: ...in tensors])         # compute final size         batch_shape = [len(tensors)] + max_size         batch_size, _...

[View in documentation](modeling_mask2former.py_docs.md)

### `batch_size`

Occurrences: 121

Context: ... features of scales [1/8, 1/16, 1/32] and shape `(batch_size, num_channels, height,         width)`from the Mu...

[View in documentation](modeling_mask2former.py_docs.md)

### `calculate_uncertainty`

Occurrences: 2

Context: ...  pred_masks,                 lambda logits: self.calculate_uncertainty(logits),                 self.num_points,        ...

[View in documentation](modeling_mask2former.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...torch.isnan(hidden_states).any():                 clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_mask2former.py_docs.md)

### `class_labels`

Occurrences: 24

Context: ...ensor,         mask_labels: torch.Tensor,         class_labels: torch.Tensor,     ) -> list[tuple[Tensor]]:     ...

[View in documentation](modeling_mask2former.py_docs.md)

### `class_prediction`

Occurrences: 2

Context: ...nsformer_decoder_intermediate_states:             class_prediction = self.class_predictor(decoder_output.transpose(0...

[View in documentation](modeling_mask2former.py_docs.md)

### `class_predictor`

Occurrences: 2

Context: ...ice": config.dice_weight,         }          self.class_predictor = nn.Linear(config.hidden_dim, config.num_labels ...

[View in documentation](modeling_mask2former.py_docs.md)

### `class_queries_logits`

Occurrences: 35

Context: ...puted loss, returned when labels are present.     class_queries_logits (`torch.FloatTensor`):         A tensor of shape ...

[View in documentation](modeling_mask2former.py_docs.md)

### `class_weight`

Occurrences: 2

Context: ...erHungarianMatcher(             cost_class=config.class_weight,             cost_dice=config.dice_weight,       ...

[View in documentation](modeling_mask2former.py_docs.md)

### `common_stride`

Occurrences: 3

Context: ...in(self.transformer_feature_strides)         self.common_stride = config.common_stride         self.num_fpn_level...

[View in documentation](modeling_mask2former.py_docs.md)

### `compile_compatible_method_lru_cache`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import compile_compatible_method_lru_cache from ...utils import auto_docstring, is_accelerat...

[View in documentation](modeling_mask2former.py_docs.md)

### `computes`

Occurrences: 1

Context: ...merHungarianMatcher(nn.Module):     """This class computes an assignment between the labels and the predicti...

[View in documentation](modeling_mask2former.py_docs.md)

### `cost_class`

Occurrences: 9

Context: ...bjects).     """      def __init__(         self, cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: ...

[View in documentation](modeling_mask2former.py_docs.md)

### `cost_dice`

Occurrences: 9

Context: ... cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: float = 1.0, num_points: int = 12544     ):     ...

[View in documentation](modeling_mask2former.py_docs.md)

### `cost_mask`

Occurrences: 9

Context: ... __init__(         self, cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: float = 1.0, num_points:...

[View in documentation](modeling_mask2former.py_docs.md)

### `cost_matrix`

Occurrences: 9

Context: ...mask)             # final cost matrix             cost_matrix = self.cost_mask * cost_mask + self.cost_class * ...

[View in documentation](modeling_mask2former.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...proj         if is_cross_attention:             # cross_attentions             key_states = self._shape(self.k_proj(...

[View in documentation](modeling_mask2former.py_docs.md)

### `cross_attn`

Occurrences: 4

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.cross_attn = nn.MultiheadAttention(self.embed_dim, self.conf...

[View in documentation](modeling_mask2former.py_docs.md)

### `cross_attn_layer_norm`

Occurrences: 3

Context: ...ttention_heads, self.config.dropout)         self.cross_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_mask2former.py_docs.md)

### `cross_attn_weights`

Occurrences: 6

Context: ...:         # Masked(Cross)-Attention Block         cross_attn_weights = None         self_attn_weights = None          ...

[View in documentation](modeling_mask2former.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ... **loss_mask** -- The loss computed using sigmoid cross_entropy loss on the predicted and ground truth           ...

[View in documentation](modeling_mask2former.py_docs.md)

### `cross_entropy_loss`

Occurrences: 2

Context: ...rion = nn.BCEWithLogitsLoss(reduction="none")     cross_entropy_loss = criterion(inputs, labels)      loss = cross_ent...

[View in documentation](modeling_mask2former.py_docs.md)

### `cross_entropy_loss_neg`

Occurrences: 2

Context: ... = criterion(inputs, torch.ones_like(inputs))     cross_entropy_loss_neg = criterion(inputs, torch.zeros_like(inputs))    ...

[View in documentation](modeling_mask2former.py_docs.md)

### `cross_entropy_loss_pos`

Occurrences: 2

Context: ...rion = nn.BCEWithLogitsLoss(reduction="none")     cross_entropy_loss_pos = criterion(inputs, torch.ones_like(inputs))     ...

[View in documentation](modeling_mask2former.py_docs.md)

### `current_fpn`

Occurrences: 3

Context: ..._conv = self.output_convolutions[idx]             current_fpn = lateral_conv(feature)              # Following ...

[View in documentation](modeling_mask2former.py_docs.md)

### `custom_intro`

Occurrences: 6

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Mask2Former's pixel decoder module output...

[View in documentation](modeling_mask2former.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...   raise ValueError(                 f"embed_dim (d_model) must be divisible by num_heads, but got {embed_d...

[View in documentation](modeling_mask2former.py_docs.md)

### `dataclass`

Occurrences: 6

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_mask2former.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ormer model."""  import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_mask2former.py_docs.md)

### `decoder_hidden_states`

Occurrences: 6

Context: ...en_state` are the **per-pixel embeddings** while `decoder_hidden_states` refer to multi-scale     feature maps produced u...

[View in documentation](modeling_mask2former.py_docs.md)

### `decoder_last_hidden_state`

Occurrences: 6

Context: ...ale Deformable Attention based decoder.      The `decoder_last_hidden_state` are the **per-pixel embeddings** while `decoder_...

[View in documentation](modeling_mask2former.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...redictions += (predicted_mask,)          for idx, decoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_mask2former.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a     [`Mask2FormerMaskedA...

[View in documentation](modeling_mask2former.py_docs.md)

### `decoder_output`

Occurrences: 7

Context: ...= self.encoder(pixel_values).feature_maps         decoder_output = self.decoder(backbone_features, output_hidden_s...

[View in documentation](modeling_mask2former.py_docs.md)

### `dice_loss`

Occurrences: 4

Context: ...ransformers.models.maskformer.modeling_maskformer.dice_loss def dice_loss(inputs: Tensor, labels: Tensor, num...

[View in documentation](modeling_mask2former.py_docs.md)

### `dice_weight`

Occurrences: 2

Context: ...config.class_weight,             cost_dice=config.dice_weight,             cost_mask=config.mask_weight,       ...

[View in documentation](modeling_mask2former.py_docs.md)

### `dim_feedforward`

Occurrences: 2

Context: ... self.fc1 = nn.Linear(self.embed_dim, self.config.dim_feedforward)         self.fc2 = nn.Linear(self.config.dim_fee...

[View in documentation](modeling_mask2former.py_docs.md)

### `dim_per_head`

Occurrences: 5

Context: ...embed_dim} and {num_heads}"             )         dim_per_head = embed_dim // num_heads         # check if dim_p...

[View in documentation](modeling_mask2former.py_docs.md)

### `dim_t`

Occurrences: 5

Context: ... (x_embed[:, :, -1:] + eps) * self.scale          dim_t = torch.arange(self.num_pos_feats, dtype=torch.in...

[View in documentation](modeling_mask2former.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...ll_hidden_states += (hidden_states,)              dropout_probability = torch.rand([])              if self.training an...

[View in documentation](modeling_mask2former.py_docs.md)

### `each`

Occurrences: 55

Context: ...*):         Tuple of `torch.FloatTensor` (one for each layer) of shape `(batch_size, num_heads, sequence...

[View in documentation](modeling_mask2former.py_docs.md)

### `embed_dim`

Occurrences: 49

Context: ... Deformable DETR.     """      def __init__(self, embed_dim: int, num_heads: int, n_levels: int, n_points: in...

[View in documentation](modeling_mask2former.py_docs.md)

### `empty_weight`

Occurrences: 5

Context: ...  self.eos_coef = config.no_object_weight         empty_weight = torch.ones(self.num_labels + 1)         empty_w...

[View in documentation](modeling_mask2former.py_docs.md)

### `encoder_attention_mask`

Occurrences: 13

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         position_embeddings: Optional[torch...

[View in documentation](modeling_mask2former.py_docs.md)

### `encoder_feedforward_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_feedforward_dim)         self.fc2 = nn.Linear(config.encoder_feed...

[View in documentation](modeling_mask2former.py_docs.md)

### `encoder_hidden_states`

Occurrences: 37

Context: ...)`) of the last         stage of the encoder.     encoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_mask2former.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 11

Context: ...PixelLevelModuleOutput(ModelOutput):     r"""     encoder_last_hidden_state (`torch.FloatTensor`):         Last hidden states...

[View in documentation](modeling_mask2former.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...() if output_attentions else None          for i, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_mask2former.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* deformable attention layers. Each layer is a    ...

[View in documentation](modeling_mask2former.py_docs.md)

### `encoder_output`

Occurrences: 2

Context: ...ate.shape[1] - level_start_index_list[i]          encoder_output = torch.split(last_hidden_state, split_sizes, dim...

[View in documentation](modeling_mask2former.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... forward(         self,         features,         encoder_outputs=None,         output_attentions=None,         out...

[View in documentation](modeling_mask2former.py_docs.md)

### `encoder_sequence_length`

Occurrences: 1

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`):                 Sequence of hidd...

[View in documentation](modeling_mask2former.py_docs.md)

### `enforce_input_projection`

Occurrences: 1

Context: ...           if in_features != hidden_dim or config.enforce_input_projection:                 self.input_projections.append(nn...

[View in documentation](modeling_mask2former.py_docs.md)

### `eos_coef`

Occurrences: 2

Context: ... # Weight to apply to the null class         self.eos_coef = config.no_object_weight         empty_weight = ...

[View in documentation](modeling_mask2former.py_docs.md)

### `feature_channels`

Occurrences: 6

Context: ...    def __init__(self, config: Mask2FormerConfig, feature_channels):         super().__init__()          self.config...

[View in documentation](modeling_mask2former.py_docs.md)

### `feature_dim`

Occurrences: 13

Context: ...__init__()          self.config = config          feature_dim = config.feature_size         mask_dim = config.m...

[View in documentation](modeling_mask2former.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...   backbone_features = self.encoder(pixel_values).feature_maps         decoder_output = self.decoder(backbone_fe...

[View in documentation](modeling_mask2former.py_docs.md)

### `feature_size`

Occurrences: 3

Context: ...uper().__init__()         self.embed_dim = config.feature_size         self.self_attn = Mask2FormerPixelDecoderE...

[View in documentation](modeling_mask2former.py_docs.md)

### `feature_size_list`

Occurrences: 5

Context: ...mbeddings: Optional[torch.Tensor] = None,         feature_size_list: Optional[list] = None,         output_attentions...

[View in documentation](modeling_mask2former.py_docs.md)

### `feature_strides`

Occurrences: 1

Context: ...        self.transformer_feature_strides = config.feature_strides[-self.num_feature_levels :]         self.feature_...

[View in documentation](modeling_mask2former.py_docs.md)

### `file_utils`

Occurrences: 2

Context: ...as init from ...activations import ACT2FN from ...file_utils import ModelOutput, is_scipy_available, requires_...

[View in documentation](modeling_mask2former.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...orch.full(             (batch_size, num_queries), fill_value=self.num_labels, dtype=torch.int64, device=pred_l...

[View in documentation](modeling_mask2former.py_docs.md)

### `final_layer_norm`

Occurrences: 5

Context: ...der_feedforward_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_mask2former.py_docs.md)

### `forward`

Occurrences: 18

Context: ...st_dice = cost_dice      @torch.no_grad()     def forward(         self,         masks_queries_logits: torc...

[View in documentation](modeling_mask2former.py_docs.md)

### `forward_post`

Occurrences: 2

Context: ... tensor if pos is None else tensor + pos      def forward_post(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_mask2former.py_docs.md)

### `forward_pre`

Occurrences: 2

Context: ...ss_attn_weights)          return outputs      def forward_pre(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_mask2former.py_docs.md)

### `from`

Occurrences: 59

Context: ...ask2Former model."""  import math import warnings from dataclasses import dataclass from typing import O...

[View in documentation](modeling_mask2former.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("facebook/mask2former-swin-small-coco-instance") ...

[View in documentation](modeling_mask2former.py_docs.md)

### `full_like`

Occurrences: 2

Context: ... indices         batch_indices = torch.cat([torch.full_like(src, i) for i, (src, _) in enumerate(indices)])  ...

[View in documentation](modeling_mask2former.py_docs.md)

### `get_auxiliary_logits`

Occurrences: 2

Context: ...:         return sum(loss_dict.values())      def get_auxiliary_logits(self, classes: torch.Tensor, output_masks: torch....

[View in documentation](modeling_mask2former.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... accelerate.utils import reduce  logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_mask2former.py_docs.md)

### `get_loss`

Occurrences: 2

Context: ...loss *= weight          return loss_dict      def get_loss(self, loss_dict: dict[str, Tensor]) -> Tensor:   ...

[View in documentation](modeling_mask2former.py_docs.md)

### `get_loss_dict`

Occurrences: 2

Context: ...lf.weight_dict)         self.post_init()      def get_loss_dict(         self,         masks_queries_logits: Tens...

[View in documentation](modeling_mask2former.py_docs.md)

### `get_num_masks`

Occurrences: 2

Context: ...r normalization purposes         num_masks = self.get_num_masks(class_labels, device=class_labels[0].device)     ...

[View in documentation](modeling_mask2former.py_docs.md)

### `get_reference_points`

Occurrences: 2

Context: ...der_layers)]         )      @staticmethod     def get_reference_points(spatial_shapes_list, valid_ratios, device):      ...

[View in documentation](modeling_mask2former.py_docs.md)

### `get_valid_ratio`

Occurrences: 2

Context: ...output_convolutions = output_convs[::-1]      def get_valid_ratio(self, mask, dtype=torch.float32):         """Get ...

[View in documentation](modeling_mask2former.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...e=self.mask_feature_size,         )          self.gradient_checkpointing = False      def forward(         self,         i...

[View in documentation](modeling_mask2former.py_docs.md)

### `grid_height`

Occurrences: 1

Context: ...shape (batch_size, num_points, 2) or (batch_size, grid_height, grid_width,:         2)):             A tensor t...

[View in documentation](modeling_mask2former.py_docs.md)

### `grid_init`

Occurrences: 6

Context: ...() * (2.0 * math.pi / module.n_heads)             grid_init = torch.stack([thetas.cos(), thetas.sin()], -1)  ...

[View in documentation](modeling_mask2former.py_docs.md)

### `grid_sample`

Occurrences: 4

Context: ...    """     A wrapper around `torch.nn.functional.grid_sample` to support 3D point_coordinates tensors.      Ar...

[View in documentation](modeling_mask2former.py_docs.md)

### `grid_width`

Occurrences: 1

Context: ...size, num_points, 2) or (batch_size, grid_height, grid_width,:         2)):             A tensor that contains...

[View in documentation](modeling_mask2former.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         if self.head_dim...

[View in documentation](modeling_mask2former.py_docs.md)

### `height_and_width`

Occurrences: 3

Context: ...he computed loss between each pairs.     """      height_and_width = inputs.shape[1]      criterion = nn.BCEWithLogi...

[View in documentation](modeling_mask2former.py_docs.md)

### `height_grid`

Occurrences: 1

Context: ...ls, num_points) or (batch_size, channels,         height_grid, width_grid):             A tensor that contains ...

[View in documentation](modeling_mask2former.py_docs.md)

### `hidden_dim`

Occurrences: 24

Context: ...ensor, ) -> Tensor:     batch_size, _, num_heads, hidden_dim = value.shape     _, num_queries, num_heads, num_...

[View in documentation](modeling_mask2former.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...) of         shape `(batch_size, sequence_length, hidden_size)`. Hidden-states of the model at the output of ea...

[View in documentation](modeling_mask2former.py_docs.md)

### `hidden_state`

Occurrences: 8

Context: ...f forward(self, input: Tensor) -> Tensor:         hidden_state = input         for layer in self.layers:        ...

[View in documentation](modeling_mask2former.py_docs.md)

### `hidden_states`

Occurrences: 145

Context: ...BaseModelOutputWithCrossAttentions):     r"""     hidden_states (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_mask2former.py_docs.md)

### `hidden_states_original`

Occurrences: 2

Context: ...  if position_embeddings is not None:             hidden_states_original = hidden_states             hidden_states = self....

[View in documentation](modeling_mask2former.py_docs.md)

### `https`

Occurrences: 6

Context: ...tuple[torch.FloatTensor]] = None   # Adapted from https://github.com/facebookresearch/detectron2/blob/mai...

[View in documentation](modeling_mask2former.py_docs.md)

### `image_processor`

Occurrences: 9

Context: ...on COCO instance segmentation dataset         >>> image_processor = AutoImageProcessor.from_pretrained("facebook/ma...

[View in documentation](modeling_mask2former.py_docs.md)

### `importance_sample_ratio`

Occurrences: 6

Context: ...mple_ratio = config.oversample_ratio         self.importance_sample_ratio = config.importance_sample_ratio          self.ma...

[View in documentation](modeling_mask2former.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...      input_projections_list = []             for in_channels in transformer_in_channels[::-1]:                ...

[View in documentation](modeling_mask2former.py_docs.md)

### `in_dim`

Occurrences: 4

Context: ...redictionBlock(nn.Module):     def __init__(self, in_dim: int, out_dim: int, activation: nn.Module) -> Non...

[View in documentation](modeling_mask2former.py_docs.md)

### `in_dims`

Occurrences: 2

Context: ...s.         """         super().__init__()         in_dims = [input_dim] + [hidden_dim] * (num_layers - 1)  ...

[View in documentation](modeling_mask2former.py_docs.md)

### `in_features`

Occurrences: 4

Context: ...ansformer module.     """      def __init__(self, in_features: int, config: Mask2FormerConfig):         super()...

[View in documentation](modeling_mask2former.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ...er_std)             init.zeros_(module.cross_attn.in_proj_bias)          elif isinstance(module, Mask2FormerPixe...

[View in documentation](modeling_mask2former.py_docs.md)

### `index_i`

Occurrences: 3

Context: ... A list of size batch_size, containing tuples of (index_i, index_j)             where:                 - in...

[View in documentation](modeling_mask2former.py_docs.md)

### `index_j`

Occurrences: 3

Context: ...f size batch_size, containing tuples of (index_i, index_j)             where:                 - index_i is ...

[View in documentation](modeling_mask2former.py_docs.md)

### `inherited`

Occurrences: 1

Context: ...ovide backwards compatibility from when the class inherited from nn.Sequential             # In nn.Sequential...

[View in documentation](modeling_mask2former.py_docs.md)

### `init_std`

Occurrences: 1

Context: ....config.init_xavier_std         std = self.config.init_std          if isinstance(module, Mask2FormerTransfo...

[View in documentation](modeling_mask2former.py_docs.md)

### `init_xavier_std`

Occurrences: 1

Context: ...ule: nn.Module):         xavier_std = self.config.init_xavier_std         std = self.config.init_std          if is...

[View in documentation](modeling_mask2former.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_mask2former.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ...PredictionHead(nn.Module):     def __init__(self, input_dim: int, hidden_dim: int, output_dim: int, num_layer...

[View in documentation](modeling_mask2former.py_docs.md)

### `input_embeds`

Occurrences: 5

Context: ...nel dimension to d_model (256 by default)         input_embeds = []         position_embeddings = []         for...

[View in documentation](modeling_mask2former.py_docs.md)

### `input_embeds_flat`

Occurrences: 5

Context: ...mbed.shape[3]) for embed in input_embeds]         input_embeds_flat = torch.cat([embed.flatten(2).transpose(1, 2) for...

[View in documentation](modeling_mask2former.py_docs.md)

### `input_features`

Occurrences: 3

Context: ...oint_rend/point_features.py def sample_point(     input_features: torch.Tensor, point_coordinates: torch.Tensor, a...

[View in documentation](modeling_mask2former.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = "image"      @torch.no_grad()     def _init_wei...

[View in documentation](modeling_mask2former.py_docs.md)

### `input_projection`

Occurrences: 4

Context: ...nput_projections is not None:                 for input_projection in module.input_projections:                     ...

[View in documentation](modeling_mask2former.py_docs.md)

### `input_projections`

Occurrences: 9

Context: ...             )                 )             self.input_projections = nn.ModuleList(input_projections_list)         e...

[View in documentation](modeling_mask2former.py_docs.md)

### `input_projections_list`

Occurrences: 3

Context: ...      if self.num_feature_levels > 1:             input_projections_list = []             for in_channels in transformer_i...

[View in documentation](modeling_mask2former.py_docs.md)

### `inputs_embeds`

Occurrences: 11

Context: ...ce_points      def forward(         self,         inputs_embeds=None,         attention_mask=None,         positi...

[View in documentation](modeling_mask2former.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 10

Context: ...s from all layers of the transformer decoder.     intermediate_hidden_states (`tuple(torch.FloatTensor)` of shape `(num_querie...

[View in documentation](modeling_mask2former.py_docs.md)

### `intermediate_mask_predictions`

Occurrences: 5

Context: ...edictions from transformer decoder layers         intermediate_mask_predictions = ()          intermediate_hidden_states = self.l...

[View in documentation](modeling_mask2former.py_docs.md)

### `is_accelerate_available`

Occurrences: 3

Context: ...od_lru_cache from ...utils import auto_docstring, is_accelerate_available, logging from ...utils.backbone_utils import load...

[View in documentation](modeling_mask2former.py_docs.md)

### `is_cross_attention`

Occurrences: 2

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None         batch_size...

[View in documentation](modeling_mask2former.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,     ): ...

[View in documentation](modeling_mask2former.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ...ort ACT2FN from ...file_utils import ModelOutput, is_scipy_available, requires_backends from ...modeling_layers import...

[View in documentation](modeling_mask2former.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ... self.scaling = self.head_dim**-0.5          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_mask2former.py_docs.md)

### `kernel_size`

Occurrences: 6

Context: ...              nn.Conv2d(in_channels, feature_dim, kernel_size=1),                         nn.GroupNorm(32, feat...

[View in documentation](modeling_mask2former.py_docs.md)

### `key_padding_mask`

Occurrences: 2

Context: ...    attn_mask=encoder_attention_mask,             key_padding_mask=None,         )          hidden_states = nn.funct...

[View in documentation](modeling_mask2former.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...ntion:             # cross_attentions             key_states = self._shape(self.k_proj(key_value_states), -1, ...

[View in documentation](modeling_mask2former.py_docs.md)

### `key_value_position_embeddings`

Occurrences: 6

Context: ...ue_states: Optional[torch.Tensor] = None,         key_value_position_embeddings: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_mask2former.py_docs.md)

### `key_value_states`

Occurrences: 10

Context: ...mbeddings: Optional[torch.Tensor] = None,         key_value_states: Optional[torch.Tensor] = None,         key_value...

[View in documentation](modeling_mask2former.py_docs.md)

### `key_value_states_original`

Occurrences: 2

Context: ...alue_position_embeddings is not None:             key_value_states_original = key_value_states             key_value_states =...

[View in documentation](modeling_mask2former.py_docs.md)

### `labels`

Occurrences: 42

Context: ...ional*):         The computed loss, returned when labels are present.     class_queries_logits (`torch.Flo...

[View in documentation](modeling_mask2former.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...em gone through a         layernorm.     """      last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_mask2former.py_docs.md)

### `lateral_conv`

Occurrences: 5

Context: ...ure_channels[: self.num_fpn_levels]):             lateral_conv = nn.Sequential(                 nn.Conv2d(in_cha...

[View in documentation](modeling_mask2former.py_docs.md)

### `lateral_convolutions`

Occurrences: 2

Context: ...l layers from low to high resolution         self.lateral_convolutions = lateral_convs[::-1]         self.output_convolu...

[View in documentation](modeling_mask2former.py_docs.md)

### `lateral_convs`

Occurrences: 3

Context: ...2(stride) - np.log2(self.common_stride))          lateral_convs = []         output_convs = []          for idx, ...

[View in documentation](modeling_mask2former.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ... += (hidden_states.transpose(1, 0),)              layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_mask2former.py_docs.md)

### `level_embed`

Occurrences: 5

Context: ....feature_channels = feature_channels         self.level_embed = nn.Parameter(torch.Tensor(self.num_feature_leve...

[View in documentation](modeling_mask2former.py_docs.md)

### `level_id`

Occurrences: 3

Context: ...ocations - 1     sampling_value_list = []     for level_id, (height, width) in enumerate(value_spatial_shape...

[View in documentation](modeling_mask2former.py_docs.md)

### `level_index`

Occurrences: 15

Context: ...elf,         hidden_states: torch.Tensor,         level_index: Optional[int] = None,         attention_mask: Op...

[View in documentation](modeling_mask2former.py_docs.md)

### `level_pos_embed_flat`

Occurrences: 5

Context: ...e(1, 2) for embed in position_embeddings]         level_pos_embed_flat = [x + self.level_embed[i].view(1, 1, -1) for i, ...

[View in documentation](modeling_mask2former.py_docs.md)

### `level_start_index`

Occurrences: 13

Context: ...s=None,         spatial_shapes_list=None,         level_start_index=None,         output_attentions: bool = False,   ...

[View in documentation](modeling_mask2former.py_docs.md)

### `level_start_index_list`

Occurrences: 7

Context: ... last_hidden_state.shape[0]          # We compute level_start_index_list separately from the tensor version level_start_in...

[View in documentation](modeling_mask2former.py_docs.md)

### `linear_sum_assignment`

Occurrences: 2

Context: ...scipy_available():     from scipy.optimize import linear_sum_assignment  if is_accelerate_available():     from accelerat...

[View in documentation](modeling_mask2former.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...able, logging from ...utils.backbone_utils import load_backbone from .configuration_mask2former import Mask2Forme...

[View in documentation](modeling_mask2former.py_docs.md)

### `logits`

Occurrences: 21

Context: ...delOutputWithCrossAttentions for mask predictions logits and a tuple of intermediate decoder activations, ...

[View in documentation](modeling_mask2former.py_docs.md)

### `loss_ce`

Occurrences: 2

Context: ..._transposed = pred_logits.transpose(1, 2)         loss_ce = criterion(pred_logits_transposed, target_classe...

[View in documentation](modeling_mask2former.py_docs.md)

### `loss_cross_entropy`

Occurrences: 4

Context: ...or` containing the following key:             - **loss_cross_entropy** -- The loss computed using cross entropy on the...

[View in documentation](modeling_mask2former.py_docs.md)

### `loss_dice`

Occurrences: 4

Context: ...round truth.               masks.             - **loss_dice** -- The loss computed using dice loss on the pre...

[View in documentation](modeling_mask2former.py_docs.md)

### `loss_dict`

Occurrences: 12

Context: ...x_outputs["class_queries_logits"]                 loss_dict = self.forward(masks_queries_logits, class_querie...

[View in documentation](modeling_mask2former.py_docs.md)

### `loss_key`

Occurrences: 2

Context: ...ight in self.weight_dict.items():             for loss_key, loss in loss_dict.items():                 if ke...

[View in documentation](modeling_mask2former.py_docs.md)

### `loss_labels`

Occurrences: 2

Context: ...    return padded_tensors, padding_masks      def loss_labels(         self, class_queries_logits: Tensor, clas...

[View in documentation](modeling_mask2former.py_docs.md)

### `loss_mask`

Occurrences: 4

Context: ...orch.Tensor` containing two keys:             - **loss_mask** -- The loss computed using sigmoid cross entrop...

[View in documentation](modeling_mask2former.py_docs.md)

### `loss_masks`

Occurrences: 2

Context: ...entropy": loss_ce}         return losses      def loss_masks(         self,         masks_queries_logits: torc...

[View in documentation](modeling_mask2former.py_docs.md)

### `loss_neg`

Occurrences: 2

Context: ...ntropy_loss_pos / height_and_width, labels.T)     loss_neg = torch.matmul(cross_entropy_loss_neg / height_an...

[View in documentation](modeling_mask2former.py_docs.md)

### `loss_pos`

Occurrences: 2

Context: ... criterion(inputs, torch.zeros_like(inputs))      loss_pos = torch.matmul(cross_entropy_loss_pos / height_an...

[View in documentation](modeling_mask2former.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...2FormerConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_mask2former.py_docs.md)

### `mask_dim`

Occurrences: 2

Context: ...        feature_dim = config.feature_size         mask_dim = config.mask_feature_size         num_pos_featur...

[View in documentation](modeling_mask2former.py_docs.md)

### `mask_embedder`

Occurrences: 2

Context: ...         self.num_heads = num_heads          self.mask_embedder = Mask2FormerMLPPredictionHead(self.hidden_size, ...

[View in documentation](modeling_mask2former.py_docs.md)

### `mask_embeddings`

Occurrences: 2

Context: ..._target_size: Optional[int] = None     ):         mask_embeddings = self.mask_embedder(outputs.transpose(0, 1))    ...

[View in documentation](modeling_mask2former.py_docs.md)

### `mask_feature_size`

Occurrences: 8

Context: ...m = config.feature_size         mask_dim = config.mask_feature_size         num_pos_features = feature_dim // 2      ...

[View in documentation](modeling_mask2former.py_docs.md)

### `mask_features`

Occurrences: 7

Context: ...le Deformable Attenntion based Pixel Decoder.     mask_features (`torch.FloatTensor`):         Tensor of shape `(...

[View in documentation](modeling_mask2former.py_docs.md)

### `mask_labels`

Occurrences: 21

Context: ...      class_queries_logits: torch.Tensor,         mask_labels: torch.Tensor,         class_labels: torch.Tensor...

[View in documentation](modeling_mask2former.py_docs.md)

### `mask_predictor`

Occurrences: 3

Context: ...m = nn.LayerNorm(config.hidden_dim)          self.mask_predictor = Mask2FormerMaskPredictor(             hidden_si...

[View in documentation](modeling_mask2former.py_docs.md)

### `mask_projection`

Occurrences: 2

Context: ...ormerPixelDecoderEncoderOnly(config)         self.mask_projection = nn.Conv2d(feature_dim, mask_dim, kernel_size=1,...

[View in documentation](modeling_mask2former.py_docs.md)

### `mask_weight`

Occurrences: 2

Context: ...=config.dice_weight,             cost_mask=config.mask_weight,             num_points=self.num_points,         ...

[View in documentation](modeling_mask2former.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...vert the attention_mask             value = value.masked_fill(attention_mask[..., None], float(0))         valu...

[View in documentation](modeling_mask2former.py_docs.md)

### `masks_flat`

Occurrences: 3

Context: ...ch.long, device=input_embeds_flat.device)         masks_flat = torch.cat([mask.flatten(1) for mask in masks], ...

[View in documentation](modeling_mask2former.py_docs.md)

### `masks_queries_logits`

Occurrences: 43

Context: ...eads. Returned when `output_attentions=True`.     masks_queries_logits (`tuple(torch.FloatTensor)` of shape `(batch_size...

[View in documentation](modeling_mask2former.py_docs.md)

### `matched_indices`

Occurrences: 3

Context: ...g the target masks.          Returns:             matched_indices (`list[tuple[Tensor]]`): A list of size batch_siz...

[View in documentation](modeling_mask2former.py_docs.md)

### `math`

Occurrences: 3

Context: ...License. """PyTorch Mask2Former model."""  import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_mask2former.py_docs.md)

### `max_size`

Occurrences: 2

Context: ...      # get the maximum size in the batch         max_size = self._max_by_axis([list(tensor.shape) for tenso...

[View in documentation](modeling_mask2former.py_docs.md)

### `modeling_deformable_detr`

Occurrences: 3

Context: ...rn pos   # Modified from transformers.models.detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention class...

[View in documentation](modeling_mask2former.py_docs.md)

### `modeling_detr`

Occurrences: 1

Context: ...     )   # Modified from transformers.models.detr.modeling_detr.DetrAttention with Detr->Mask2Former class Mask2F...

[View in documentation](modeling_mask2former.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ut, is_scipy_available, requires_backends from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mask2former.py_docs.md)

### `modeling_maskformer`

Occurrences: 4

Context: ...es   # Copied from transformers.models.maskformer.modeling_maskformer.dice_loss def dice_loss(inputs: Tensor, labels: T...

[View in documentation](modeling_mask2former.py_docs.md)

### `modeling_oneformer`

Occurrences: 1

Context: ...sks   # Copied from transformers.models.oneformer.modeling_oneformer.multi_scale_deformable_attention def multi_scale_...

[View in documentation](modeling_mask2former.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossA...

[View in documentation](modeling_mask2former.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...utput, BaseModelOutputWithCrossAttentions from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_mask2former.py_docs.md)

### `multi_scale_deformable_attention`

Occurrences: 3

Context: ... transformers.models.oneformer.modeling_oneformer.multi_scale_deformable_attention def multi_scale_deformable_attention(     value: ...

[View in documentation](modeling_mask2former.py_docs.md)

### `multi_scale_features`

Occurrences: 14

Context: ...rmerPixelDecoderOutput(ModelOutput):     r"""     multi_scale_features (`tuple(torch.FloatTensor)`):         Tuple of mu...

[View in documentation](modeling_mask2former.py_docs.md)

### `multi_stage_features`

Occurrences: 6

Context: ... Mask2FormerMaskedAttentionDecoderOutput:         multi_stage_features = []         multi_stage_positional_embeddings = ...

[View in documentation](modeling_mask2former.py_docs.md)

### `multi_stage_positional_embeddings`

Occurrences: 9

Context: ...ts_embeds: Optional[torch.Tensor] = None,         multi_stage_positional_embeddings: Optional[torch.Tensor] = None,         pixel_emb...

[View in documentation](modeling_mask2former.py_docs.md)

### `my_layer_name`

Occurrences: 1

Context: ...bute they are assigned to e.g.             # self.my_layer_name = Layer()             # We can't give instance at...

[View in documentation](modeling_mask2former.py_docs.md)

### `n_heads`

Occurrences: 10

Context: ...dim         self.n_levels = n_levels         self.n_heads = num_heads         self.n_points = n_points     ...

[View in documentation](modeling_mask2former.py_docs.md)

### `n_levels`

Occurrences: 11

Context: ...ef __init__(self, embed_dim: int, num_heads: int, n_levels: int, n_points: int):         super().__init__() ...

[View in documentation](modeling_mask2former.py_docs.md)

### `n_points`

Occurrences: 13

Context: ...f, embed_dim: int, num_heads: int, n_levels: int, n_points: int):         super().__init__()         if embe...

[View in documentation](modeling_mask2former.py_docs.md)

### `nan_to_num`

Occurrences: 1

Context: ...ch.tensor(-1e10))             cost_matrix = torch.nan_to_num(cost_matrix, 0)             # do the assignment u...

[View in documentation](modeling_mask2former.py_docs.md)

### `nested_tensor_from_tensor_list`

Occurrences: 1

Context: ...], item)         return maxes      # Adapted from nested_tensor_from_tensor_list() in original implementation     def _pad_images_...

[View in documentation](modeling_mask2former.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...    level_start_index = torch.cat((spatial_shapes.new_zeros((1,)), spatial_shapes.prod(1).cumsum(0)[:-1]))   ...

[View in documentation](modeling_mask2former.py_docs.md)

### `nn.Sequential`

Occurrences: 8

Context: ...nput_projections_list.append(                     nn.Sequential(                         nn.Conv2d(in_channels, f...

[View in documentation](modeling_mask2former.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...sk         self.cost_dice = cost_dice      @torch.no_grad()     def forward(         self,         masks_qu...

[View in documentation](modeling_mask2former.py_docs.md)

### `no_object`

Occurrences: 1

Context: ... efficiency reasons, the labels don't include the no_object. Because of this, in general, there are more     ...

[View in documentation](modeling_mask2former.py_docs.md)

### `no_object_weight`

Occurrences: 1

Context: ... to the null class         self.eos_coef = config.no_object_weight         empty_weight = torch.ones(self.num_labels...

[View in documentation](modeling_mask2former.py_docs.md)

### `not_mask`

Occurrences: 3

Context: ...ape[3]), device=device, dtype=torch.bool)         not_mask = (~mask).to(dtype)         y_embed = not_mask.cu...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ..._dim=self.embed_dim,             num_heads=config.num_attention_heads,             n_levels=3,             n_points=4, ...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_boxes`

Occurrences: 5

Context: ...inates for P sampled points.         """          num_boxes = logits.shape[0]         num_points_sampled = in...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_channels`

Occurrences: 19

Context: ... scales [1/8, 1/16, 1/32] and shape `(batch_size, num_channels, height,         width)`from the Multi-Scale Defo...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_cur_levels`

Occurrences: 3

Context: ...onv(out)             outputs.append(out)          num_cur_levels = 0         multi_scale_features = []          fo...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_feature_levels`

Occurrences: 21

Context: ...s of each feature map, has shape of `(batch_size, num_feature_levels, 2)`.             device (`torch.device`):       ...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_fpn_levels`

Occurrences: 3

Context: ...common_stride = config.common_stride         self.num_fpn_levels = int(np.log2(stride) - np.log2(self.common_strid...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_heads`

Occurrences: 55

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Atte...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_labels`

Occurrences: 16

Context: ...     A tensor of shape `(batch_size, num_queries, num_labels + 1)` representing the proposed classes for each ...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...input_dim: int, hidden_dim: int, output_dim: int, num_layers: int = 3):         """         A classic Multi La...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_levels`

Occurrences: 5

Context: ..._dim = value.shape     _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape     val...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_masks`

Occurrences: 19

Context: ...oss def dice_loss(inputs: Tensor, labels: Tensor, num_masks: int) -> Tensor:     r"""     Compute the DICE lo...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_points`

Occurrences: 25

Context: ...coordinates (`torch.Tensor` of shape (batch_size, num_points, 2) or (batch_size, grid_height, grid_width,:    ...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_points_sampled`

Occurrences: 3

Context: ... """          num_boxes = logits.shape[0]         num_points_sampled = int(num_points * oversample_ratio)          # G...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_pos_feats`

Occurrences: 7

Context: ... images.     """      def __init__(         self, num_pos_feats: int = 64, temperature: int = 10000, normalize: b...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_pos_features`

Occurrences: 2

Context: ...      mask_dim = config.mask_feature_size         num_pos_features = feature_dim // 2          self.position_embeddi...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_processes`

Occurrences: 1

Context: ...asks)                 world_size = PartialState().num_processes          num_masks = torch.clamp(num_masks / worl...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_queries`

Occurrences: 51

Context: ...`tuple(torch.FloatTensor)` of shape `(batch_size, num_queries, height, width)`):         Tuple of mask predicti...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_random_points`

Occurrences: 3

Context: ...int(importance_sample_ratio * num_points)         num_random_points = num_points - num_uncertain_points          idx ...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_target_boxes`

Occurrences: 4

Context: ...`torch.Tensor`):                 A tensor of dim `num_target_boxes` (where num_target_boxes is the number of ground-...

[View in documentation](modeling_mask2former.py_docs.md)

### `num_uncertain_points`

Occurrences: 4

Context: ...ies = uncertainty_function(point_logits)          num_uncertain_points = int(importance_sample_ratio * num_points)      ...

[View in documentation](modeling_mask2former.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import Tensor, nn  ...

[View in documentation](modeling_mask2former.py_docs.md)

### `offset_normalizer`

Occurrences: 2

Context: ...  if reference_points.shape[-1] == 2:             offset_normalizer = torch.tensor(                 [[shape[1], shape...

[View in documentation](modeling_mask2former.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ... cross_entropy_loss_pos = criterion(inputs, torch.ones_like(inputs))     cross_entropy_loss_neg = criterion(i...

[View in documentation](modeling_mask2former.py_docs.md)

### `out_dim`

Occurrences: 4

Context: ...k(nn.Module):     def __init__(self, in_dim: int, out_dim: int, activation: nn.Module) -> None:         sup...

[View in documentation](modeling_mask2former.py_docs.md)

### `out_dims`

Occurrences: 2

Context: ...ut_dim] + [hidden_dim] * (num_layers - 1)         out_dims = [hidden_dim] * (num_layers - 1) + [output_dim] ...

[View in documentation](modeling_mask2former.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_mask2former.py_docs.md)

### `output_attentions`

Occurrences: 70

Context: ...ntions weights from pixel decoder. Returned when `output_attentions=True` is passed         or when `config.output_at...

[View in documentation](modeling_mask2former.py_docs.md)

### `output_auxiliary_logits`

Occurrences: 7

Context: ...put_hidden_states: Optional[bool] = None,         output_auxiliary_logits: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_mask2former.py_docs.md)

### `output_conv`

Occurrences: 5

Context: ...Norm(32, feature_dim),             )              output_conv = nn.Sequential(                 nn.Conv2d(featur...

[View in documentation](modeling_mask2former.py_docs.md)

### `output_convolutions`

Occurrences: 2

Context: ...l_convolutions = lateral_convs[::-1]         self.output_convolutions = output_convs[::-1]      def get_valid_ratio(sel...

[View in documentation](modeling_mask2former.py_docs.md)

### `output_convs`

Occurrences: 3

Context: ...mmon_stride))          lateral_convs = []         output_convs = []          for idx, in_channels in enumerate(s...

[View in documentation](modeling_mask2former.py_docs.md)

### `output_dim`

Occurrences: 3

Context: ...f __init__(self, input_dim: int, hidden_dim: int, output_dim: int, num_layers: int = 3):         """         A...

[View in documentation](modeling_mask2former.py_docs.md)

### `output_hidden_states`

Occurrences: 63

Context: ...lus the initial embedding outputs. Returned when `output_hidden_states=True`.     attentions (`tuple(torch.FloatTensor)`...

[View in documentation](modeling_mask2former.py_docs.md)

### `output_masks`

Occurrences: 2

Context: ...get_auxiliary_logits(self, classes: torch.Tensor, output_masks: torch.Tensor):         auxiliary_logits: list[di...

[View in documentation](modeling_mask2former.py_docs.md)

### `output_proj`

Occurrences: 4

Context: ...oj = nn.Linear(embed_dim, embed_dim)         self.output_proj = nn.Linear(embed_dim, embed_dim)      def with_p...

[View in documentation](modeling_mask2former.py_docs.md)

### `outputs_mask`

Occurrences: 3

Context: ..., 1))          # Sum up over the channels         outputs_mask = torch.einsum("bqc, bchw -> bqhw", mask_embeddin...

[View in documentation](modeling_mask2former.py_docs.md)

### `oversample_ratio`

Occurrences: 6

Context: ...num_points = config.train_num_points         self.oversample_ratio = config.oversample_ratio         self.importance...

[View in documentation](modeling_mask2former.py_docs.md)

### `padded_tensor`

Occurrences: 2

Context: ...o the size of the biggest one         for tensor, padded_tensor, padding_mask in zip(tensors, padded_tensors, pad...

[View in documentation](modeling_mask2former.py_docs.md)

### `padded_tensors`

Occurrences: 3

Context: ....dtype         device = tensors[0].device         padded_tensors = torch.zeros(batch_shape, dtype=dtype, device=de...

[View in documentation](modeling_mask2former.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_mask2former.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...he biggest one         for tensor, padded_tensor, padding_mask in zip(tensors, padded_tensors, padding_masks):  ...

[View in documentation](modeling_mask2former.py_docs.md)

### `padding_masks`

Occurrences: 3

Context: ...(batch_shape, dtype=dtype, device=device)         padding_masks = torch.ones((batch_size, height, width), dtype=t...

[View in documentation](modeling_mask2former.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...     value_l_, sampling_grid_l_, mode="bilinear", padding_mode="zeros", align_corners=False         )         sa...

[View in documentation](modeling_mask2former.py_docs.md)

### `pair_wise_dice_loss`

Occurrences: 3

Context: ...ransformers.models.maskformer.modeling_maskformer.pair_wise_dice_loss def pair_wise_dice_loss(inputs: Tensor, labels: T...

[View in documentation](modeling_mask2former.py_docs.md)

### `pair_wise_sigmoid_cross_entropy_loss`

Occurrences: 2

Context: ...or + 1) / (denominator + 1)     return loss   def pair_wise_sigmoid_cross_entropy_loss(inputs: torch.Tensor, labels: torch.Tensor) -> to...

[View in documentation](modeling_mask2former.py_docs.md)

### `pixel`

Occurrences: 13

Context: ...docstring(     custom_intro="""     Mask2Former's pixel decoder module output, practically a Multi-Scale ...

[View in documentation](modeling_mask2former.py_docs.md)

### `pixel_decoder_hidden_states`

Occurrences: 13

Context: ...d when `output_hidden_states=True` is passed.     pixel_decoder_hidden_states (`tuple(torch.FloatTensor)`, , *optional*, return...

[View in documentation](modeling_mask2former.py_docs.md)

### `pixel_decoder_last_hidden_state`

Occurrences: 7

Context: ...       `output_hidden_states=True` is passed.     pixel_decoder_last_hidden_state (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_mask2former.py_docs.md)

### `pixel_embeddings`

Occurrences: 7

Context: ...mbeddings: Optional[torch.Tensor] = None,         pixel_embeddings: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_mask2former.py_docs.md)

### `pixel_level_module`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.pixel_level_module = Mask2FormerPixelLevelModule(config)         sel...

[View in documentation](modeling_mask2former.py_docs.md)

### `pixel_level_module_output`

Occurrences: 7

Context: ...ght, width), device=pixel_values.device)          pixel_level_module_output = self.pixel_level_module(             pixel_valu...

[View in documentation](modeling_mask2former.py_docs.md)

### `pixel_mask`

Occurrences: 6

Context: ...      self,         pixel_values: Tensor,         pixel_mask: Optional[Tensor] = None,         output_hidden_s...

[View in documentation](modeling_mask2former.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ...els=self.encoder.channels)      def forward(self, pixel_values: Tensor, output_hidden_states: bool = False) -> M...

[View in documentation](modeling_mask2former.py_docs.md)

### `point_coordinates`

Occurrences: 23

Context: ...f sample_point(     input_features: torch.Tensor, point_coordinates: torch.Tensor, add_dim=False, **kwargs ) -> torch...

[View in documentation](modeling_mask2former.py_docs.md)

### `point_features`

Occurrences: 6

Context: ...etectron2/blob/main/projects/PointRend/point_rend/point_features.py def sample_point(     input_features: torch.Te...

[View in documentation](modeling_mask2former.py_docs.md)

### `point_labels`

Occurrences: 3

Context: ...portance_sample_ratio,             )              point_labels = sample_point(target_masks, point_coordinates, a...

[View in documentation](modeling_mask2former.py_docs.md)

### `point_logits`

Occurrences: 5

Context: ...dinates, align_corners=False).squeeze(1)          point_logits = sample_point(pred_masks, point_coordinates, ali...

[View in documentation](modeling_mask2former.py_docs.md)

### `point_rend`

Occurrences: 1

Context: ...kresearch/detectron2/blob/main/projects/PointRend/point_rend/point_features.py def sample_point(     input_fea...

[View in documentation](modeling_mask2former.py_docs.md)

### `point_uncertainties`

Occurrences: 2

Context: ...e sampled prediction values of the points         point_uncertainties = uncertainty_function(point_logits)          num...

[View in documentation](modeling_mask2former.py_docs.md)

### `pos_x`

Occurrences: 5

Context: ...ding_mode="floor") / self.num_pos_feats)          pos_x = x_embed[:, :, :, None] / dim_t         pos_y = ...

[View in documentation](modeling_mask2former.py_docs.md)

### `pos_y`

Occurrences: 5

Context: ...   pos_x = x_embed[:, :, :, None] / dim_t         pos_y = y_embed[:, :, :, None] / dim_t         pos_x = ...

[View in documentation](modeling_mask2former.py_docs.md)

### `position_embedder`

Occurrences: 2

Context: ...         self.num_feature_levels = 3         self.position_embedder = Mask2FormerSinePositionEmbedding(num_pos_feats=...

[View in documentation](modeling_mask2former.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...num_pos_features = feature_dim // 2          self.position_embedding = Mask2FormerSinePositionEmbedding(num_pos_feats=...

[View in documentation](modeling_mask2former.py_docs.md)

### `position_embeddings`

Occurrences: 41

Context: ...   def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: Optional[Tensor]):         return tensor if posi...

[View in documentation](modeling_mask2former.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...config.feature_size, config=config)          self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_mask2former.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 2

Context: ...egmentation`] or     [`~Mask2FormerImageProcessor.post_process_instance_segmentation`] or     [`~Mask2FormerImageProcessor.post_proces...

[View in documentation](modeling_mask2former.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 2

Context: ...egmentation`] or     [`~Mask2FormerImageProcessor.post_process_panoptic_segmentation`] to compute final segmentation maps. Please, see...

[View in documentation](modeling_mask2former.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...e directly passed to [`~Mask2FormerImageProcessor.post_process_semantic_segmentation`] or     [`~Mask2FormerImageProcessor.post_proces...

[View in documentation](modeling_mask2former.py_docs.md)

### `pre_norm`

Occurrences: 3

Context: ...f.embed_dim = self.config.hidden_dim         self.pre_norm = self.config.pre_norm         self.self_attn = M...

[View in documentation](modeling_mask2former.py_docs.md)

### `pred_coordinates`

Occurrences: 2

Context: ...tes, align_corners=False).squeeze(1)              pred_coordinates = point_coordinates.repeat(pred_mask.shape[0], 1,...

[View in documentation](modeling_mask2former.py_docs.md)

### `pred_instance_map`

Occurrences: 2

Context: ...sing to get instance segmentation map         >>> pred_instance_map = image_processor.post_process_instance_segmentat...

[View in documentation](modeling_mask2former.py_docs.md)

### `pred_logits`

Occurrences: 4

Context: ...cted and ground truth labels.         """         pred_logits = class_queries_logits         batch_size, num_qu...

[View in documentation](modeling_mask2former.py_docs.md)

### `pred_logits_transposed`

Occurrences: 2

Context: ... -> (batch_size, num_labels, num_queries)         pred_logits_transposed = pred_logits.transpose(1, 2)         loss_ce = c...

[View in documentation](modeling_mask2former.py_docs.md)

### `pred_mask`

Occurrences: 10

Context: ...= class_queries_logits[i].softmax(-1)             pred_mask = masks_queries_logits[i]              # Compute ...

[View in documentation](modeling_mask2former.py_docs.md)

### `pred_masks`

Occurrences: 6

Context: ...(batch_size * num_queries, height, width)         pred_masks = masks_queries_logits[src_idx]         # shape (...

[View in documentation](modeling_mask2former.py_docs.md)

### `pred_panoptic_map`

Occurrences: 2

Context: ...sing to get panoptic segmentation map         >>> pred_panoptic_map = image_processor.post_process_panoptic_segmentat...

[View in documentation](modeling_mask2former.py_docs.md)

### `pred_probs`

Occurrences: 2

Context: ...]         for i in range(batch_size):             pred_probs = class_queries_logits[i].softmax(-1)            ...

[View in documentation](modeling_mask2former.py_docs.md)

### `pred_semantic_map`

Occurrences: 2

Context: ...sing to get semantic segmentation map         >>> pred_semantic_map = image_processor.post_process_semantic_segmentat...

[View in documentation](modeling_mask2former.py_docs.md)

### `predicted_mask`

Occurrences: 4

Context: ...mediate += (intermediate_hidden_states,)          predicted_mask, attention_mask = self.mask_predictor(           ...

[View in documentation](modeling_mask2former.py_docs.md)

### `predictions_indices`

Occurrences: 2

Context: ...) for i, (src, _) in enumerate(indices)])         predictions_indices = torch.cat([src for (src, _) in indices])       ...

[View in documentation](modeling_mask2former.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...hidden_states_original), -1, batch_size)          proj_shape = (batch_size * self.num_heads, -1, self.head_dim...

[View in documentation](modeling_mask2former.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import compile_compatible_method_lru_cache from ....

[View in documentation](modeling_mask2former.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_mask2former.py_docs.md)

### `queries_embedder`

Occurrences: 2

Context: ...ats=hidden_dim // 2, normalize=True)         self.queries_embedder = nn.Embedding(config.num_queries, hidden_dim)   ...

[View in documentation](modeling_mask2former.py_docs.md)

### `queries_features`

Occurrences: 2

Context: ...ding(config.num_queries, hidden_dim)         self.queries_features = nn.Embedding(config.num_queries, hidden_dim)   ...

[View in documentation](modeling_mask2former.py_docs.md)

### `query_embeddings`

Occurrences: 2

Context: ...# [num_queries, batch_size, num_channels]         query_embeddings = self.queries_embedder.weight.unsqueeze(1).repea...

[View in documentation](modeling_mask2former.py_docs.md)

### `query_features`

Occurrences: 2

Context: ...ght.unsqueeze(1).repeat(1, batch_size, 1)         query_features = self.queries_features.weight.unsqueeze(1).repea...

[View in documentation](modeling_mask2former.py_docs.md)

### `query_position_embeddings`

Occurrences: 16

Context: ...mbeddings: Optional[torch.Tensor] = None,         query_position_embeddings: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_mask2former.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...ion_embeddings)          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_mask2former.py_docs.md)

### `reduce`

Occurrences: 3

Context: ...ort PartialState     from accelerate.utils import reduce  logger = logging.get_logger(__name__)   @datacla...

[View in documentation](modeling_mask2former.py_docs.md)

### `ref_x`

Occurrences: 4

Context: ...numerate(spatial_shapes_list):             ref_y, ref_x = torch.meshgrid(                 torch.linspace(...

[View in documentation](modeling_mask2former.py_docs.md)

### `ref_y`

Occurrences: 4

Context: ...h) in enumerate(spatial_shapes_list):             ref_y, ref_x = torch.meshgrid(                 torch.li...

[View in documentation](modeling_mask2former.py_docs.md)

### `reference_points`

Occurrences: 23

Context: ...mbeddings: Optional[torch.Tensor] = None,         reference_points=None,         spatial_shapes_list=None,         l...

[View in documentation](modeling_mask2former.py_docs.md)

### `reference_points_list`

Occurrences: 3

Context: ...ries, num_feature_levels, 2)`         """         reference_points_list = []         for lvl, (height, width) in enumerat...

[View in documentation](modeling_mask2former.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...    empty_weight[-1] = self.eos_coef         self.register_buffer("empty_weight", empty_weight)          # pointwis...

[View in documentation](modeling_mask2former.py_docs.md)

### `requests`

Occurrences: 6

Context: ...     >>> from PIL import Image         >>> import requests         >>> import torch          >>> # Load Mask...

[View in documentation](modeling_mask2former.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ile_utils import ModelOutput, is_scipy_available, requires_backends from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mask2former.py_docs.md)

### `return_dict`

Occurrences: 26

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_mask2former.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ....raw)         >>> inputs = image_processor(image, return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_mask2former.py_docs.md)

### `returns`

Occurrences: 4

Context: ...ulti-Scale Deformable Attention based decoder. It returns     the mask features and the multiscale features...

[View in documentation](modeling_mask2former.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ..._t = self.temperature ** (2 * torch.div(dim_t, 2, rounding_mode="floor") / self.num_pos_feats)          pos_x = x...

[View in documentation](modeling_mask2former.py_docs.md)

### `sample_point`

Occurrences: 6

Context: ...ojects/PointRend/point_rend/point_features.py def sample_point(     input_features: torch.Tensor, point_coordina...

[View in documentation](modeling_mask2former.py_docs.md)

### `sample_points_using_uncertainty`

Occurrences: 2

Context: ...h.no_grad():             point_coordinates = self.sample_points_using_uncertainty(                 pred_masks,                 lamb...

[View in documentation](modeling_mask2former.py_docs.md)

### `sampling_grid_l_`

Occurrences: 2

Context: ...ize*num_heads, num_queries, num_points, 2         sampling_grid_l_ = sampling_grids[:, :, :, level_id].transpose(1, ...

[View in documentation](modeling_mask2former.py_docs.md)

### `sampling_grids`

Occurrences: 2

Context: ...eight, width in value_spatial_shapes], dim=1)     sampling_grids = 2 * sampling_locations - 1     sampling_value_l...

[View in documentation](modeling_mask2former.py_docs.md)

### `sampling_locations`

Occurrences: 6

Context: ...e_spatial_shapes: Union[Tensor, list[tuple]],     sampling_locations: Tensor,     attention_weights: Tensor, ) -> Tens...

[View in documentation](modeling_mask2former.py_docs.md)

### `sampling_offsets`

Occurrences: 7

Context: ...ds         self.n_points = n_points          self.sampling_offsets = nn.Linear(embed_dim, num_heads * n_levels * n_p...

[View in documentation](modeling_mask2former.py_docs.md)

### `sampling_value_l_`

Occurrences: 2

Context: ...eads, hidden_dim, num_queries, num_points         sampling_value_l_ = nn.functional.grid_sample(             value_l_...

[View in documentation](modeling_mask2former.py_docs.md)

### `sampling_value_list`

Occurrences: 3

Context: ...  sampling_grids = 2 * sampling_locations - 1     sampling_value_list = []     for level_id, (height, width) in enumera...

[View in documentation](modeling_mask2former.py_docs.md)

### `scipy.optimize`

Occurrences: 1

Context: ...2FormerConfig   if is_scipy_available():     from scipy.optimize import linear_sum_assignment  if is_accelerate_av...

[View in documentation](modeling_mask2former.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...nal), -1, batch_size)         else:             # self_attention             key_states = self._shape(self.k_proj(...

[View in documentation](modeling_mask2former.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...self.embed_dim = config.feature_size         self.self_attn = Mask2FormerPixelDecoderEncoderMultiscaleDeforma...

[View in documentation](modeling_mask2former.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 5

Context: ...,             n_points=4,         )          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_mask2former.py_docs.md)

### `self_attn_weights`

Occurrences: 6

Context: ...n Block         cross_attn_weights = None         self_attn_weights = None          residual = hidden_states         ...

[View in documentation](modeling_mask2former.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_size: int):         return tensor.vie...

[View in documentation](modeling_mask2former.py_docs.md)

### `sequence_length`

Occurrences: 21

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Attentions weights fr...

[View in documentation](modeling_mask2former.py_docs.md)

### `sigmoid_cross_entropy_loss`

Occurrences: 4

Context: ...ss = loss.sum() / num_masks     return loss   def sigmoid_cross_entropy_loss(inputs: torch.Tensor, labels: torch.Tensor, num_m...

[View in documentation](modeling_mask2former.py_docs.md)

### `size_list`

Occurrences: 3

Context: ...   multi_stage_positional_embeddings = []         size_list = []          for i in range(self.num_feature_lev...

[View in documentation](modeling_mask2former.py_docs.md)

### `source_len`

Occurrences: 7

Context: ..._states = value_states.view(*proj_shape)          source_len = key_states.size(1)          attn_weights = torc...

[View in documentation](modeling_mask2former.py_docs.md)

### `spatial_shapes`

Occurrences: 3

Context: ...pose(1, 2) for embed in input_embeds], 1)         spatial_shapes = torch.as_tensor(spatial_shapes_list, dtype=torc...

[View in documentation](modeling_mask2former.py_docs.md)

### `spatial_shapes_list`

Occurrences: 23

Context: ...r] = None,         reference_points=None,         spatial_shapes_list=None,         level_start_index=None,         out...

[View in documentation](modeling_mask2former.py_docs.md)

### `split_sizes`

Occurrences: 4

Context: ...el_start_index_list[-1] + height * width)         split_sizes = [None] * self.num_feature_levels         for i ...

[View in documentation](modeling_mask2former.py_docs.md)

### `src_idx`

Occurrences: 2

Context: ...d truth,               masks.         """         src_idx = self._get_predictions_permutation_indices(indic...

[View in documentation](modeling_mask2former.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...   Attention mask of shape `(1, seq_len, tgt_len, src_len)`.             position_embeddings (`torch.FloatT...

[View in documentation](modeling_mask2former.py_docs.md)

### `target_classes`

Occurrences: 4

Context: ...  )  # shape of (batch_size, num_queries)         target_classes = torch.full(             (batch_size, num_querie...

[View in documentation](modeling_mask2former.py_docs.md)

### `target_classes_o`

Occurrences: 2

Context: ...es)  # shape of (batch_size, num_queries)         target_classes_o = torch.cat(             [target[j] for target, (...

[View in documentation](modeling_mask2former.py_docs.md)

### `target_coordinates`

Occurrences: 2

Context: ..._points, 2, device=pred_mask.device)              target_coordinates = point_coordinates.repeat(target_mask.shape[0], ...

[View in documentation](modeling_mask2former.py_docs.md)

### `target_indices`

Occurrences: 2

Context: ...) for i, (_, tgt) in enumerate(indices)])         target_indices = torch.cat([tgt for (_, tgt) in indices])       ...

[View in documentation](modeling_mask2former.py_docs.md)

### `target_len`

Occurrences: 12

Context: ... key_value_states is not None         batch_size, target_len, embed_dim = hidden_states.size()          # add ...

[View in documentation](modeling_mask2former.py_docs.md)

### `target_mask`

Occurrences: 8

Context: ...ass = -pred_probs[:, class_labels[i]]             target_mask = mask_labels[i].to(pred_mask)             target...

[View in documentation](modeling_mask2former.py_docs.md)

### `target_masks`

Occurrences: 7

Context: ...k the targets to the num_labels dimension         target_masks, _ = self._pad_images_to_max_in_batch(mask_labels...

[View in documentation](modeling_mask2former.py_docs.md)

### `target_sizes`

Occurrences: 3

Context: ...s_instance_segmentation(         ...     outputs, target_sizes=[(image.height, image.width)]         ... )[0]   ...

[View in documentation](modeling_mask2former.py_docs.md)

### `tgt_idx`

Occurrences: 2

Context: ..._predictions_permutation_indices(indices)         tgt_idx = self._get_targets_permutation_indices(indices) ...

[View in documentation](modeling_mask2former.py_docs.md)

### `tgt_len`

Occurrences: 2

Context: ...            Attention mask of shape `(1, seq_len, tgt_len, src_len)`.             position_embeddings (`tor...

[View in documentation](modeling_mask2former.py_docs.md)

### `torch`

Occurrences: 314

Context: ...import Optional, Union  import numpy as np import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_mask2former.py_docs.md)

### `total_elements`

Occurrences: 2

Context: ...e_length, _ = encoder_hidden_states.shape         total_elements = sum(height * width for height, width in spatial...

[View in documentation](modeling_mask2former.py_docs.md)

### `train_num_points`

Occurrences: 1

Context: ... loss parameters         self.num_points = config.train_num_points         self.oversample_ratio = config.oversample...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformer`

Occurrences: 11

Context: ... Tuple of mask predictions from all layers of the transformer decoder.     intermediate_hidden_states (`tuple(t...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformer_decoder_hidden_states`

Occurrences: 13

Context: ...d when `output_hidden_states=True` is passed.     transformer_decoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*):        ...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformer_decoder_intermediate_states`

Occurrences: 7

Context: ...d when `output_hidden_states=True` is passed.     transformer_decoder_intermediate_states (`tuple(torch.FloatTensor)` of shape `(num_querie...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformer_decoder_last_hidden_state`

Occurrences: 7

Context: ...of the last stage of the pixel decoder model.     transformer_decoder_last_hidden_state (`tuple(torch.FloatTensor)`):         Final outpu...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformer_feature_strides`

Occurrences: 2

Context: ...hannels[-self.num_feature_levels :]          self.transformer_feature_strides = config.feature_strides[-self.num_feature_levels...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformer_in_channels`

Occurrences: 3

Context: ...True)         self.num_feature_levels = 3         transformer_in_channels = feature_channels[-self.num_feature_levels :]   ...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformer_module`

Occurrences: 2

Context: ... Mask2FormerPixelLevelModule(config)         self.transformer_module = Mask2FormerTransformerModule(in_features=config...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformer_module_output`

Occurrences: 6

Context: ...en_states=output_hidden_states         )          transformer_module_output = self.transformer_module(             multi_scal...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...eze(3)      return point_features   # Copied from transformers.models.maskformer.modeling_maskformer.dice_loss d...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformers.models.detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention`

Occurrences: 1

Context: ...(0, 3, 1, 2)         return pos   # Modified from transformers.models.detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention class Mask2FormerPixelDecoderEncoderMultiscaleDef...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrAttention`

Occurrences: 1

Context: ...multi_scale_features,         )   # Modified from transformers.models.detr.modeling_detr.DetrAttention with Detr->Mask2Former class Mask2FormerAttention...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformers.models.maskformer.modeling_maskformer.MaskFormerSinePositionEmbedding`

Occurrences: 1

Context: ...tput.transpose(1, 2).contiguous()   # Copied from transformers.models.maskformer.modeling_maskformer.MaskFormerSinePositionEmbedding with MaskFormer->Mask2Former class Mask2FormerSin...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformers.models.maskformer.modeling_maskformer.PredictionBlock`

Occurrences: 1

Context: ...diate_mask_predictions,         )   # Copied from transformers.models.maskformer.modeling_maskformer.PredictionBlock with MaskFormer->Mask2Former class Mask2FormerPre...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformers.models.maskformer.modeling_maskformer.dice_loss`

Occurrences: 1

Context: ...eze(3)      return point_features   # Copied from transformers.models.maskformer.modeling_maskformer.dice_loss def dice_loss(inputs: Tensor, labels: Tensor, num...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformers.models.maskformer.modeling_maskformer.pair_wise_dice_loss`

Occurrences: 1

Context: ...sum() / num_masks     return loss   # Copied from transformers.models.maskformer.modeling_maskformer.pair_wise_dice_loss def pair_wise_dice_loss(inputs: Tensor, labels: T...

[View in documentation](modeling_mask2former.py_docs.md)

### `transformers.models.oneformer.modeling_oneformer.multi_scale_deformable_attention`

Occurrences: 1

Context: ..., min=1)         return num_masks   # Copied from transformers.models.oneformer.modeling_oneformer.multi_scale_deformable_attention def multi_scale_deformable_attention(     value: ...

[View in documentation](modeling_mask2former.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_mask2former.py_docs.md)

### `uncertainty_function`

Occurrences: 3

Context: ...      self,         logits: torch.Tensor,         uncertainty_function,         num_points: int,         oversample_rati...

[View in documentation](modeling_mask2former.py_docs.md)

### `uncertainty_scores`

Occurrences: 2

Context: ...he highest uncertainty score.         """         uncertainty_scores = -(torch.abs(logits))         return uncertainty...

[View in documentation](modeling_mask2former.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 3

Context: ... torch.Tensor]`, *optional*):                 if `use_auxiliary_loss` was set to `true` in [`Mask2FormerConfig`], then...

[View in documentation](modeling_mask2former.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states = inputs_embeds         re...

[View in documentation](modeling_mask2former.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_mask2former.py_docs.md)

### `valid_height`

Occurrences: 2

Context: ...""          _, height, width = mask.shape         valid_height = torch.sum(~mask[:, :, 0], 1)         valid_widt...

[View in documentation](modeling_mask2former.py_docs.md)

### `valid_ratio`

Occurrences: 2

Context: ...tio_width = valid_width.to(dtype) / width         valid_ratio = torch.stack([valid_ratio_width, valid_ratio_hei...

[View in documentation](modeling_mask2former.py_docs.md)

### `valid_ratio_height`

Occurrences: 2

Context: ...alid_width = torch.sum(~mask[:, 0, :], 1)         valid_ratio_height = valid_height.to(dtype) / height         valid_r...

[View in documentation](modeling_mask2former.py_docs.md)

### `valid_ratio_width`

Occurrences: 2

Context: ..._height = valid_height.to(dtype) / height         valid_ratio_width = valid_width.to(dtype) / width         valid_rat...

[View in documentation](modeling_mask2former.py_docs.md)

### `valid_ratios`

Occurrences: 13

Context: ...    def get_reference_points(spatial_shapes_list, valid_ratios, device):         """         Get reference point...

[View in documentation](modeling_mask2former.py_docs.md)

### `valid_width`

Occurrences: 2

Context: ...lid_height = torch.sum(~mask[:, :, 0], 1)         valid_width = torch.sum(~mask[:, 0, :], 1)         valid_rati...

[View in documentation](modeling_mask2former.py_docs.md)

### `value_l_`

Occurrences: 2

Context: ...size*num_heads, hidden_dim, height, width         value_l_ = (             value_list[level_id].flatten(2).t...

[View in documentation](modeling_mask2former.py_docs.md)

### `value_list`

Occurrences: 2

Context: ...els, num_points, _ = sampling_locations.shape     value_list = value.split([height * width for height, width i...

[View in documentation](modeling_mask2former.py_docs.md)

### `value_proj`

Occurrences: 4

Context: ...im, num_heads * n_levels * n_points)         self.value_proj = nn.Linear(embed_dim, embed_dim)         self.ou...

[View in documentation](modeling_mask2former.py_docs.md)

### `value_spatial_shapes`

Occurrences: 3

Context: ...cale_deformable_attention(     value: Tensor,     value_spatial_shapes: Union[Tensor, list[tuple]],     sampling_locatio...

[View in documentation](modeling_mask2former.py_docs.md)

### `value_states`

Occurrences: 5

Context: ...oj(key_value_states), -1, batch_size)             value_states = self._shape(self.v_proj(key_value_states_origin...

[View in documentation](modeling_mask2former.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...PyTorch Mask2Former model."""  import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_mask2former.py_docs.md)

### `weight_dict`

Occurrences: 9

Context: ...    def __init__(self, config: Mask2FormerConfig, weight_dict: dict[str, float]):         """         The Mask2...

[View in documentation](modeling_mask2former.py_docs.md)

### `when`

Occurrences: 21

Context: .... Attentions weights from pixel decoder. Returned when `output_attentions=True` is passed         or whe...

[View in documentation](modeling_mask2former.py_docs.md)

### `width_grid`

Occurrences: 1

Context: ...s) or (batch_size, channels,         height_grid, width_grid):             A tensor that contains features for...

[View in documentation](modeling_mask2former.py_docs.md)

### `with_pos_embed`

Occurrences: 10

Context: ...t_proj = nn.Linear(embed_dim, embed_dim)      def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: ...

[View in documentation](modeling_mask2former.py_docs.md)

### `world_size`

Occurrences: 3

Context: ..._masks, dtype=torch.float, device=device)         world_size = 1         if is_accelerate_available():        ...

[View in documentation](modeling_mask2former.py_docs.md)

### `x_embed`

Occurrences: 5

Context: ...ype)         y_embed = not_mask.cumsum(1)         x_embed = not_mask.cumsum(2)         if self.normalize:  ...

[View in documentation](modeling_mask2former.py_docs.md)

### `xavier_std`

Occurrences: 3

Context: ...f _init_weights(self, module: nn.Module):         xavier_std = self.config.init_xavier_std         std = self....

[View in documentation](modeling_mask2former.py_docs.md)

### `xavier_uniform_`

Occurrences: 5

Context: ...ion, nn.Sequential):                         init.xavier_uniform_(input_projection.weight, gain=xavier_std)        ...

[View in documentation](modeling_mask2former.py_docs.md)

### `y_embed`

Occurrences: 5

Context: ...ool)         not_mask = (~mask).to(dtype)         y_embed = not_mask.cumsum(1)         x_embed = not_mask.c...

[View in documentation](modeling_mask2former.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ... cross_entropy_loss_neg = criterion(inputs, torch.zeros_like(inputs))      loss_pos = torch.matmul(cross_entro...

[View in documentation](modeling_mask2former.py_docs.md)

