# Keywords: modeling_oneformer.py

**File**: `src/transformers/models/oneformer/modeling_oneformer.py`
**Keywords extracted**: 572

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_oneformer.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ... Task inputs. Task inputs can be obtained using [`AutoImageProcessor`]. See [`OneFormerProcessor.__call__`]           ...

[View in documentation](modeling_oneformer.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_oneformer.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 1

Context: ...s, mask     predictions and contrastive logits to BaseModelOutputWithCrossAttentions.     """ ) class OneFormerTransformerDecoderOutpu...

[View in documentation](modeling_oneformer.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...   )          # must use bool type         # If a BoolTensor is provided, positions with ``True`` are not allo...

[View in documentation](modeling_oneformer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...ies, _ = pred_logits.shape         criterion = nn.CrossEntropyLoss(weight=self.empty_weight)         idx = self._get...

[View in documentation](modeling_oneformer.py_docs.md)

### `DeformableDetr`

Occurrences: 2

Context: ...ormable_detr.DeformableDetrFrozenBatchNorm2d with DeformableDetr->OneFormerPixelDecoder class OneFormerPixelDecode...

[View in documentation](modeling_oneformer.py_docs.md)

### `DeformableDetrEncoder`

Occurrences: 2

Context: ...transformers.models.detr.modeling_deformable_detr.DeformableDetrEncoder with DeformableDetrEncoder->OneFormerPixelDecoder...

[View in documentation](modeling_oneformer.py_docs.md)

### `DeformableDetrMultiscaleDeformableAttention`

Occurrences: 2

Context: ...transformers.models.detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention with DeformableDetr->OneFormerPixelDecoderEncoder...

[View in documentation](modeling_oneformer.py_docs.md)

### `DetrAttention`

Occurrences: 1

Context: ...ified from transformers.models.detr.modeling_detr.DetrAttention with Detr->OneFormer class OneFormerAttention(nn....

[View in documentation](modeling_oneformer.py_docs.md)

### `FloatTensor`

Occurrences: 99

Context: ...ModelOutput):     r"""     object_queries (`torch.FloatTensor` of shape `(batch_size, num_queries, hidden_dim)`...

[View in documentation](modeling_oneformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_oneformer.py_docs.md)

### `GroupNorm`

Occurrences: 5

Context: ...v_dim, kernel_size=1),                         nn.GroupNorm(32, config.conv_dim),                     )      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 SHI Labs and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_oneformer.py_docs.md)

### `Image`

Occurrences: 5

Context: ... [Masked-attention Mask Transformer for Universal Image         Segmentation](https://huggingface.co/pape...

[View in documentation](modeling_oneformer.py_docs.md)

### `LayerNorm`

Occurrences: 21

Context: ...        )          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_oneformer.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...erence points.             spatial_shapes (`torch.LongTensor`, *optional*):                 Spatial shapes of ...

[View in documentation](modeling_oneformer.py_docs.md)

### `MaskFormerSinePositionEmbedding`

Occurrences: 1

Context: ...ransformers.models.maskformer.modeling_maskformer.MaskFormerSinePositionEmbedding with Mask->One class OneFormerSinePositionEmbeddi...

[View in documentation](modeling_oneformer.py_docs.md)

### `ModelOutput`

Occurrences: 6

Context: ...tible_method_lru_cache from ...utils import (     ModelOutput,     auto_docstring,     is_accelerate_available,...

[View in documentation](modeling_oneformer.py_docs.md)

### `ModuleList`

Occurrences: 6

Context: ...nment   def _get_clones(module, N):     return nn.ModuleList([copy.deepcopy(module) for i in range(N)])   def ...

[View in documentation](modeling_oneformer.py_docs.md)

### `MultiheadAttention`

Occurrences: 5

Context: ...per().__init__()         self.multihead_attn = nn.MultiheadAttention(embed_dim, num_heads, dropout=dropout)          s...

[View in documentation](modeling_oneformer.py_docs.md)

### `NoneType`

Occurrences: 1

Context: ...e:             raise ValueError("text must not be NoneType")         if text.ndim not in [2, 3]:            ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormer`

Occurrences: 8

Context: ...s and # limitations under the License. """PyTorch OneFormer model."""  import copy import math import warning...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerAttention`

Occurrences: 2

Context: ...ing_detr.DetrAttention with Detr->OneFormer class OneFormerAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerConfig`

Occurrences: 17

Context: ...oad_backbone from .configuration_oneformer import OneFormerConfig   if is_accelerate_available():     from accelera...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerForUniversalSegmentation`

Occurrences: 4

Context: ... and panoptic image segmentation.     """ ) class OneFormerForUniversalSegmentation(OneFormerPreTrainedModel):     main_input_name = ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerForUniversalSegmentationOutput`

Occurrences: 4

Context: ...(     custom_intro="""     Class for outputs of [`OneFormerForUniversalSegmentationOutput`].      This output can be directly passed to [`~...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerHungarianMatcher`

Occurrences: 4

Context: ...64c653d9a/oneformer/modeling/matcher.py#L93 class OneFormerHungarianMatcher(nn.Module):     def __init__(         self, cost_...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerImageProcessor`

Occurrences: 4

Context: ...`].      This output can be directly passed to [`~OneFormerImageProcessor.post_process_semantic_segmentation`] or     [`~On...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerLoss`

Occurrences: 3

Context: ...         ]         return matched_indices   class OneFormerLoss(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerMLPPredictionHead`

Occurrences: 5

Context: ...         return self.forward_post(output)   class OneFormerMLPPredictionHead(nn.Module):     def __init__(self, input_dim: int...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerModel`

Occurrences: 6

Context: ...(     custom_intro="""     Class for outputs of [`OneFormerModel`]. This class returns all the needed hidden state...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerModelOutput`

Occurrences: 3

Context: ...den states to compute the logits.     """ ) class OneFormerModelOutput(ModelOutput):     r"""     encoder_hidden_states ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerPixelDecoder`

Occurrences: 4

Context: ...ormableDetrFrozenBatchNorm2d with DeformableDetr->OneFormerPixelDecoder class OneFormerPixelDecoderFrozenBatchNorm2d(nn.M...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerPixelDecoderEncoder`

Occurrences: 1

Context: ...ultiscaleDeformableAttention with DeformableDetr->OneFormerPixelDecoderEncoder class OneFormerPixelDecoderEncoderMultiscaleDefor...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerPixelDecoderEncoderLayer`

Occurrences: 3

Context: ...         return output, attention_weights   class OneFormerPixelDecoderEncoderLayer(nn.Module):     def __init__(self, config: OneFor...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerPixelDecoderEncoderMultiscaleDeformableAttention`

Occurrences: 3

Context: ...eformableDetr->OneFormerPixelDecoderEncoder class OneFormerPixelDecoderEncoderMultiscaleDeformableAttention(nn.Module):     """     Multiscale deformable att...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerPixelDecoderEncoderOnly`

Occurrences: 3

Context: ...DeformableDetrEncoder with DeformableDetrEncoder->OneFormerPixelDecoderEncoderOnly class OneFormerPixelDecoderEncoderOnly(nn.Module)...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerPixelDecoderFrozenBatchNorm2d`

Occurrences: 1

Context: ... with DeformableDetr->OneFormerPixelDecoder class OneFormerPixelDecoderFrozenBatchNorm2d(nn.Module):     """     BatchNorm2d where the bat...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerPixelDecoderOutput`

Occurrences: 3

Context: ...sk2FormerPixelDecoderOutput with Mask2->One class OneFormerPixelDecoderOutput(ModelOutput):     r"""     multi_scale_features (...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerPixelLevelModule`

Occurrences: 2

Context: ...Mask2FormerPixelLevelModule with Mask2->One class OneFormerPixelLevelModule(nn.Module):     def __init__(self, config: OneFor...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerPixelLevelModuleOutput`

Occurrences: 3

Context: ...formable Attention based decoder.     """ ) class OneFormerPixelLevelModuleOutput(ModelOutput):     r"""     encoder_features (List...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerPreTrainedModel`

Occurrences: 4

Context: ...       return task_tokens   @auto_docstring class OneFormerPreTrainedModel(PreTrainedModel):     config: OneFormerConfig    ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerProcessor`

Occurrences: 6

Context: ...n be obtained using [`AutoImageProcessor`]. See [`OneFormerProcessor.__call__`]             for details.         text_...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerSinePositionEmbedding`

Occurrences: 3

Context: ...tional encoding         self.position_embedding = OneFormerSinePositionEmbedding(num_pos_feats=config.conv_dim // 2, normalize=Tru...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTaskModel`

Occurrences: 2

Context: ...ctx], dim=1)          return text_queries   class OneFormerTaskModel(nn.Module):     def __init__(self, config: OneFor...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTextContextDecoder`

Occurrences: 1

Context: ...dden_state)))         return hidden_state   class OneFormerTextContextDecoder(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTextEncoder`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class OneFormerTextEncoder(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTextMLP`

Occurrences: 2

Context: ...       return self.out_proj(hidden_state)   class OneFormerTextMLP(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTextMapper`

Occurrences: 2

Context: ...max(dim=-1)]          return hidden_state   class OneFormerTextMapper(nn.Module):     def __init__(self, config: OneFor...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTextMapperAttention`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class OneFormerTextMapperAttention(nn.Module):     def __init__(self, dim, num_heads...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTextTransformer`

Occurrences: 3

Context: ...dden_states          return hidden_states   class OneFormerTextTransformer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTextTransformerDecoderLayer`

Occurrences: 2

Context: ...f.proj_drop(output)         return output   class OneFormerTextTransformerDecoderLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTextTransformerLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class OneFormerTextTransformerLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTransformerDecoder`

Occurrences: 3

Context: ...d)         return queries.transpose(1, 2)   class OneFormerTransformerDecoder(nn.Module):     """     Transformer decoder     "...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTransformerDecoderCrossAttentionLayer`

Occurrences: 2

Context: ...mask, output_key_padding_mask, query_pos)   class OneFormerTransformerDecoderCrossAttentionLayer(nn.Module):     def __init__(         self, embed...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTransformerDecoderFFNLayer`

Occurrences: 2

Context: ... memory_key_padding_mask, pos, query_pos)   class OneFormerTransformerDecoderFFNLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTransformerDecoderLayer`

Occurrences: 3

Context: ...  # refactored from original implementation class OneFormerTransformerDecoderLayer(nn.Module):     def __init__(self, config: OneFor...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTransformerDecoderOutput`

Occurrences: 3

Context: ...seModelOutputWithCrossAttentions.     """ ) class OneFormerTransformerDecoderOutput(BaseModelOutput):     r"""     object_queries (`t...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTransformerDecoderQueryTransformer`

Occurrences: 3

Context: ...    pos,             query_pos,         )   class OneFormerTransformerDecoderQueryTransformer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTransformerDecoderQueryTransformerDecoder`

Occurrences: 2

Context: ...oss_attn_weights)          return outputs   class OneFormerTransformerDecoderQueryTransformerDecoder(nn.Module):     def __init__(self, decoder_layer,...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTransformerDecoderQueryTransformerDecoderLayer`

Occurrences: 2

Context: ...iate)          return output.unsqueeze(0)   class OneFormerTransformerDecoderQueryTransformerDecoderLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTransformerDecoderSelfAttentionLayer`

Occurrences: 2

Context: ...return attn_output, attn_weights_reshaped   class OneFormerTransformerDecoderSelfAttentionLayer(nn.Module):     def __init__(         self, embed...

[View in documentation](modeling_oneformer.py_docs.md)

### `OneFormerTransformerModule`

Occurrences: 3

Context: ...         ]         return tuple(aux_list)   class OneFormerTransformerModule(nn.Module):     """     The OneFormer's transform...

[View in documentation](modeling_oneformer.py_docs.md)

### `Optional`

Occurrences: 122

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_oneformer.py_docs.md)

### `PartialState`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import PartialState     from accelerate.utils import reduce  logger =...

[View in documentation](modeling_oneformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils import compile_compatible_m...

[View in documentation](modeling_oneformer.py_docs.md)

### `PredictionBlock`

Occurrences: 3

Context: ...ims)):             layers.append(                 PredictionBlock(in_dim, out_dim, activation=nn.ReLU() if i < num_...

[View in documentation](modeling_oneformer.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch OneFormer model."""  import copy import math impo...

[View in documentation](modeling_oneformer.py_docs.md)

### `Tensor`

Occurrences: 220

Context: ...import numpy as np import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_oneformer.py_docs.md)

### `ValueError`

Occurrences: 15

Context: ...t_mask == 0 and cost_dice == 0:             raise ValueError("All costs can't be 0")         self.cost_class =...

[View in documentation](modeling_oneformer.py_docs.md)

### `__init__`

Occurrences: 64

Context: ...ass OneFormerHungarianMatcher(nn.Module):     def __init__(         self, cost_class: float = 1.0, cost_mask...

[View in documentation](modeling_oneformer.py_docs.md)

### `_get_aux_predictions`

Occurrences: 2

Context: ...tions[-1],             auxiliary_predictions=self._get_aux_predictions(                 intermediate_class_predictions, ...

[View in documentation](modeling_oneformer.py_docs.md)

### `_get_clones`

Occurrences: 2

Context: ...scipy.optimize import linear_sum_assignment   def _get_clones(module, N):     return nn.ModuleList([copy.deepco...

[View in documentation](modeling_oneformer.py_docs.md)

### `_get_predictions_permutation_indices`

Occurrences: 3

Context: ...Loss(weight=self.empty_weight)         idx = self._get_predictions_permutation_indices(indices)          # shape = (batch_size, num_quer...

[View in documentation](modeling_oneformer.py_docs.md)

### `_get_targets_permutation_indices`

Occurrences: 2

Context: ...rmutation_indices(indices)         tgt_idx = self._get_targets_permutation_indices(indices)         # shape (batch_size * num_querie...

[View in documentation](modeling_oneformer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...odalities = "image"      @torch.no_grad()     def _init_weights(self, module: nn.Module):         xavier_std = se...

[View in documentation](modeling_oneformer.py_docs.md)

### `_load_from_state_dict`

Occurrences: 2

Context: ...ter_buffer("running_var", torch.ones(n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata...

[View in documentation](modeling_oneformer.py_docs.md)

### `_max_by_axis`

Occurrences: 2

Context: ...or(np.log(1 / contrastive_temperature)))      def _max_by_axis(self, the_list: list[list[int]]) -> list[int]:   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `_pad_images_to_max_in_batch`

Occurrences: 2

Context: ...maxes[index], item)         return maxes      def _pad_images_to_max_in_batch(self, tensors: list[Tensor]) -> tuple[Tensor, Ten...

[View in documentation](modeling_oneformer.py_docs.md)

### `_shape`

Occurrences: 6

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_s...

[View in documentation](modeling_oneformer.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...erConfig   if is_accelerate_available():     from accelerate import PartialState     from accelerate.utils imp...

[View in documentation](modeling_oneformer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...     from accelerate import PartialState     from accelerate.utils import reduce  logger = logging.get_logger(__name...

[View in documentation](modeling_oneformer.py_docs.md)

### `activation_dropout`

Occurrences: 2

Context: ...f.activation_fn = nn.functional.relu         self.activation_dropout = config.dropout         self.fc1 = nn.Linear(sel...

[View in documentation](modeling_oneformer.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = nn.functional.relu         self.activation_drop...

[View in documentation](modeling_oneformer.py_docs.md)

### `add_dim`

Occurrences: 4

Context: ...s: torch.Tensor, point_coordinates: torch.Tensor, add_dim=False, **kwargs ) -> torch.Tensor:     """     A ...

[View in documentation](modeling_oneformer.py_docs.md)

### `add_module`

Occurrences: 3

Context: ...        nn.ReLU(),             )             self.add_module(f"adapter_{idx + 1}", lateral_conv)             s...

[View in documentation](modeling_oneformer.py_docs.md)

### `adds`

Occurrences: 1

Context: ...or outputs of the Transformer decoder. This class adds attributes for class predictions, mask     predic...

[View in documentation](modeling_oneformer.py_docs.md)

### `align_corners`

Occurrences: 8

Context: ...g_grid_l_, mode="bilinear", padding_mode="zeros", align_corners=False         )         sampling_value_list.appen...

[View in documentation](modeling_oneformer.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         for i...

[View in documentation](modeling_oneformer.py_docs.md)

### `as_tensor`

Occurrences: 4

Context: ...or         matched_indices = [             (torch.as_tensor(i, dtype=torch.int64), torch.as_tensor(j, dtype=t...

[View in documentation](modeling_oneformer.py_docs.md)

### `assigned_indices`

Occurrences: 2

Context: ... the hungarian algorithm in scipy                 assigned_indices: tuple[np.array] = linear_sum_assignment(cost_mat...

[View in documentation](modeling_oneformer.py_docs.md)

### `attention_mask`

Occurrences: 36

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_oneformer.py_docs.md)

### `attention_mask_target_size`

Occurrences: 4

Context: ...diction_heads(             output, mask_features, attention_mask_target_size=size_list[0]         )         intermediate_class...

[View in documentation](modeling_oneformer.py_docs.md)

### `attention_weights`

Occurrences: 21

Context: ...list[tuple]],     sampling_locations: Tensor,     attention_weights: Tensor, ) -> Tensor:     batch_size, _, num_head...

[View in documentation](modeling_oneformer.py_docs.md)

### `attn_drop`

Occurrences: 3

Context: ... dim, num_heads=8, qkv_bias=False, qk_scale=None, attn_drop=0.0, proj_drop=0.0):         super().__init__()  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `attn_mask`

Occurrences: 12

Context: ...mory, pos),             value=memory,             attn_mask=memory_mask,             key_padding_mask=memory_...

[View in documentation](modeling_oneformer.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_oneformer.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_oneformer.py_docs.md)

### `attn_std`

Occurrences: 2

Context: ...) * ((2 * module.num_layers) ** -0.5)             attn_std = module.width**-0.5             fc_std = (2 * mo...

[View in documentation](modeling_oneformer.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ... multi-scale feature maps.         hidden_states, attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_oneformer.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(batch_size, self.num_heads, t...

[View in documentation](modeling_oneformer.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...cache from ...utils import (     ModelOutput,     auto_docstring,     is_accelerate_available,     is_scipy_availa...

[View in documentation](modeling_oneformer.py_docs.md)

### `aux_list`

Occurrences: 2

Context: ...(self, outputs_class, outputs_seg_masks):         aux_list = [             {"class_queries_logits": a, "mask...

[View in documentation](modeling_oneformer.py_docs.md)

### `aux_outputs`

Occurrences: 3

Context: ...ary_predictions is not None:             for idx, aux_outputs in enumerate(auxiliary_predictions):             ...

[View in documentation](modeling_oneformer.py_docs.md)

### `auxiliary_predictions`

Occurrences: 21

Context: ...st[Tensor],         text_queries: Tensor,         auxiliary_predictions: Optional[dict[str, Tensor]] = None,         calc...

[View in documentation](modeling_oneformer.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...  logging,     requires_backends, ) from ...utils.backbone_utils import load_backbone from .configuration_oneforme...

[View in documentation](modeling_oneformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: OneFormerConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `batch_indices`

Occurrences: 4

Context: ...  # permute predictions following indices         batch_indices = torch.cat([torch.full_like(src, i) for i, (src,...

[View in documentation](modeling_oneformer.py_docs.md)

### `batch_shape`

Occurrences: 3

Context: ...len(tensors)         # compute finel size         batch_shape = [batch_size] + max_size         b, _, h, w = ba...

[View in documentation](modeling_oneformer.py_docs.md)

### `batch_size`

Occurrences: 133

Context: ...,     attention_weights: Tensor, ) -> Tensor:     batch_size, _, num_heads, hidden_dim = value.shape     _, nu...

[View in documentation](modeling_oneformer.py_docs.md)

### `build_attention_mask`

Occurrences: 2

Context: ...          heads=heads,             attn_mask=self.build_attention_mask(),             use_checkpoint=use_checkpoint,    ...

[View in documentation](modeling_oneformer.py_docs.md)

### `calculate_contrastive_loss`

Occurrences: 8

Context: ...ions: Optional[dict[str, Tensor]] = None,         calculate_contrastive_loss: bool = True,     ) -> dict[str, Tensor]:        ...

[View in documentation](modeling_oneformer.py_docs.md)

### `calculate_uncertainty`

Occurrences: 3

Context: ...                 pred_masks,                 self.calculate_uncertainty,                 self.num_points,                ...

[View in documentation](modeling_oneformer.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...torch.isnan(hidden_states).any():                 clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_oneformer.py_docs.md)

### `class_embed`

Occurrences: 2

Context: ..., config.hidden_dim, kernel_size=1)          self.class_embed = nn.Linear(config.hidden_dim, config.num_labels ...

[View in documentation](modeling_oneformer.py_docs.md)

### `class_labels`

Occurrences: 24

Context: ...ueries_logits, class_queries_logits, mask_labels, class_labels) -> list[tuple[Tensor]]:         """Performs the ...

[View in documentation](modeling_oneformer.py_docs.md)

### `class_predictions`

Occurrences: 2

Context: ....transformer_decoder_mask_predictions         >>> class_predictions = outputs.transformer_decoder_class_predictions  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `class_queries_logits`

Occurrences: 34

Context: ...rad()     def forward(self, masks_queries_logits, class_queries_logits, mask_labels, class_labels) -> list[tuple[Tensor]...

[View in documentation](modeling_oneformer.py_docs.md)

### `class_weight`

Occurrences: 2

Context: ...erHungarianMatcher(             cost_class=config.class_weight,             cost_dice=config.dice_weight,       ...

[View in documentation](modeling_oneformer.py_docs.md)

### `common_stride`

Occurrences: 3

Context: ...1,             padding=0,         )          self.common_stride = config.common_stride          # extra fpn level...

[View in documentation](modeling_oneformer.py_docs.md)

### `compile_compatible_method_lru_cache`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import compile_compatible_method_lru_cache from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_oneformer.py_docs.md)

### `computes`

Occurrences: 3

Context: ..._points: int = 12544     ):         """This class computes an assignment between the labels and the predicti...

[View in documentation](modeling_oneformer.py_docs.md)

### `configuration_oneformer`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_oneformer import OneFormerConfig   if is_accelerate_availab...

[View in documentation](modeling_oneformer.py_docs.md)

### `context_length`

Occurrences: 7

Context: ....Module):     def __init__(         self,         context_length: int,         width: int,         layers: int,   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `contrastive_logits`

Occurrences: 6

Context: ...ries representation for the region proposals.     contrastive_logits (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_oneformer.py_docs.md)

### `contrastive_queries_logits`

Occurrences: 12

Context: ...rs, padding_masks      def loss_contrastive(self, contrastive_queries_logits: Tensor, text_queries: Tensor):         """Comput...

[View in documentation](modeling_oneformer.py_docs.md)

### `contrastive_temperature`

Occurrences: 10

Context: ...,         importance_sample_ratio: float,         contrastive_temperature: Optional[float] = None,     ):         """      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `contrastive_weight`

Occurrences: 1

Context: ...ce_weight,             "loss_contrastive": config.contrastive_weight,         }          self.criterion = OneFormerLos...

[View in documentation](modeling_oneformer.py_docs.md)

### `conv_dim`

Occurrences: 14

Context: ...uper().__init__()         self.embed_dim = config.conv_dim         self.self_attn = OneFormerPixelDecoderEnc...

[View in documentation](modeling_oneformer.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_oneformer.py_docs.md)

### `cost_class`

Occurrences: 9

Context: ...tcher(nn.Module):     def __init__(         self, cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: ...

[View in documentation](modeling_oneformer.py_docs.md)

### `cost_dice`

Occurrences: 9

Context: ... cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: float = 1.0, num_points: int = 12544     ):     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `cost_mask`

Occurrences: 9

Context: ... __init__(         self, cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: float = 1.0, num_points:...

[View in documentation](modeling_oneformer.py_docs.md)

### `cost_matrix`

Occurrences: 4

Context: ...              # final cost matrix                 cost_matrix = self.cost_mask * cost_mask + self.cost_class * ...

[View in documentation](modeling_oneformer.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...proj         if is_cross_attention:             # cross_attentions             key_states = self._shape(self.k_proj(...

[View in documentation](modeling_oneformer.py_docs.md)

### `cross_attn`

Occurrences: 4

Context: ...        self.num_feature_levels = 3          self.cross_attn = OneFormerTransformerDecoderCrossAttentionLayer(...

[View in documentation](modeling_oneformer.py_docs.md)

### `cross_attn_weights`

Occurrences: 2

Context: ...         # Masked Cross Attention         output, cross_attn_weights = self.cross_attn(             output,           ...

[View in documentation](modeling_oneformer.py_docs.md)

### `cross_entropy`

Occurrences: 2

Context: ...ts_per_text.t()          loss_img = nn.functional.cross_entropy(             logits_per_img, torch.arange(len(log...

[View in documentation](modeling_oneformer.py_docs.md)

### `cross_entropy_loss`

Occurrences: 2

Context: ...rion = nn.BCEWithLogitsLoss(reduction="none")     cross_entropy_loss = criterion(inputs, labels)      loss = cross_ent...

[View in documentation](modeling_oneformer.py_docs.md)

### `cross_entropy_loss_neg`

Occurrences: 2

Context: ... = criterion(inputs, torch.ones_like(inputs))     cross_entropy_loss_neg = criterion(inputs, torch.zeros_like(inputs))    ...

[View in documentation](modeling_oneformer.py_docs.md)

### `cross_entropy_loss_pos`

Occurrences: 2

Context: ...rion = nn.BCEWithLogitsLoss(reduction="none")     cross_entropy_loss_pos = criterion(inputs, torch.ones_like(inputs))     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `cur_fpn`

Occurrences: 3

Context: ... output_conv = self.output_convs[idx]             cur_fpn = lateral_conv(feats)             # Following FPN...

[View in documentation](modeling_oneformer.py_docs.md)

### `custom_intro`

Occurrences: 6

Context: ...eturn num_masks   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of the Transformer...

[View in documentation](modeling_oneformer.py_docs.md)

### `d_model`

Occurrences: 34

Context: ...   raise ValueError(                 f"embed_dim (d_model) must be divisible by num_heads, but got {embed_d...

[View in documentation](modeling_oneformer.py_docs.md)

### `dataclass`

Occurrences: 6

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_oneformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ..."""  import copy import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_oneformer.py_docs.md)

### `decoder_features`

Occurrences: 5

Context: ...ps) of the model at the output of each stage.     decoder_features (List of `(torch.FloatTensor)`):         List of ...

[View in documentation](modeling_oneformer.py_docs.md)

### `decoder_last_feature`

Occurrences: 5

Context: ...ps) of the model at the output of each stage.     decoder_last_feature (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_oneformer.py_docs.md)

### `decoder_layer`

Occurrences: 4

Context: ...sformerDecoder(nn.Module):     def __init__(self, decoder_layer, num_layers, norm=None, return_intermediate=False...

[View in documentation](modeling_oneformer.py_docs.md)

### `decoder_layers`

Occurrences: 1

Context: ...sformerDecoderLayer(config) for _ in range(config.decoder_layers - 1)]         )          self.query_input_project...

[View in documentation](modeling_oneformer.py_docs.md)

### `decoder_norm`

Occurrences: 5

Context: ...ormalize_before, layer_norm_eps         )         decoder_norm = nn.LayerNorm(d_model, eps=layer_norm_eps)      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `decoder_output`

Occurrences: 8

Context: ...= self.encoder(pixel_values).feature_maps         decoder_output: OneFormerPixelDecoderOutput = self.decoder(featu...

[View in documentation](modeling_oneformer.py_docs.md)

### `deformable_detr`

Occurrences: 1

Context: ...r]]] = None   # Modified from transformers.models.deformable_detr.modeling_deformable_detr.DeformableDetrFrozenBatc...

[View in documentation](modeling_oneformer.py_docs.md)

### `device_type`

Occurrences: 1

Context: ...    ).squeeze(1)              with torch.autocast(device_type="cuda", enabled=False):                 pred_mask...

[View in documentation](modeling_oneformer.py_docs.md)

### `dice_loss`

Occurrences: 4

Context: ...ransformers.models.maskformer.modeling_maskformer.dice_loss def dice_loss(inputs: Tensor, labels: Tensor, num...

[View in documentation](modeling_oneformer.py_docs.md)

### `dice_weight`

Occurrences: 2

Context: ...config.class_weight,             cost_dice=config.dice_weight,             cost_mask=config.mask_weight,       ...

[View in documentation](modeling_oneformer.py_docs.md)

### `dim_feedforward`

Occurrences: 12

Context: ... __init__(         self,         d_model,         dim_feedforward=2048,         dropout=0.0,         activation="re...

[View in documentation](modeling_oneformer.py_docs.md)

### `dim_per_head`

Occurrences: 5

Context: ...embed_dim} and {num_heads}"             )         dim_per_head = embed_dim // num_heads         # check if dim_p...

[View in documentation](modeling_oneformer.py_docs.md)

### `dim_t`

Occurrences: 5

Context: ... (x_embed[:, :, -1:] + eps) * self.scale          dim_t = torch.arange(self.num_pos_feats, dtype=torch.in...

[View in documentation](modeling_oneformer.py_docs.md)

### `each`

Occurrences: 42

Context: ...puts. Stores the binary classification labels for each element in inputs             (0 for the negative...

[View in documentation](modeling_oneformer.py_docs.md)

### `embed_dim`

Occurrences: 51

Context: ... Deformable DETR.     """      def __init__(self, embed_dim: int, num_heads: int, n_levels: int, n_points: in...

[View in documentation](modeling_oneformer.py_docs.md)

### `empty_weight`

Occurrences: 5

Context: ...ght_dict         self.eos_coef = eos_coef         empty_weight = torch.ones(self.num_classes + 1)         empty_...

[View in documentation](modeling_oneformer.py_docs.md)

### `encode_text`

Occurrences: 2

Context: ...sor,     ) -> Tensor:         text_queries = self.encode_text(inputs)          return text_queries      def enc...

[View in documentation](modeling_oneformer.py_docs.md)

### `encoded_text`

Occurrences: 2

Context: ...rue          # [batch_size, num_channels]         encoded_text = self.text_encoder(text)          text_queries =...

[View in documentation](modeling_oneformer.py_docs.md)

### `encoder_attention_mask`

Occurrences: 2

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         position_embeddings: Optional[torch...

[View in documentation](modeling_oneformer.py_docs.md)

### `encoder_features`

Occurrences: 4

Context: ...PixelLevelModuleOutput(ModelOutput):     r"""     encoder_features (List of `(torch.FloatTensor)`):         List of ...

[View in documentation](modeling_oneformer.py_docs.md)

### `encoder_feedforward_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_feedforward_dim)         self.fc2 = nn.Linear(config.encoder_feed...

[View in documentation](modeling_oneformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 12

Context: ...s OneFormerModelOutput(ModelOutput):     r"""     encoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_oneformer.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... () if output_attentions else None         for i, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_oneformer.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* deformable attention layers. Each layer is a    ...

[View in documentation](modeling_oneformer.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... forward(         self,         features,         encoder_outputs=None,         output_attentions=None,         out...

[View in documentation](modeling_oneformer.py_docs.md)

### `encoder_states`

Occurrences: 6

Context: ...lid_ratios, device=inputs_embeds.device)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_oneformer.py_docs.md)

### `enforce_input_proj`

Occurrences: 1

Context: ...           if in_features != hidden_dim or config.enforce_input_proj:                 self.input_projections.append(nn...

[View in documentation](modeling_oneformer.py_docs.md)

### `eos_coef`

Occurrences: 6

Context: ...r,         weight_dict: dict[str, float],         eos_coef: float,         num_points: int,         oversamp...

[View in documentation](modeling_oneformer.py_docs.md)

### `error_msgs`

Occurrences: 2

Context: ..._metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix +...

[View in documentation](modeling_oneformer.py_docs.md)

### `fc_std`

Occurrences: 2

Context: ...        attn_std = module.width**-0.5             fc_std = (2 * module.width) ** -0.5             for laye...

[View in documentation](modeling_oneformer.py_docs.md)

### `feature_channels`

Occurrences: 6

Context: ...:     def __init__(self, config: OneFormerConfig, feature_channels):         super().__init__()          self.config...

[View in documentation](modeling_oneformer.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...atures: list[Tensor] = self.encoder(pixel_values).feature_maps         decoder_output: OneFormerPixelDecoderOutp...

[View in documentation](modeling_oneformer.py_docs.md)

### `file_utils`

Occurrences: 1

Context: ...*):                 Whether or not to return a [`~file_utils.ModelOutput`] instead of a plain tuple.         "...

[View in documentation](modeling_oneformer.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...orch.full(             (batch_size, num_queries), fill_value=self.num_classes, dtype=torch.int64, device=pred_...

[View in documentation](modeling_oneformer.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...der_feedforward_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_oneformer.py_docs.md)

### `forward`

Occurrences: 34

Context: ...points = num_points      @torch.no_grad()     def forward(self, masks_queries_logits, class_queries_logits,...

[View in documentation](modeling_oneformer.py_docs.md)

### `forward_post`

Occurrences: 8

Context: ... tensor if pos is None else tensor + pos      def forward_post(         self,         output,         output_mas...

[View in documentation](modeling_oneformer.py_docs.md)

### `forward_pre`

Occurrences: 8

Context: ...        return output, attention_weights      def forward_pre(         self,         output,         output_mas...

[View in documentation](modeling_oneformer.py_docs.md)

### `forward_prediction_heads`

Occurrences: 3

Context: ...utputs_class, outputs_mask, attention_mask = self.forward_prediction_heads(             output, mask_features, attention_mas...

[View in documentation](modeling_oneformer.py_docs.md)

### `from`

Occurrences: 70

Context: ...odel."""  import copy import math import warnings from dataclasses import dataclass from typing import O...

[View in documentation](modeling_oneformer.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...inputs         >>> processor = OneFormerProcessor.from_pretrained("shi-labs/oneformer_ade20k_swin_tiny")         >>...

[View in documentation](modeling_oneformer.py_docs.md)

### `full_like`

Occurrences: 2

Context: ... indices         batch_indices = torch.cat([torch.full_like(src, i) for i, (src, _) in enumerate(indices)])  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... accelerate.utils import reduce  logger = logging.get_logger(__name__)   if is_scipy_available():     from sci...

[View in documentation](modeling_oneformer.py_docs.md)

### `get_loss`

Occurrences: 2

Context: ...loss *= weight          return loss_dict      def get_loss(self, loss_dict: dict[str, Tensor]) -> Tensor:   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `get_loss_dict`

Occurrences: 2

Context: ...ure,         )          self.post_init()      def get_loss_dict(         self,         masks_queries_logits: Tens...

[View in documentation](modeling_oneformer.py_docs.md)

### `get_num_masks`

Occurrences: 2

Context: ...r normalization purposes         num_masks = self.get_num_masks(class_labels, device=class_labels[0].device)     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `get_reference_points`

Occurrences: 2

Context: ...nfig.encoder_layers)])      @staticmethod     def get_reference_points(spatial_shapes, valid_ratios, device):         ""...

[View in documentation](modeling_oneformer.py_docs.md)

### `get_valid_ratio`

Occurrences: 2

Context: ...  self.output_convs = output_convs[::-1]      def get_valid_ratio(self, mask, dtype=torch.float32):         """Get ...

[View in documentation](modeling_oneformer.py_docs.md)

### `grid_height`

Occurrences: 1

Context: ...shape (batch_size, num_points, 2) or (batch_size, grid_height, grid_width,:         2)):             A tensor t...

[View in documentation](modeling_oneformer.py_docs.md)

### `grid_init`

Occurrences: 6

Context: ...() * (2.0 * math.pi / module.n_heads)             grid_init = torch.stack([thetas.cos(), thetas.sin()], -1)  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `grid_sample`

Occurrences: 4

Context: ..._points         sampling_value_l_ = nn.functional.grid_sample(             value_l_, sampling_grid_l_, mode="bi...

[View in documentation](modeling_oneformer.py_docs.md)

### `grid_width`

Occurrences: 1

Context: ...size, num_points, 2) or (batch_size, grid_height, grid_width,:         2)):             A tensor that contains...

[View in documentation](modeling_oneformer.py_docs.md)

### `head_dim`

Occurrences: 10

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         if self.head_dim...

[View in documentation](modeling_oneformer.py_docs.md)

### `height_and_width`

Occurrences: 3

Context: ...he computed loss between each pairs.     """      height_and_width = inputs.shape[1]      criterion = nn.BCEWithLogi...

[View in documentation](modeling_oneformer.py_docs.md)

### `height_grid`

Occurrences: 1

Context: ...ls, num_points) or (batch_size, channels,         height_grid, width_grid):             A tensor that contains ...

[View in documentation](modeling_oneformer.py_docs.md)

### `hidden_dim`

Occurrences: 50

Context: ...ensor, ) -> Tensor:     batch_size, _, num_heads, hidden_dim = value.shape     _, num_queries, num_heads, num_...

[View in documentation](modeling_oneformer.py_docs.md)

### `hidden_size`

Occurrences: 7

Context: ...) of         shape `(batch_size, sequence_length, hidden_size)`. Hidden-states (also called feature maps) of th...

[View in documentation](modeling_oneformer.py_docs.md)

### `hidden_state`

Occurrences: 34

Context: ...f forward(self, input: Tensor) -> Tensor:         hidden_state = input         for layer in self.layers:        ...

[View in documentation](modeling_oneformer.py_docs.md)

### `hidden_states`

Occurrences: 89

Context: ...mbeddings      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_oneformer.py_docs.md)

### `hidden_states_original`

Occurrences: 2

Context: ...  if position_embeddings is not None:             hidden_states_original = hidden_states             hidden_states = self....

[View in documentation](modeling_oneformer.py_docs.md)

### `https`

Occurrences: 3

Context: ...3)      return point_features   # Refactored from https://github.com/SHI-Labs/OneFormer/blob/33ebb56ed34f...

[View in documentation](modeling_oneformer.py_docs.md)

### `image_queries`

Occurrences: 4

Context: ...erived from input text list.         """          image_queries = contrastive_queries_logits.float()          # [...

[View in documentation](modeling_oneformer.py_docs.md)

### `importance_sample_ratio`

Occurrences: 10

Context: ...ts: int,         oversample_ratio: float,         importance_sample_ratio: float,         contrastive_temperature: Optional...

[View in documentation](modeling_oneformer.py_docs.md)

### `in_channels`

Occurrences: 7

Context: ...      input_projections_list = []             for in_channels in transformer_in_channels[::-1]:                ...

[View in documentation](modeling_oneformer.py_docs.md)

### `in_dim`

Occurrences: 4

Context: ...[output_dim]          layers = []         for i, (in_dim, out_dim) in enumerate(zip(in_dims, out_dims)):  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `in_dims`

Occurrences: 2

Context: ...s.         """         super().__init__()         in_dims = [input_dim] + [hidden_dim] * (num_layers - 1)  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `in_features`

Occurrences: 5

Context: ...ansformer module.     """      def __init__(self, in_features: int, config: OneFormerConfig):         super()._...

[View in documentation](modeling_oneformer.py_docs.md)

### `in_proj_bias`

Occurrences: 1

Context: ...mean=0.0, std=std)             init.zeros_(module.in_proj_bias)         elif isinstance(module, (nn.Linear, nn.C...

[View in documentation](modeling_oneformer.py_docs.md)

### `in_proj_weight`

Occurrences: 2

Context: ...ers:                 init.normal_(layer.self_attn.in_proj_weight, std=attn_std)                 init.normal_(layer...

[View in documentation](modeling_oneformer.py_docs.md)

### `index_i`

Occurrences: 3

Context: ... A list of size batch_size, containing tuples of (index_i, index_j) where:                 - index_i is the...

[View in documentation](modeling_oneformer.py_docs.md)

### `index_j`

Occurrences: 3

Context: ...f size batch_size, containing tuples of (index_i, index_j) where:                 - index_i is the indices ...

[View in documentation](modeling_oneformer.py_docs.md)

### `init_std`

Occurrences: 1

Context: ....config.init_xavier_std         std = self.config.init_std         if isinstance(module, OneFormerTransforme...

[View in documentation](modeling_oneformer.py_docs.md)

### `init_xavier_std`

Occurrences: 1

Context: ...ule: nn.Module):         xavier_std = self.config.init_xavier_std         std = self.config.init_std         if isi...

[View in documentation](modeling_oneformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_oneformer.py_docs.md)

### `input`

Occurrences: 11

Context: ...                    and text queries derived from input text list.         """          image_queries = c...

[View in documentation](modeling_oneformer.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ...PredictionHead(nn.Module):     def __init__(self, input_dim: int, hidden_dim: int, output_dim: int, num_layer...

[View in documentation](modeling_oneformer.py_docs.md)

### `input_features`

Occurrences: 3

Context: ...ng_mask2former.sample_point def sample_point(     input_features: torch.Tensor, point_coordinates: torch.Tensor, a...

[View in documentation](modeling_oneformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = "image"      @torch.no_grad()     def _init_wei...

[View in documentation](modeling_oneformer.py_docs.md)

### `input_projection`

Occurrences: 4

Context: ...nput_projections is not None:                 for input_projection in module.input_projections:                     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `input_projections`

Occurrences: 9

Context: ...             )                 )             self.input_projections = nn.ModuleList(input_projections_list)         e...

[View in documentation](modeling_oneformer.py_docs.md)

### `input_projections_list`

Occurrences: 3

Context: ...      if self.num_feature_levels > 1:             input_projections_list = []             for in_channels in transformer_i...

[View in documentation](modeling_oneformer.py_docs.md)

### `inputs_embeds`

Occurrences: 5

Context: ...ce_points      def forward(         self,         inputs_embeds=None,         attention_mask=None,         positi...

[View in documentation](modeling_oneformer.py_docs.md)

### `intermediate_class_predictions`

Occurrences: 5

Context: ...dim=0)          output = queries.clone()          intermediate_class_predictions = []         intermediate_mask_predictions = []  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `intermediate_mask_predictions`

Occurrences: 6

Context: ...      intermediate_class_predictions = []         intermediate_mask_predictions = []          # prediction heads on learnable que...

[View in documentation](modeling_oneformer.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...       hidden_size: Optional[int] = None,         intermediate_size: Optional[int] = None,         output_size: Optio...

[View in documentation](modeling_oneformer.py_docs.md)

### `is_accelerate_available`

Occurrences: 3

Context: ...import (     ModelOutput,     auto_docstring,     is_accelerate_available,     is_scipy_available,     logging,     require...

[View in documentation](modeling_oneformer.py_docs.md)

### `is_cross_attention`

Occurrences: 2

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None         batch_size...

[View in documentation](modeling_oneformer.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,     ): ...

[View in documentation](modeling_oneformer.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ... auto_docstring,     is_accelerate_available,     is_scipy_available,     logging,     requires_backends, ) from ...ut...

[View in documentation](modeling_oneformer.py_docs.md)

### `is_training`

Occurrences: 12

Context: ...bed_dim, eps=config.layer_norm_eps)          self.is_training = config.is_training      def forward(         se...

[View in documentation](modeling_oneformer.py_docs.md)

### `k_proj`

Occurrences: 5

Context: ... self.scaling = self.head_dim**-0.5          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `k_sequence_length`

Occurrences: 3

Context: ...e)}) have different shapes!")         batch_size, k_sequence_length, num_channels = k.shape         q = self.q_proj(q...

[View in documentation](modeling_oneformer.py_docs.md)

### `kernel_size`

Occurrences: 7

Context: ...          nn.Conv2d(in_channels, config.conv_dim, kernel_size=1),                         nn.GroupNorm(32, conf...

[View in documentation](modeling_oneformer.py_docs.md)

### `key_padding_mask`

Occurrences: 9

Context: ...y,             attn_mask=memory_mask,             key_padding_mask=memory_key_padding_mask,         )         output...

[View in documentation](modeling_oneformer.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...ntion:             # cross_attentions             key_states = self._shape(self.k_proj(key_value_states), -1, ...

[View in documentation](modeling_oneformer.py_docs.md)

### `key_value_position_embeddings`

Occurrences: 6

Context: ...ue_states: Optional[torch.Tensor] = None,         key_value_position_embeddings: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_oneformer.py_docs.md)

### `key_value_states`

Occurrences: 10

Context: ...mbeddings: Optional[torch.Tensor] = None,         key_value_states: Optional[torch.Tensor] = None,         key_value...

[View in documentation](modeling_oneformer.py_docs.md)

### `key_value_states_original`

Occurrences: 2

Context: ...alue_position_embeddings is not None:             key_value_states_original = key_value_states             key_value_states =...

[View in documentation](modeling_oneformer.py_docs.md)

### `labels`

Occurrences: 47

Context: ...askformer.dice_loss def dice_loss(inputs: Tensor, labels: Tensor, num_masks: int) -> Tensor:     r"""     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `last`

Occurrences: 12

Context: ... retrieve the matching between the outputs of the last layer and the labels         indices = self.match...

[View in documentation](modeling_oneformer.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...es,)          return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_oneformer.py_docs.md)

### `lateral_conv`

Occurrences: 5

Context: ...ure_channels[: self.num_fpn_levels]):             lateral_conv = nn.Sequential(                 nn.Conv2d(      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `lateral_convs`

Occurrences: 5

Context: ...2(stride) - np.log2(self.common_stride))          lateral_convs = []         output_convs = []          for idx, ...

[View in documentation](modeling_oneformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 45

Context: ...er_norm = nn.LayerNorm(self.embed_dim, eps=config.layer_norm_eps)         self.dropout = config.dropout         se...

[View in documentation](modeling_oneformer.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ...s = encoder_states + (hidden_states,)             layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `level_embed`

Occurrences: 5

Context: ....feature_channels = feature_channels         self.level_embed = nn.Parameter(torch.Tensor(self.num_feature_leve...

[View in documentation](modeling_oneformer.py_docs.md)

### `level_id`

Occurrences: 3

Context: ...ocations - 1     sampling_value_list = []     for level_id, (height, width) in enumerate(value_spatial_shape...

[View in documentation](modeling_oneformer.py_docs.md)

### `level_index`

Occurrences: 3

Context: ...ned tensors for more detail.         """          level_index = index % self.num_feature_levels         attenti...

[View in documentation](modeling_oneformer.py_docs.md)

### `level_start_index`

Occurrences: 16

Context: ...points=None,         spatial_shapes=None,         level_start_index=None,         output_attentions: bool = False,   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `linear_sum_assignment`

Occurrences: 2

Context: ...scipy_available():     from scipy.optimize import linear_sum_assignment   def _get_clones(module, N):     return nn.Modul...

[View in documentation](modeling_oneformer.py_docs.md)

### `ln_final`

Occurrences: 2

Context: ...h.empty(self.context_length, width))         self.ln_final = nn.LayerNorm(width, eps=layer_norm_eps)        ...

[View in documentation](modeling_oneformer.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...s_backends, ) from ...utils.backbone_utils import load_backbone from .configuration_oneformer import OneFormerCon...

[View in documentation](modeling_oneformer.py_docs.md)

### `local_metadata`

Occurrences: 2

Context: ...rom_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msg...

[View in documentation](modeling_oneformer.py_docs.md)

### `logit_scale`

Occurrences: 5

Context: ...rastive_temperature is not None:             self.logit_scale = nn.Parameter(torch.tensor(np.log(1 / contrastiv...

[View in documentation](modeling_oneformer.py_docs.md)

### `logits_per_img`

Occurrences: 3

Context: ...queries, image_queries.t()) * logit_scale         logits_per_img = logits_per_text.t()          loss_img = nn.func...

[View in documentation](modeling_oneformer.py_docs.md)

### `logits_per_text`

Occurrences: 6

Context: ...h.clamp(self.logit_scale.exp(), max=100)          logits_per_text = torch.matmul(text_queries, image_queries.t()) *...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_ce`

Occurrences: 2

Context: ..._transposed = pred_logits.transpose(1, 2)         loss_ce = criterion(pred_logits_transposed, target_classe...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_contrastive`

Occurrences: 8

Context: ...    return padded_tensors, padding_masks      def loss_contrastive(self, contrastive_queries_logits: Tensor, text_qu...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_cross_entropy`

Occurrences: 4

Context: ...or` containing the following key:             - **loss_cross_entropy** -- The loss computed using cross entropy on the...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_dice`

Occurrences: 4

Context: ...predicted and ground truth masks.             - **loss_dice** -- The loss computed using dice loss on the pre...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_dict`

Occurrences: 12

Context: ...x_outputs["class_queries_logits"]                 loss_dict = self.forward(                     masks_queries...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_img`

Occurrences: 2

Context: ...    logits_per_img = logits_per_text.t()          loss_img = nn.functional.cross_entropy(             logits...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_key`

Occurrences: 2

Context: ...ight in self.weight_dict.items():             for loss_key, loss in loss_dict.items():                 if ke...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_labels`

Occurrences: 2

Context: ... loss_contrastive}         return losses      def loss_labels(         self, class_queries_logits: Tensor, clas...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_mask`

Occurrences: 4

Context: ...orch.Tensor` containing two keys:             - **loss_mask** -- The loss computed using sigmoid ce loss on t...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_masks`

Occurrences: 2

Context: ...entropy": loss_ce}         return losses      def loss_masks(         self, masks_queries_logits: Tensor, mask...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_neg`

Occurrences: 2

Context: ...ntropy_loss_pos / height_and_width, labels.T)     loss_neg = torch.matmul(cross_entropy_loss_neg / height_an...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_pos`

Occurrences: 2

Context: ... criterion(inputs, torch.zeros_like(inputs))      loss_pos = torch.matmul(cross_entropy_loss_pos / height_an...

[View in documentation](modeling_oneformer.py_docs.md)

### `loss_text`

Occurrences: 2

Context: ... device=logits_per_text.device)         )         loss_text = nn.functional.cross_entropy(             logits...

[View in documentation](modeling_oneformer.py_docs.md)

### `lvl_pos_embed`

Occurrences: 2

Context: ... pos_embed.flatten(2).transpose(1, 2)             lvl_pos_embed = pos_embed + self.level_embed[level].view(1, 1, ...

[View in documentation](modeling_oneformer.py_docs.md)

### `lvl_pos_embed_flatten`

Occurrences: 6

Context: ...ce_flatten = []         mask_flatten = []         lvl_pos_embed_flatten = []         spatial_shapes = []         for leve...

[View in documentation](modeling_oneformer.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...eFormerConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `mask_dim`

Occurrences: 2

Context: ...(             config.conv_dim,             config.mask_dim,             kernel_size=1,             stride=1,...

[View in documentation](modeling_oneformer.py_docs.md)

### `mask_embed`

Occurrences: 4

Context: ...g.hidden_dim, config.num_labels + 1)         self.mask_embed = OneFormerMLPPredictionHead(             config....

[View in documentation](modeling_oneformer.py_docs.md)

### `mask_features`

Occurrences: 19

Context: ...le Deformable Attenntion based Pixel Decoder.     mask_features (`torch.FloatTensor`):         Tensor of shape `(...

[View in documentation](modeling_oneformer.py_docs.md)

### `mask_flatten`

Occurrences: 6

Context: ...y flattening)         source_flatten = []         mask_flatten = []         lvl_pos_embed_flatten = []         s...

[View in documentation](modeling_oneformer.py_docs.md)

### `mask_labels`

Occurrences: 21

Context: ...self, masks_queries_logits, class_queries_logits, mask_labels, class_labels) -> list[tuple[Tensor]]:         ""...

[View in documentation](modeling_oneformer.py_docs.md)

### `mask_predictions`

Occurrences: 2

Context: ...   ...     outputs = model(**inputs)          >>> mask_predictions = outputs.transformer_decoder_mask_predictions   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `mask_projection`

Occurrences: 2

Context: ...rmerPixelDecoderEncoderOnly(config)          self.mask_projection = nn.Conv2d(             config.conv_dim,        ...

[View in documentation](modeling_oneformer.py_docs.md)

### `mask_weight`

Occurrences: 2

Context: ...=config.dice_weight,             cost_mask=config.mask_weight,             num_points=config.train_num_points, ...

[View in documentation](modeling_oneformer.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...vert the attention_mask             value = value.masked_fill(attention_mask[..., None], float(0))         valu...

[View in documentation](modeling_oneformer.py_docs.md)

### `masks_queries_logits`

Occurrences: 33

Context: ...oints      @torch.no_grad()     def forward(self, masks_queries_logits, class_queries_logits, mask_labels, class_labels)...

[View in documentation](modeling_oneformer.py_docs.md)

### `matched_indices`

Occurrences: 2

Context: ...      # It could be stacked in one tensor         matched_indices = [             (torch.as_tensor(i, dtype=torch.i...

[View in documentation](modeling_oneformer.py_docs.md)

### `math`

Occurrences: 3

Context: ...""PyTorch OneFormer model."""  import copy import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_oneformer.py_docs.md)

### `max_size`

Occurrences: 2

Context: ...      # get the maximum size in the batch         max_size = self._max_by_axis([list(tensor.shape) for tenso...

[View in documentation](modeling_oneformer.py_docs.md)

### `memory_key_padding_mask`

Occurrences: 19

Context: ...    memory_mask: Optional[Tensor] = None,         memory_key_padding_mask: Optional[Tensor] = None,         pos: Optional[T...

[View in documentation](modeling_oneformer.py_docs.md)

### `memory_mask`

Occurrences: 18

Context: ...    self,         output,         memory,         memory_mask: Optional[Tensor] = None,         memory_key_padd...

[View in documentation](modeling_oneformer.py_docs.md)

### `memory_proj`

Occurrences: 2

Context: ...,     ):         super().__init__()          self.memory_proj = nn.Sequential(             nn.LayerNorm(visual_...

[View in documentation](modeling_oneformer.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_b...

[View in documentation](modeling_oneformer.py_docs.md)

### `modeling_deformable_detr`

Occurrences: 3

Context: ...Modified from transformers.models.deformable_detr.modeling_deformable_detr.DeformableDetrFrozenBatchNorm2d with DeformableDe...

[View in documentation](modeling_oneformer.py_docs.md)

### `modeling_detr`

Occurrences: 1

Context: ...     )   # Modified from transformers.models.detr.modeling_detr.DetrAttention with Detr->OneFormer class OneForme...

[View in documentation](modeling_oneformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_oneformer.py_docs.md)

### `modeling_maskformer`

Occurrences: 4

Context: ...()   # Copied from transformers.models.maskformer.modeling_maskformer.dice_loss def dice_loss(inputs: Tensor, labels: T...

[View in documentation](modeling_oneformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modeling_oneformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_oneformer.py_docs.md)

### `multi_scale_deformable_attention`

Occurrences: 2

Context: ...([copy.deepcopy(module) for i in range(N)])   def multi_scale_deformable_attention(     value: Tensor,     value_spatial_shapes: Uni...

[View in documentation](modeling_oneformer.py_docs.md)

### `multi_scale_features`

Occurrences: 19

Context: ...rmerPixelDecoderOutput(ModelOutput):     r"""     multi_scale_features (`tuple(torch.FloatTensor)`):         Tuple of mu...

[View in documentation](modeling_oneformer.py_docs.md)

### `multi_stage_features`

Occurrences: 14

Context: ...index: int,         output: torch.Tensor,         multi_stage_features: list[torch.Tensor],         multi_stage_position...

[View in documentation](modeling_oneformer.py_docs.md)

### `multi_stage_positional_embeddings`

Occurrences: 12

Context: ...multi_stage_features: list[torch.Tensor],         multi_stage_positional_embeddings: list[torch.Tensor],         attention_mask: Opti...

[View in documentation](modeling_oneformer.py_docs.md)

### `multihead_attn`

Occurrences: 6

Context: ...05     ):         super().__init__()         self.multihead_attn = nn.MultiheadAttention(embed_dim, num_heads, dro...

[View in documentation](modeling_oneformer.py_docs.md)

### `n_heads`

Occurrences: 10

Context: ...dim         self.n_levels = n_levels         self.n_heads = num_heads         self.n_points = n_points     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `n_levels`

Occurrences: 11

Context: ...ef __init__(self, embed_dim: int, num_heads: int, n_levels: int, n_points: int):         super().__init__() ...

[View in documentation](modeling_oneformer.py_docs.md)

### `n_points`

Occurrences: 13

Context: ...f, embed_dim: int, num_heads: int, n_levels: int, n_points: int):         super().__init__()         if embe...

[View in documentation](modeling_oneformer.py_docs.md)

### `need_weights`

Occurrences: 1

Context: ...en_states,             hidden_states,             need_weights=False,             key_padding_mask=key_padding_m...

[View in documentation](modeling_oneformer.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...    level_start_index = torch.cat((spatial_shapes.new_zeros((1,)), spatial_shapes.prod(1).cumsum(0)[:-1]))   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `no_grad`

Occurrences: 7

Context: ...         self.num_points = num_points      @torch.no_grad()     def forward(self, masks_queries_logits, cla...

[View in documentation](modeling_oneformer.py_docs.md)

### `no_object`

Occurrences: 1

Context: ... efficiency reasons, the labels don't include the no_object. Because of this, in general, there are more     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `no_object_weight`

Occurrences: 1

Context: ...ict=self.weight_dict,             eos_coef=config.no_object_weight,             num_points=config.train_num_points, ...

[View in documentation](modeling_oneformer.py_docs.md)

### `normalize_before`

Occurrences: 22

Context: ...d_dim, num_heads, dropout=0.0, activation="relu", normalize_before=False, layer_norm_eps=1e-05     ):         super(...

[View in documentation](modeling_oneformer.py_docs.md)

### `not_mask`

Occurrences: 3

Context: ...ape[3]), device=device, dtype=torch.bool)         not_mask = (~mask).to(dtype)         y_embed = not_mask.cu...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ..._dim=self.embed_dim,             num_heads=config.num_attention_heads,             n_levels=3,             n_points=4, ...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_batches_tracked`

Occurrences: 1

Context: ...   ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_batches_tracked_key in state_dict...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_batches_tracked_key`

Occurrences: 3

Context: ..._keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_b...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_boxes`

Occurrences: 5

Context: ...inates for P sampled points.         """          num_boxes = logits.shape[0]         num_points_sampled = in...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_channels`

Occurrences: 17

Context: ... scales [1/8, 1/16, 1/32] and shape `(batch_size, num_channels, height,         width)`from the Multi-Scale Defo...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_classes`

Occurrences: 9

Context: ....Module):     def __init__(         self,         num_classes: int,         matcher: OneFormerHungarianMatcher,...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_cur_levels`

Occurrences: 3

Context: ...ut = []         multi_scale_features = []         num_cur_levels = 0         for i, z in enumerate(y):            ...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_decoder_layers`

Occurrences: 3

Context: ...lf,         d_model=512,         nhead=8,         num_decoder_layers=6,         dim_feedforward=2048,         dropout=...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_feature_levels`

Occurrences: 27

Context: ...    spatial_shapes (`torch.LongTensor` of shape `(num_feature_levels, 2)`):                 Spatial shapes of each fea...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_fpn_levels`

Occurrences: 3

Context: ...in(self.transformer_feature_strides)         self.num_fpn_levels = int(np.log2(stride) - np.log2(self.common_strid...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_heads`

Occurrences: 66

Context: ..._weights: Tensor, ) -> Tensor:     batch_size, _, num_heads, hidden_dim = value.shape     _, num_queries, num...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ...       A tensor` of dim `batch_size, num_queries, num_labels` with the                   classification logits...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_layers`

Occurrences: 11

Context: ...input_dim: int, hidden_dim: int, output_dim: int, num_layers: int = 3):         """         A classic Multi La...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_levels`

Occurrences: 5

Context: ..._dim = value.shape     _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape     val...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_masks`

Occurrences: 19

Context: ...oss def dice_loss(inputs: Tensor, labels: Tensor, num_masks: int) -> Tensor:     r"""     Compute the DICE lo...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_points`

Occurrences: 28

Context: ....shape     _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape     value_list = va...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_points_sampled`

Occurrences: 3

Context: ... """          num_boxes = logits.shape[0]         num_points_sampled = int(num_points * oversample_ratio)          # G...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_pos_feats`

Occurrences: 7

Context: ...sition_embedding = OneFormerSinePositionEmbedding(num_pos_feats=config.conv_dim // 2, normalize=True)         sel...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_processes`

Occurrences: 1

Context: ...asks)                 world_size = PartialState().num_processes          num_masks = torch.clamp(num_masks / worl...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_queries`

Occurrences: 63

Context: ...ze, _, num_heads, hidden_dim = value.shape     _, num_queries, num_heads, num_levels, num_points, _ = sampling_...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_random_points`

Occurrences: 3

Context: ...int(importance_sample_ratio * num_points)         num_random_points = num_points - num_uncertain_points          idx ...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_target_boxes`

Occurrences: 3

Context: ...torch.Tensor`):                 A tensor` of dim `num_target_boxes` (where num_target_boxes is the number           ...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_targets`

Occurrences: 1

Context: ...   len(index_i) = len(index_j) = min(num_queries, num_targets).         """         indices: list[tuple[np.arra...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_text`

Occurrences: 5

Context: ...t be 2 or 3")         squeeze_dim = False         num_text = 1         if text.ndim == 3:             num_te...

[View in documentation](modeling_oneformer.py_docs.md)

### `num_uncertain_points`

Occurrences: 4

Context: ...ies = uncertainty_function(point_logits)          num_uncertain_points = int(importance_sample_ratio * num_points)      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import Tensor, nn  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `object_queries`

Occurrences: 10

Context: ...ormerDecoderOutput(BaseModelOutput):     r"""     object_queries (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_oneformer.py_docs.md)

### `offset_normalizer`

Occurrences: 2

Context: ...  if reference_points.shape[-1] == 2:             offset_normalizer = torch.stack([spatial_shapes[..., 1], spatial_sh...

[View in documentation](modeling_oneformer.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ... cross_entropy_loss_pos = criterion(inputs, torch.ones_like(inputs))     cross_entropy_loss_neg = criterion(i...

[View in documentation](modeling_oneformer.py_docs.md)

### `original`

Occurrences: 2

Context: ...    return self.layers(input)   # refactored from original implementation class OneFormerTransformerDecoderL...

[View in documentation](modeling_oneformer.py_docs.md)

### `out_dim`

Occurrences: 4

Context: ...dim]          layers = []         for i, (in_dim, out_dim) in enumerate(zip(in_dims, out_dims)):           ...

[View in documentation](modeling_oneformer.py_docs.md)

### `out_dims`

Occurrences: 2

Context: ...ut_dim] + [hidden_dim] * (num_layers - 1)         out_dims = [hidden_dim] * (num_layers - 1) + [output_dim] ...

[View in documentation](modeling_oneformer.py_docs.md)

### `out_proj`

Occurrences: 5

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `output_attentions`

Occurrences: 56

Context: ...ntions weights from pixel decoder. Returned when `output_attentions=True` is passed         or when `config.output_at...

[View in documentation](modeling_oneformer.py_docs.md)

### `output_auxiliary_logits`

Occurrences: 7

Context: ...     pixel_mask: Optional[Tensor] = None,         output_auxiliary_logits: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_oneformer.py_docs.md)

### `output_conv`

Occurrences: 5

Context: ...m(32, config.conv_dim),             )             output_conv = nn.Sequential(                 nn.Conv2d(      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `output_convs`

Occurrences: 5

Context: ...mmon_stride))          lateral_convs = []         output_convs = []          for idx, in_channels in enumerate(s...

[View in documentation](modeling_oneformer.py_docs.md)

### `output_dim`

Occurrences: 3

Context: ...f __init__(self, input_dim: int, hidden_dim: int, output_dim: int, num_layers: int = 3):         """         A...

[View in documentation](modeling_oneformer.py_docs.md)

### `output_hidden_states`

Occurrences: 45

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_oneformer.py_docs.md)

### `output_key_padding_mask`

Occurrences: 16

Context: ...    output_mask: Optional[Tensor] = None,         output_key_padding_mask: Optional[Tensor] = None,         query_pos: Opti...

[View in documentation](modeling_oneformer.py_docs.md)

### `output_mask`

Occurrences: 18

Context: ...rward_post(         self,         output,         output_mask: Optional[Tensor] = None,         output_key_padd...

[View in documentation](modeling_oneformer.py_docs.md)

### `output_proj`

Occurrences: 4

Context: ...oj = nn.Linear(embed_dim, embed_dim)         self.output_proj = nn.Linear(embed_dim, embed_dim)      def with_p...

[View in documentation](modeling_oneformer.py_docs.md)

### `output_size`

Occurrences: 2

Context: ... intermediate_size: Optional[int] = None,         output_size: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_oneformer.py_docs.md)

### `outputs_class`

Occurrences: 8

Context: ...diction heads on learnable query features         outputs_class, outputs_mask, attention_mask = self.forward_pred...

[View in documentation](modeling_oneformer.py_docs.md)

### `outputs_mask`

Occurrences: 7

Context: ...n learnable query features         outputs_class, outputs_mask, attention_mask = self.forward_prediction_heads( ...

[View in documentation](modeling_oneformer.py_docs.md)

### `outputs_seg_masks`

Occurrences: 2

Context: ...    def _get_aux_predictions(self, outputs_class, outputs_seg_masks):         aux_list = [             {"class_querie...

[View in documentation](modeling_oneformer.py_docs.md)

### `oversample_ratio`

Occurrences: 10

Context: ...eos_coef: float,         num_points: int,         oversample_ratio: float,         importance_sample_ratio: float,  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `padded_tensor`

Occurrences: 2

Context: ...o the size of the biggest one         for tensor, padded_tensor, padding_mask in zip(tensors, padded_tensors, pad...

[View in documentation](modeling_oneformer.py_docs.md)

### `padded_tensors`

Occurrences: 3

Context: ....dtype         device = tensors[0].device         padded_tensors = torch.zeros(batch_shape, dtype=dtype, device=de...

[View in documentation](modeling_oneformer.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_oneformer.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...he biggest one         for tensor, padded_tensor, padding_mask in zip(tensors, padded_tensors, padding_masks):  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `padding_masks`

Occurrences: 3

Context: ...(batch_shape, dtype=dtype, device=device)         padding_masks = torch.ones((b, h, w), dtype=torch.bool, device=...

[View in documentation](modeling_oneformer.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...     value_l_, sampling_grid_l_, mode="bilinear", padding_mode="zeros", align_corners=False         )         sa...

[View in documentation](modeling_oneformer.py_docs.md)

### `pair_wise_dice_loss`

Occurrences: 3

Context: ...ransformers.models.maskformer.modeling_maskformer.pair_wise_dice_loss def pair_wise_dice_loss(inputs: Tensor, labels: T...

[View in documentation](modeling_oneformer.py_docs.md)

### `pair_wise_sigmoid_cross_entropy_loss`

Occurrences: 3

Context: ...nsformers.models.mask2former.modeling_mask2former.pair_wise_sigmoid_cross_entropy_loss def pair_wise_sigmoid_cross_entropy_loss(inputs: ...

[View in documentation](modeling_oneformer.py_docs.md)

### `pixel`

Occurrences: 11

Context: ...o_docstring(     custom_intro="""     OneFormer's pixel decoder module output, practically a Multi-Scale ...

[View in documentation](modeling_oneformer.py_docs.md)

### `pixel_decoder_hidden_states`

Occurrences: 9

Context: ...er         model at the output of each stage.     pixel_decoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_oneformer.py_docs.md)

### `pixel_level_module`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.pixel_level_module = OneFormerPixelLevelModule(config)         self....

[View in documentation](modeling_oneformer.py_docs.md)

### `pixel_level_module_output`

Occurrences: 6

Context: ...ght, width), device=pixel_values.device)          pixel_level_module_output = self.pixel_level_module(pixel_values, output_hi...

[View in documentation](modeling_oneformer.py_docs.md)

### `pixel_mask`

Occurrences: 6

Context: ...    text_inputs: Optional[Tensor] = None,         pixel_mask: Optional[Tensor] = None,         output_hidden_s...

[View in documentation](modeling_oneformer.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...els=self.encoder.channels)      def forward(self, pixel_values: Tensor, output_hidden_states: bool = False) -> O...

[View in documentation](modeling_oneformer.py_docs.md)

### `point_coordinates`

Occurrences: 17

Context: ...f sample_point(     input_features: torch.Tensor, point_coordinates: torch.Tensor, add_dim=False, **kwargs ) -> torch...

[View in documentation](modeling_oneformer.py_docs.md)

### `point_coords`

Occurrences: 7

Context: ...set of points for efficient matching!             point_coords = torch.rand(1, self.num_points, 2, device=pred_m...

[View in documentation](modeling_oneformer.py_docs.md)

### `point_features`

Occurrences: 5

Context: ...ep track of added dimension      Returns:         point_features (`torch.Tensor` of shape (batch_size, channels, n...

[View in documentation](modeling_oneformer.py_docs.md)

### `point_labels`

Occurrences: 3

Context: ...            # get ground-truth labels             point_labels = sample_point(target_masks, point_coords, align_...

[View in documentation](modeling_oneformer.py_docs.md)

### `point_logits`

Occurrences: 5

Context: ..._coords, align_corners=False).squeeze(1)          point_logits = sample_point(pred_masks, point_coords, align_co...

[View in documentation](modeling_oneformer.py_docs.md)

### `point_uncertainties`

Occurrences: 2

Context: ...e sampled prediction values of the points         point_uncertainties = uncertainty_function(point_logits)          num...

[View in documentation](modeling_oneformer.py_docs.md)

### `pos_embed`

Occurrences: 8

Context: ...ial_shapes = []         for level, (source, mask, pos_embed) in enumerate(zip(sources, masks, position_embedd...

[View in documentation](modeling_oneformer.py_docs.md)

### `pos_x`

Occurrences: 5

Context: ...ding_mode="floor") / self.num_pos_feats)          pos_x = x_embed[:, :, :, None] / dim_t         pos_y = ...

[View in documentation](modeling_oneformer.py_docs.md)

### `pos_y`

Occurrences: 5

Context: ...   pos_x = x_embed[:, :, :, None] / dim_t         pos_y = y_embed[:, :, :, None] / dim_t         pos_x = ...

[View in documentation](modeling_oneformer.py_docs.md)

### `position_embedder`

Occurrences: 3

Context: ...         self.num_feature_levels = 3         self.position_embedder = OneFormerSinePositionEmbedding(num_pos_feats=hi...

[View in documentation](modeling_oneformer.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...nfig          #  positional encoding         self.position_embedding = OneFormerSinePositionEmbedding(num_pos_feats=co...

[View in documentation](modeling_oneformer.py_docs.md)

### `position_embeddings`

Occurrences: 26

Context: ...   def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: Optional[Tensor]):         return tensor if posi...

[View in documentation](modeling_oneformer.py_docs.md)

### `position_embeddings_list`

Occurrences: 3

Context: ...del (256 by default)         sources = []         position_embeddings_list = []         for level, source in enumerate(featu...

[View in documentation](modeling_oneformer.py_docs.md)

### `positional_embedding`

Occurrences: 3

Context: ..._norm_eps=layer_norm_eps,         )          self.positional_embedding = nn.Parameter(torch.empty(self.context_length, w...

[View in documentation](modeling_oneformer.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...            self.text_mapper = None          self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_oneformer.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 2

Context: ..._segmentation`] or     [`~OneFormerImageProcessor.post_process_instance_segmentation`] or     [`~OneFormerImageProcessor.post_process_...

[View in documentation](modeling_oneformer.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 2

Context: ..._segmentation`] or     [`~OneFormerImageProcessor.post_process_panoptic_segmentation`] depending on the task. Please, see     [`~OneFo...

[View in documentation](modeling_oneformer.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ... be directly passed to [`~OneFormerImageProcessor.post_process_semantic_segmentation`] or     [`~OneFormerImageProcessor.post_process_...

[View in documentation](modeling_oneformer.py_docs.md)

### `pre_norm`

Occurrences: 4

Context: ... dropout=0.0,             normalize_before=config.pre_norm,             layer_norm_eps=config.layer_norm_eps...

[View in documentation](modeling_oneformer.py_docs.md)

### `pred_logits`

Occurrences: 5

Context: ...cted and ground truth labels.         """         pred_logits = class_queries_logits         batch_size, num_qu...

[View in documentation](modeling_oneformer.py_docs.md)

### `pred_logits_transposed`

Occurrences: 2

Context: ... -> (batch_size, num_labels, num_queries)         pred_logits_transposed = pred_logits.transpose(1, 2)         loss_ce = c...

[View in documentation](modeling_oneformer.py_docs.md)

### `pred_mask`

Occurrences: 12

Context: ...terate through batch size         for pred_probs, pred_mask, target_mask, labels in zip(preds_probs, preds_ma...

[View in documentation](modeling_oneformer.py_docs.md)

### `pred_masks`

Occurrences: 6

Context: ...(batch_size * num_queries, height, width)         pred_masks = masks_queries_logits[src_idx]         # shape (...

[View in documentation](modeling_oneformer.py_docs.md)

### `pred_probs`

Occurrences: 4

Context: ...         # iterate through batch size         for pred_probs, pred_mask, target_mask, labels in zip(preds_prob...

[View in documentation](modeling_oneformer.py_docs.md)

### `predicted_instance_map`

Occurrences: 2

Context: ...processor for instance postprocessing         >>> predicted_instance_map = processor.post_process_instance_segmentation(  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `predicted_panoptic_map`

Occurrences: 2

Context: ...processor for panoptic postprocessing         >>> predicted_panoptic_map = processor.post_process_panoptic_segmentation(  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `predicted_semantic_map`

Occurrences: 2

Context: ...processor for semantic postprocessing         >>> predicted_semantic_map = processor.post_process_semantic_segmentation(  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `prediction_class`

Occurrences: 4

Context: ...s from last layer of the transformer decoder.     prediction_class (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_oneformer.py_docs.md)

### `prediction_masks`

Occurrences: 4

Context: ...ries representation for the contrastive loss.     prediction_masks (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_oneformer.py_docs.md)

### `predictions`

Occurrences: 23

Context: ...computes an assignment between the labels and the predictions of the network.          For efficiency reasons, ...

[View in documentation](modeling_oneformer.py_docs.md)

### `predictions_indices`

Occurrences: 2

Context: ...) for i, (src, _) in enumerate(indices)])         predictions_indices = torch.cat([src for (src, _) in indices])       ...

[View in documentation](modeling_oneformer.py_docs.md)

### `preds_masks`

Occurrences: 2

Context: ..._queries = class_queries_logits.shape[1]          preds_masks = masks_queries_logits         preds_probs = clas...

[View in documentation](modeling_oneformer.py_docs.md)

### `preds_probs`

Occurrences: 2

Context: ...       preds_masks = masks_queries_logits         preds_probs = class_queries_logits         # iterate through ...

[View in documentation](modeling_oneformer.py_docs.md)

### `proj_drop`

Occurrences: 6

Context: ...=8, qkv_bias=False, qk_scale=None, attn_drop=0.0, proj_drop=0.0):         super().__init__()         self.num...

[View in documentation](modeling_oneformer.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...hidden_states_original), -1, batch_size)          proj_shape = (batch_size * self.num_heads, -1, self.head_dim...

[View in documentation](modeling_oneformer.py_docs.md)

### `proj_std`

Occurrences: 3

Context: ...ce(module, OneFormerTextTransformer):             proj_std = (module.width**-0.5) * ((2 * module.num_layers)...

[View in documentation](modeling_oneformer.py_docs.md)

### `prompt_ctx`

Occurrences: 4

Context: ...f config.text_encoder_n_ctx > 0:             self.prompt_ctx = nn.Embedding(                 config.text_encod...

[View in documentation](modeling_oneformer.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import compile_compatible_method_lru_cache from ....

[View in documentation](modeling_oneformer.py_docs.md)

### `q_proj`

Occurrences: 4

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `q_sequence_length`

Occurrences: 3

Context: ...  def forward(self, q, k, v):         batch_size, q_sequence_length, num_channels = q.shape         if not k.shape ==...

[View in documentation](modeling_oneformer.py_docs.md)

### `qk_scale`

Occurrences: 2

Context: ... __init__(self, dim, num_heads=8, qkv_bias=False, qk_scale=None, attn_drop=0.0, proj_drop=0.0):         supe...

[View in documentation](modeling_oneformer.py_docs.md)

### `qkv_bias`

Occurrences: 4

Context: ...Module):     def __init__(self, dim, num_heads=8, qkv_bias=False, qk_scale=None, attn_drop=0.0, proj_drop=0....

[View in documentation](modeling_oneformer.py_docs.md)

### `queries_embedder`

Occurrences: 3

Context: ...ats=hidden_dim // 2, normalize=True)         self.queries_embedder = nn.Embedding(config.num_queries, hidden_dim)   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `query_dec_layers`

Occurrences: 1

Context: ...eedforward,             num_decoder_layers=config.query_dec_layers,             normalize_before=config.pre_norm,   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `query_embed`

Occurrences: 6

Context: ...f.nhead = nhead      def forward(self, src, mask, query_embed, pos_embed, task_token=None):         batch_size ...

[View in documentation](modeling_oneformer.py_docs.md)

### `query_embedder`

Occurrences: 3

Context: ...ures=None,         query_embeddings=None,         query_embedder=None,         size_list=None,         output_atte...

[View in documentation](modeling_oneformer.py_docs.md)

### `query_embeddings`

Occurrences: 10

Context: ...tion_mask: Optional[torch.Tensor] = None,         query_embeddings: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_oneformer.py_docs.md)

### `query_features`

Occurrences: 5

Context: ...eddings=None,         mask_features=None,         query_features=None,         query_embeddings=None,         quer...

[View in documentation](modeling_oneformer.py_docs.md)

### `query_input_projection`

Occurrences: 4

Context: ...nfig.decoder_layers - 1)]         )          self.query_input_projection = nn.Conv2d(in_channels, config.hidden_dim, kerne...

[View in documentation](modeling_oneformer.py_docs.md)

### `query_pos`

Occurrences: 29

Context: ...ey_padding_mask: Optional[Tensor] = None,         query_pos: Optional[Tensor] = None,     ):         output2,...

[View in documentation](modeling_oneformer.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...ion_embeddings)          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `query_transformer`

Occurrences: 2

Context: ...ry_loss = config.use_auxiliary_loss          self.query_transformer = OneFormerTransformerDecoderQueryTransformer(   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...).__init__()         self.activation_fn = ACT2FN["quick_gelu"]         self.fc1 = nn.Linear(hidden_size, inter...

[View in documentation](modeling_oneformer.py_docs.md)

### `reduce`

Occurrences: 3

Context: ...ort PartialState     from accelerate.utils import reduce  logger = logging.get_logger(__name__)   if is_sc...

[View in documentation](modeling_oneformer.py_docs.md)

### `ref_x`

Occurrences: 4

Context: ... in enumerate(spatial_shapes):             ref_y, ref_x = torch.meshgrid(                 torch.linspace(...

[View in documentation](modeling_oneformer.py_docs.md)

### `ref_y`

Occurrences: 4

Context: ... width) in enumerate(spatial_shapes):             ref_y, ref_x = torch.meshgrid(                 torch.li...

[View in documentation](modeling_oneformer.py_docs.md)

### `reference_points`

Occurrences: 22

Context: ...mbeddings: Optional[torch.Tensor] = None,         reference_points=None,         spatial_shapes=None,         level_...

[View in documentation](modeling_oneformer.py_docs.md)

### `reference_points_list`

Occurrences: 3

Context: ...ries, num_feature_levels, 2)`         """         reference_points_list = []         for lvl, (height, width) in enumerat...

[View in documentation](modeling_oneformer.py_docs.md)

### `register_buffer`

Occurrences: 5

Context: ...    empty_weight[-1] = self.eos_coef         self.register_buffer("empty_weight", empty_weight)          # pointwis...

[View in documentation](modeling_oneformer.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import OneFormerPro...

[View in documentation](modeling_oneformer.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ailable,     is_scipy_available,     logging,     requires_backends, ) from ...utils.backbone_utils import load_backb...

[View in documentation](modeling_oneformer.py_docs.md)

### `return_dict`

Occurrences: 19

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_oneformer.py_docs.md)

### `return_intermediate`

Occurrences: 7

Context: ...nit__(self, decoder_layer, num_layers, norm=None, return_intermediate=False):         super().__init__()         self.l...

[View in documentation](modeling_oneformer.py_docs.md)

### `return_intermediate_dec`

Occurrences: 3

Context: ...n="relu",         normalize_before=False,         return_intermediate_dec=False,         layer_norm_eps=1e-05,     ):      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...      >>> inputs = processor(image, ["semantic"], return_tensors="pt")          >>> with torch.no_grad():         ...

[View in documentation](modeling_oneformer.py_docs.md)

### `returns`

Occurrences: 4

Context: ...ion that takes logit predictions for P points and returns their uncertainties.             num_points (`int...

[View in documentation](modeling_oneformer.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ..._t = self.temperature ** (2 * torch.div(dim_t, 2, rounding_mode="floor") / self.num_pos_feats)          pos_x = x...

[View in documentation](modeling_oneformer.py_docs.md)

### `running_mean`

Occurrences: 4

Context: ...s", torch.zeros(n))         self.register_buffer("running_mean", torch.zeros(n))         self.register_buffer("r...

[View in documentation](modeling_oneformer.py_docs.md)

### `running_var`

Occurrences: 4

Context: ...n", torch.zeros(n))         self.register_buffer("running_var", torch.ones(n))      def _load_from_state_dict( ...

[View in documentation](modeling_oneformer.py_docs.md)

### `sample_point`

Occurrences: 7

Context: ...nsformers.models.mask2former.modeling_mask2former.sample_point def sample_point(     input_features: torch.Tenso...

[View in documentation](modeling_oneformer.py_docs.md)

### `sample_points_using_uncertainty`

Occurrences: 3

Context: ...mple point_coords             point_coords = self.sample_points_using_uncertainty(                 pred_masks,                 self...

[View in documentation](modeling_oneformer.py_docs.md)

### `sampling_grid_l_`

Occurrences: 2

Context: ...ize*num_heads, num_queries, num_points, 2         sampling_grid_l_ = sampling_grids[:, :, :, level_id].transpose(1, ...

[View in documentation](modeling_oneformer.py_docs.md)

### `sampling_grids`

Occurrences: 2

Context: ...eight, width in value_spatial_shapes], dim=1)     sampling_grids = 2 * sampling_locations - 1     sampling_value_l...

[View in documentation](modeling_oneformer.py_docs.md)

### `sampling_locations`

Occurrences: 6

Context: ...e_spatial_shapes: Union[Tensor, list[tuple]],     sampling_locations: Tensor,     attention_weights: Tensor, ) -> Tens...

[View in documentation](modeling_oneformer.py_docs.md)

### `sampling_offsets`

Occurrences: 7

Context: ...ds         self.n_points = n_points          self.sampling_offsets = nn.Linear(embed_dim, num_heads * n_levels * n_p...

[View in documentation](modeling_oneformer.py_docs.md)

### `sampling_value_l_`

Occurrences: 2

Context: ...eads, hidden_dim, num_queries, num_points         sampling_value_l_ = nn.functional.grid_sample(             value_l_...

[View in documentation](modeling_oneformer.py_docs.md)

### `sampling_value_list`

Occurrences: 3

Context: ...  sampling_grids = 2 * sampling_locations - 1     sampling_value_list = []     for level_id, (height, width) in enumera...

[View in documentation](modeling_oneformer.py_docs.md)

### `scipy.optimize`

Occurrences: 1

Context: ...ger(__name__)   if is_scipy_available():     from scipy.optimize import linear_sum_assignment   def _get_clones(mo...

[View in documentation](modeling_oneformer.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...nal), -1, batch_size)         else:             # self_attention             key_states = self._shape(self.k_proj(...

[View in documentation](modeling_oneformer.py_docs.md)

### `self_attn`

Occurrences: 16

Context: ...    self.embed_dim = config.conv_dim         self.self_attn = OneFormerPixelDecoderEncoderMultiscaleDeformabl...

[View in documentation](modeling_oneformer.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...,             n_points=4,         )          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_oneformer.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...      )          # Self Attention         output, self_attn_weights = self.self_attn(             output,            ...

[View in documentation](modeling_oneformer.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_size: int):         return tensor.vie...

[View in documentation](modeling_oneformer.py_docs.md)

### `sequence_length`

Occurrences: 20

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Attentions weights fr...

[View in documentation](modeling_oneformer.py_docs.md)

### `sigmoid_cross_entropy_loss`

Occurrences: 4

Context: ...nsformers.models.mask2former.modeling_mask2former.sigmoid_cross_entropy_loss def sigmoid_cross_entropy_loss(inputs: torch.Tens...

[View in documentation](modeling_oneformer.py_docs.md)

### `size_list`

Occurrences: 7

Context: ...ddings=None,         query_embedder=None,         size_list=None,         output_attentions=None,     ):     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `source_flatten`

Occurrences: 8

Context: ... # Prepare encoder inputs (by flattening)         source_flatten = []         mask_flatten = []         lvl_pos_em...

[View in documentation](modeling_oneformer.py_docs.md)

### `source_len`

Occurrences: 7

Context: ..._states = value_states.view(*proj_shape)          source_len = key_states.size(1)          attn_weights = torc...

[View in documentation](modeling_oneformer.py_docs.md)

### `spatial_shape`

Occurrences: 2

Context: ...hannels, height, width = source.shape             spatial_shape = (height, width)             spatial_shapes.appe...

[View in documentation](modeling_oneformer.py_docs.md)

### `spatial_shapes`

Occurrences: 29

Context: ...r] = None,         reference_points=None,         spatial_shapes=None,         level_start_index=None,         out...

[View in documentation](modeling_oneformer.py_docs.md)

### `split_size_or_sections`

Occurrences: 4

Context: ...ast_hidden_state         bs = y.shape[0]          split_size_or_sections = [None] * self.num_feature_levels         for i ...

[View in documentation](modeling_oneformer.py_docs.md)

### `squeeze_dim`

Occurrences: 3

Context: ...er of dimensions in text must be 2 or 3")         squeeze_dim = False         num_text = 1         if text.ndim...

[View in documentation](modeling_oneformer.py_docs.md)

### `src_idx`

Occurrences: 2

Context: ...nd truth               masks.         """         src_idx = self._get_predictions_permutation_indices(indic...

[View in documentation](modeling_oneformer.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, un...

[View in documentation](modeling_oneformer.py_docs.md)

### `target_classes`

Occurrences: 3

Context: ...      # shape = (batch_size, num_queries)         target_classes = torch.full(             (batch_size, num_querie...

[View in documentation](modeling_oneformer.py_docs.md)

### `target_classes_o`

Occurrences: 2

Context: ...      # shape = (batch_size, num_queries)         target_classes_o = torch.cat([target[j] for target, (_, j) in zip(...

[View in documentation](modeling_oneformer.py_docs.md)

### `target_indices`

Occurrences: 2

Context: ...) for i, (_, tgt) in enumerate(indices)])         target_indices = torch.cat([tgt for (_, tgt) in indices])       ...

[View in documentation](modeling_oneformer.py_docs.md)

### `target_len`

Occurrences: 12

Context: ... key_value_states is not None         batch_size, target_len, embed_dim = hidden_states.size()          # add ...

[View in documentation](modeling_oneformer.py_docs.md)

### `target_mask`

Occurrences: 10

Context: ...ugh batch size         for pred_probs, pred_mask, target_mask, labels in zip(preds_probs, preds_masks, mask_lab...

[View in documentation](modeling_oneformer.py_docs.md)

### `target_masks`

Occurrences: 7

Context: ...we have to add one dim to use interpolate         target_masks, _ = self._pad_images_to_max_in_batch(mask_labels...

[View in documentation](modeling_oneformer.py_docs.md)

### `target_sizes`

Occurrences: 3

Context: ...s_semantic_segmentation(         ...     outputs, target_sizes=[(image.height, image.width)]         ... )[0]   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `task_encoder`

Occurrences: 2

Context: ...ures=config.conv_dim, config=config)         self.task_encoder = OneFormerTaskModel(config)         self.is_trai...

[View in documentation](modeling_oneformer.py_docs.md)

### `task_inputs`

Occurrences: 9

Context: ...edModel):     main_input_name = ["pixel_values", "task_inputs"]      def __init__(self, config: OneFormerConfig...

[View in documentation](modeling_oneformer.py_docs.md)

### `task_mlp`

Occurrences: 2

Context: ...rConfig):         super().__init__()         self.task_mlp = OneFormerMLPPredictionHead(             config....

[View in documentation](modeling_oneformer.py_docs.md)

### `task_seq_len`

Occurrences: 1

Context: ... = OneFormerMLPPredictionHead(             config.task_seq_len,             config.hidden_dim,             confi...

[View in documentation](modeling_oneformer.py_docs.md)

### `task_token`

Occurrences: 22

Context: ...calculating contrastive loss during training.     task_token (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_oneformer.py_docs.md)

### `task_tokens`

Occurrences: 2

Context: ... forward(self, inputs: Tensor) -> Tensor:         task_tokens = self.task_mlp(inputs)         return task_token...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_encoder`

Occurrences: 2

Context: ...rConfig):         super().__init__()         self.text_encoder = OneFormerTextEncoder(             context_lengt...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_encoder_context_length`

Occurrences: 1

Context: ...merTextEncoder(             context_length=config.text_encoder_context_length,             width=config.text_encoder_width,    ...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_encoder_n_ctx`

Occurrences: 2

Context: ..._encoder_proj_layers,         )         if config.text_encoder_n_ctx > 0:             self.prompt_ctx = nn.Embedding( ...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_encoder_num_layers`

Occurrences: 1

Context: ...fig.text_encoder_width,             layers=config.text_encoder_num_layers,             vocab_size=config.text_encoder_vocab...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_encoder_proj_layers`

Occurrences: 1

Context: ...            config.hidden_dim,             config.text_encoder_proj_layers,         )         if config.text_encoder_n_ctx >...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_encoder_vocab_size`

Occurrences: 1

Context: ...encoder_num_layers,             vocab_size=config.text_encoder_vocab_size,             layer_norm_eps=config.layer_norm_eps...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_encoder_width`

Occurrences: 3

Context: ..._encoder_context_length,             width=config.text_encoder_width,             layers=config.text_encoder_num_layer...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_inputs`

Occurrences: 7

Context: ...ues: Tensor,         task_inputs: Tensor,         text_inputs: Optional[Tensor] = None,         pixel_mask: Opt...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_mapper`

Occurrences: 3

Context: ...ng          if self.is_training:             self.text_mapper = OneFormerTextMapper(config)         else:      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_proj`

Occurrences: 2

Context: ...dth, eps=layer_norm_eps),         )          self.text_proj = nn.Sequential(             nn.LayerNorm(visual_...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_projector`

Occurrences: 2

Context: ...ps=config.layer_norm_eps,         )          self.text_projector = OneFormerMLPPredictionHead(             config....

[View in documentation](modeling_oneformer.py_docs.md)

### `text_queries`

Occurrences: 33

Context: ...rastive(self, contrastive_queries_logits: Tensor, text_queries: Tensor):         """Compute the query-text contr...

[View in documentation](modeling_oneformer.py_docs.md)

### `text_queries_ctx`

Occurrences: 2

Context: ...  if self.prompt_ctx is not None:                 text_queries_ctx = self.prompt_ctx.weight.unsqueeze(0).repeat(text...

[View in documentation](modeling_oneformer.py_docs.md)

### `tgt_idx`

Occurrences: 2

Context: ..._predictions_permutation_indices(indices)         tgt_idx = self._get_targets_permutation_indices(indices) ...

[View in documentation](modeling_oneformer.py_docs.md)

### `the_list`

Occurrences: 3

Context: ...astive_temperature)))      def _max_by_axis(self, the_list: list[list[int]]) -> list[int]:         maxes = t...

[View in documentation](modeling_oneformer.py_docs.md)

### `token_embedding`

Occurrences: 3

Context: ...LayerNorm(width, eps=layer_norm_eps)         self.token_embedding = nn.Embedding(vocab_size, width)      def build_...

[View in documentation](modeling_oneformer.py_docs.md)

### `torch`

Occurrences: 308

Context: ...import Optional, Union  import numpy as np import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_oneformer.py_docs.md)

### `torchvision.misc.ops`

Occurrences: 1

Context: ...affine parameters are fixed.      Copy-paste from torchvision.misc.ops with added eps before rqsrt, without which any ot...

[View in documentation](modeling_oneformer.py_docs.md)

### `train_num_points`

Occurrences: 2

Context: ...config.mask_weight,             num_points=config.train_num_points,         )          self.weight_dict: dict[str, f...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer`

Occurrences: 22

Context: ...:         Mask predictions from last layer of the transformer decoder.     prediction_class (`torch.FloatTensor...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_decoder_auxiliary_predictions`

Occurrences: 6

Context: ...om the last layer in the transformer decoder.     transformer_decoder_auxiliary_predictions (Tuple of Dict of `str, torch.FloatTensor`, *opti...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_decoder_class_predictions`

Occurrences: 7

Context: ...om the last layer in the transformer decoder.     transformer_decoder_class_predictions (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_decoder_contrastive_queries`

Occurrences: 6

Context: ...om the last layer in the transformer decoder.     transformer_decoder_contrastive_queries (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_decoder_hidden_states`

Occurrences: 8

Context: ...   decoder model at the output of each stage.     transformer_decoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_decoder_mask_predictions`

Occurrences: 7

Context: ...rastive queries from the transformer decoder.     transformer_decoder_mask_predictions (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_decoder_object_queries`

Occurrences: 5

Context: ...nsformer decoder at the output of each stage.     transformer_decoder_object_queries (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_feature_strides`

Occurrences: 2

Context: ...channels[-self.num_feature_levels :]         self.transformer_feature_strides = config.strides[-self.num_feature_levels :]     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_heads`

Occurrences: 2

Context: ...     self,         transformer_width=256,         transformer_heads=4,         transformer_layers=6,         visual_d...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_in_channels`

Occurrences: 3

Context: ...True)         self.num_feature_levels = 3         transformer_in_channels = feature_channels[-self.num_feature_levels :]   ...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_layers`

Occurrences: 2

Context: ...r_width=256,         transformer_heads=4,         transformer_layers=6,         visual_dim=1024,         dropout=0.1, ...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_module`

Occurrences: 2

Context: ... = OneFormerPixelLevelModule(config)         self.transformer_module = OneFormerTransformerModule(in_features=config.c...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_module_output`

Occurrences: 8

Context: ...   else:             text_queries = None          transformer_module_output = self.transformer_module(             multi_scal...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformer_width`

Occurrences: 7

Context: ....Module):     def __init__(         self,         transformer_width=256,         transformer_heads=4,         transfo...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers`

Occurrences: 18

Context: ...tput.transpose(1, 2).contiguous()   # Copied from transformers.models.maskformer.modeling_maskformer.dice_loss d...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.deformable_detr.modeling_deformable_detr.DeformableDetrFrozenBatchNorm2d`

Occurrences: 1

Context: ...ple[torch.FloatTensor]]] = None   # Modified from transformers.models.deformable_detr.modeling_deformable_detr.DeformableDetrFrozenBatchNorm2d with DeformableDetr->OneFormerPixelDecoder class ...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention`

Occurrences: 1

Context: ...        return x * scale + bias   # Modified from transformers.models.detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention with DeformableDetr->OneFormerPixelDecoderEncoder...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrAttention`

Occurrences: 1

Context: ...output.mask_features,         )   # Modified from transformers.models.detr.modeling_detr.DetrAttention with Detr->OneFormer class OneFormerAttention(nn....

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.mask2former.modeling_mask2former.Mask2FormerLoss.calculate_uncertainty`

Occurrences: 1

Context: ...et_masks         return losses      # Copied from transformers.models.mask2former.modeling_mask2former.Mask2FormerLoss.calculate_uncertainty     def calculate_uncertainty(self, logits: torch...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.mask2former.modeling_mask2former.Mask2FormerLoss.sample_points_using_uncertainty`

Occurrences: 1

Context: ...     return uncertainty_scores      # Copied from transformers.models.mask2former.modeling_mask2former.Mask2FormerLoss.sample_points_using_uncertainty     def sample_points_using_uncertainty(         ...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.mask2former.modeling_mask2former.Mask2FormerPixelDecoderOutput`

Occurrences: 1

Context: ... the multiscale features.     """ ) # Copied from transformers.models.mask2former.modeling_mask2former.Mask2FormerPixelDecoderOutput with Mask2->One class OneFormerPixelDecoderOutput...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.mask2former.modeling_mask2former.pair_wise_sigmoid_cross_entropy_loss`

Occurrences: 1

Context: ...(denominator + 1)     return loss   # Copied from transformers.models.mask2former.modeling_mask2former.pair_wise_sigmoid_cross_entropy_loss def pair_wise_sigmoid_cross_entropy_loss(inputs: ...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.mask2former.modeling_mask2former.sample_point`

Occurrences: 1

Context: ...ss_pos + loss_neg     return loss   # Copied from transformers.models.mask2former.modeling_mask2former.sample_point def sample_point(     input_features: torch.Tenso...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.mask2former.modeling_mask2former.sigmoid_cross_entropy_loss`

Occurrences: 1

Context: ...sum() / num_masks     return loss   # Copied from transformers.models.mask2former.modeling_mask2former.sigmoid_cross_entropy_loss def sigmoid_cross_entropy_loss(inputs: torch.Tens...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.maskformer.modeling_maskformer.MaskFormerSinePositionEmbedding`

Occurrences: 1

Context: ...ions=output_attentions,         )   # Copied from transformers.models.maskformer.modeling_maskformer.MaskFormerSinePositionEmbedding with Mask->One class OneFormerSinePositionEmbeddi...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.maskformer.modeling_maskformer.PredictionBlock`

Occurrences: 1

Context: ...te(0, 3, 1, 2)         return pos   # Copied from transformers.models.maskformer.modeling_maskformer.PredictionBlock class PredictionBlock(nn.Module):     def __init_...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.maskformer.modeling_maskformer.dice_loss`

Occurrences: 1

Context: ...tput.transpose(1, 2).contiguous()   # Copied from transformers.models.maskformer.modeling_maskformer.dice_loss def dice_loss(inputs: Tensor, labels: Tensor, num...

[View in documentation](modeling_oneformer.py_docs.md)

### `transformers.models.maskformer.modeling_maskformer.pair_wise_dice_loss`

Occurrences: 1

Context: ...sum() / num_masks     return loss   # Copied from transformers.models.maskformer.modeling_maskformer.pair_wise_dice_loss def pair_wise_dice_loss(inputs: Tensor, labels: T...

[View in documentation](modeling_oneformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_oneformer.py_docs.md)

### `uncertainty_function`

Occurrences: 3

Context: ...      self,         logits: torch.Tensor,         uncertainty_function,         num_points: int,         oversample_rati...

[View in documentation](modeling_oneformer.py_docs.md)

### `uncertainty_scores`

Occurrences: 2

Context: ...he highest uncertainty score.         """         uncertainty_scores = -(torch.abs(logits))         return uncertainty...

[View in documentation](modeling_oneformer.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...ct, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_ke...

[View in documentation](modeling_oneformer.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 6

Context: ... torch.Tensor]`, *optional*):                 if `use_auxiliary_loss` was set to `true` in [`OneFormerConfig`], then i...

[View in documentation](modeling_oneformer.py_docs.md)

### `use_checkpoint`

Occurrences: 6

Context: ...attn_mask: Optional[torch.Tensor] = None,         use_checkpoint=False,         layer_norm_eps=1e-05,     ):      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states = inputs_embeds         re...

[View in documentation](modeling_oneformer.py_docs.md)

### `use_task_norm`

Occurrences: 4

Context: ...elf.is_training = config.is_training         self.use_task_norm = config.use_task_norm         self.use_auxiliary...

[View in documentation](modeling_oneformer.py_docs.md)

### `v_proj`

Occurrences: 5

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_oneformer.py_docs.md)

### `valid_height`

Occurrences: 2

Context: ...""          _, height, width = mask.shape         valid_height = torch.sum(~mask[:, :, 0], 1)         valid_widt...

[View in documentation](modeling_oneformer.py_docs.md)

### `valid_ratio`

Occurrences: 2

Context: ...tio_width = valid_width.to(dtype) / width         valid_ratio = torch.stack([valid_ratio_width, valid_ratio_hei...

[View in documentation](modeling_oneformer.py_docs.md)

### `valid_ratio_height`

Occurrences: 2

Context: ...alid_width = torch.sum(~mask[:, 0, :], 1)         valid_ratio_height = valid_height.to(dtype) / height         valid_r...

[View in documentation](modeling_oneformer.py_docs.md)

### `valid_ratio_width`

Occurrences: 2

Context: ..._height = valid_height.to(dtype) / height         valid_ratio_width = valid_width.to(dtype) / width         valid_rat...

[View in documentation](modeling_oneformer.py_docs.md)

### `valid_ratios`

Occurrences: 14

Context: ...thod     def get_reference_points(spatial_shapes, valid_ratios, device):         """         Get reference point...

[View in documentation](modeling_oneformer.py_docs.md)

### `valid_width`

Occurrences: 2

Context: ...lid_height = torch.sum(~mask[:, :, 0], 1)         valid_width = torch.sum(~mask[:, 0, :], 1)         valid_rati...

[View in documentation](modeling_oneformer.py_docs.md)

### `value_l_`

Occurrences: 2

Context: ...size*num_heads, hidden_dim, height, width         value_l_ = (             value_list[level_id].flatten(2).t...

[View in documentation](modeling_oneformer.py_docs.md)

### `value_list`

Occurrences: 2

Context: ...els, num_points, _ = sampling_locations.shape     value_list = value.split([height * width for height, width i...

[View in documentation](modeling_oneformer.py_docs.md)

### `value_proj`

Occurrences: 4

Context: ...im, num_heads * n_levels * n_points)         self.value_proj = nn.Linear(embed_dim, embed_dim)         self.ou...

[View in documentation](modeling_oneformer.py_docs.md)

### `value_spatial_shapes`

Occurrences: 3

Context: ...cale_deformable_attention(     value: Tensor,     value_spatial_shapes: Union[Tensor, list[tuple]],     sampling_locatio...

[View in documentation](modeling_oneformer.py_docs.md)

### `value_states`

Occurrences: 5

Context: ...oj(key_value_states), -1, batch_size)             value_states = self._shape(self.v_proj(key_value_states_origin...

[View in documentation](modeling_oneformer.py_docs.md)

### `visual_dim`

Occurrences: 6

Context: ...er_heads=4,         transformer_layers=6,         visual_dim=1024,         dropout=0.1,         layer_norm_eps...

[View in documentation](modeling_oneformer.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...         width: int,         layers: int,         vocab_size,         use_checkpoint=False,         layer_norm...

[View in documentation](modeling_oneformer.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...eFormer model."""  import copy import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_oneformer.py_docs.md)

### `weight_dict`

Occurrences: 9

Context: ...      matcher: OneFormerHungarianMatcher,         weight_dict: dict[str, float],         eos_coef: float,      ...

[View in documentation](modeling_oneformer.py_docs.md)

### `width_grid`

Occurrences: 1

Context: ...s) or (batch_size, channels,         height_grid, width_grid):             A tensor that contains features for...

[View in documentation](modeling_oneformer.py_docs.md)

### `with_pos_embed`

Occurrences: 19

Context: ...t_proj = nn.Linear(embed_dim, embed_dim)      def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: ...

[View in documentation](modeling_oneformer.py_docs.md)

### `world_size`

Occurrences: 3

Context: ...masks], dtype=torch.float, device=device)         world_size = 1         if is_accelerate_available():        ...

[View in documentation](modeling_oneformer.py_docs.md)

### `x_embed`

Occurrences: 5

Context: ...ype)         y_embed = not_mask.cumsum(1)         x_embed = not_mask.cumsum(2)         if self.normalize:  ...

[View in documentation](modeling_oneformer.py_docs.md)

### `xavier_std`

Occurrences: 5

Context: ...f _init_weights(self, module: nn.Module):         xavier_std = self.config.init_xavier_std         std = self....

[View in documentation](modeling_oneformer.py_docs.md)

### `xavier_uniform_`

Occurrences: 7

Context: ...ion, nn.Sequential):                         init.xavier_uniform_(input_projection.weight, gain=xavier_std)        ...

[View in documentation](modeling_oneformer.py_docs.md)

### `y_embed`

Occurrences: 5

Context: ...ool)         not_mask = (~mask).to(dtype)         y_embed = not_mask.cumsum(1)         x_embed = not_mask.c...

[View in documentation](modeling_oneformer.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ... cross_entropy_loss_neg = criterion(inputs, torch.zeros_like(inputs))      loss_pos = torch.matmul(cross_entro...

[View in documentation](modeling_oneformer.py_docs.md)

