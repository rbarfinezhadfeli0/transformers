# Keywords: modeling_maskformer.py

**File**: `src/transformers/models/maskformer/modeling_maskformer.py`
**Keywords extracted**: 371

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_maskformer.py_docs.md)

### `AutoImageProcessor`

Occurrences: 6

Context: ...   ```python         >>> from transformers import AutoImageProcessor, MaskFormerModel         >>> from PIL import Imag...

[View in documentation](modeling_maskformer.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithCrossAttentions from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_maskformer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...ies, _ = pred_logits.shape         criterion = nn.CrossEntropyLoss(weight=self.empty_weight)         idx = self._get...

[View in documentation](modeling_maskformer.py_docs.md)

### `DETR`

Occurrences: 6

Context: ...ustom_intro="""     Base class for outputs of the DETR decoder. This class adds one attribute to BaseMod...

[View in documentation](modeling_maskformer.py_docs.md)

### `DetrAttention`

Occurrences: 4

Context: ...opied from transformers.models.detr.modeling_detr.DetrAttention class DetrAttention(nn.Module):     """     Multi...

[View in documentation](modeling_maskformer.py_docs.md)

### `DetrConfig`

Occurrences: 4

Context: ...one_utils import load_backbone from ..detr import DetrConfig from .configuration_maskformer import MaskFormerC...

[View in documentation](modeling_maskformer.py_docs.md)

### `DetrDecoder`

Occurrences: 2

Context: ...oss_attn_weights)          return outputs   class DetrDecoder(nn.Module):     """     Transformer decoder consi...

[View in documentation](modeling_maskformer.py_docs.md)

### `DetrDecoderLayer`

Occurrences: 4

Context: ...opied from transformers.models.detr.modeling_detr.DetrDecoderLayer class DetrDecoderLayer(GradientCheckpointingLayer...

[View in documentation](modeling_maskformer.py_docs.md)

### `DetrDecoderOutput`

Occurrences: 5

Context: ...opied from transformers.models.detr.modeling_detr.DetrDecoderOutput class DetrDecoderOutput(BaseModelOutputWithCrossA...

[View in documentation](modeling_maskformer.py_docs.md)

### `DetrSinePositionEmbedding`

Occurrences: 1

Context: ...riginal implementation, also practically equal to DetrSinePositionEmbedding class MaskFormerSinePositionEmbedding(nn.Module):...

[View in documentation](modeling_maskformer.py_docs.md)

### `FloatTensor`

Occurrences: 73

Context: ...ons):     r"""     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned when `output_attentions=T...

[View in documentation](modeling_maskformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_maskformer.py_docs.md)

### `GroupNorm`

Occurrences: 2

Context: ...ize, padding=padding, bias=False),             nn.GroupNorm(32, out_features),             nn.ReLU(inplace=Tr...

[View in documentation](modeling_maskformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...-8 # Copyright 2022 Meta Platforms, Inc.s and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_maskformer.py_docs.md)

### `Image`

Occurrences: 6

Context: ...ssor, MaskFormerModel         >>> from PIL import Image         >>> import requests          >>> # load M...

[View in documentation](modeling_maskformer.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...ayer in enumerate(self.layers):             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_maskformer.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...n_dropout          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = DetrA...

[View in documentation](modeling_maskformer.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...coder.             encoder_attention_mask (`torch.LongTensor` of shape `(batch_size, encoder_sequence_length)`...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormer`

Occurrences: 12

Context: ...s and # limitations under the License. """PyTorch MaskFormer model."""  import math from dataclasses import da...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerConfig`

Occurrences: 9

Context: ... DetrConfig from .configuration_maskformer import MaskFormerConfig from .configuration_maskformer_swin import MaskFo...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerFPNConvLayer`

Occurrences: 4

Context: ...rld_size, min=1)         return num_masks   class MaskFormerFPNConvLayer(nn.Module):     def __init__(self, in_features: i...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerFPNLayer`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class MaskFormerFPNLayer(nn.Module):     def __init__(self, in_features: i...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerFPNModel`

Occurrences: 3

Context: ...wn = self.block(down)         return down   class MaskFormerFPNModel(nn.Module):     def __init__(self, in_features: i...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerForInstanceSegmentation`

Occurrences: 7

Context: ...(     custom_intro="""     Class for outputs of [`MaskFormerForInstanceSegmentation`].      This output can be directly passed to [`~...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerForInstanceSegmentationOutput`

Occurrences: 3

Context: ...sor] for details regarding usage.     """ ) class MaskFormerForInstanceSegmentationOutput(ModelOutput):     r"""     loss (`torch.Tensor`, ...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerHungarianMatcher`

Occurrences: 4

Context: ...  # refactored from original implementation class MaskFormerHungarianMatcher(nn.Module):     """This class computes an assignm...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerImageProcessor`

Occurrences: 4

Context: ...`].      This output can be directly passed to [`~MaskFormerImageProcessor.post_process_semantic_segmentation`] or or     [`...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerLoss`

Occurrences: 2

Context: ...ed and adapted from original implementation class MaskFormerLoss(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerModel`

Occurrences: 6

Context: ...(     custom_intro="""     Class for outputs of [`MaskFormerModel`]. This class returns all the needed hidden state...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerModelOutput`

Occurrences: 5

Context: ...den states to compute the logits.     """ ) class MaskFormerModelOutput(ModelOutput):     r"""     encoder_last_hidden_st...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerPixelDecoder`

Occurrences: 2

Context: ...ppend(output)         return fpn_features   class MaskFormerPixelDecoder(nn.Module):     def __init__(self, *args, feature...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerPixelDecoderOutput`

Occurrences: 3

Context: ...d (optionally) the hidden states.     """ ) class MaskFormerPixelDecoderOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerPixelLevelModule`

Occurrences: 2

Context: ...hidden_state)         return hidden_state   class MaskFormerPixelLevelModule(nn.Module):     def __init__(self, config: MaskFo...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerPixelLevelModuleOutput`

Occurrences: 3

Context: ...tate`     as **pixel embeddings**     """ ) class MaskFormerPixelLevelModuleOutput(ModelOutput):     r"""     encoder_last_hidden_st...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerPreTrainedModel`

Occurrences: 4

Context: ...    return decoder_output   @auto_docstring class MaskFormerPreTrainedModel(PreTrainedModel):     config: MaskFormerConfig   ...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerSinePositionEmbedding`

Occurrences: 2

Context: ...ctically equal to DetrSinePositionEmbedding class MaskFormerSinePositionEmbedding(nn.Module):     """     This is a more standard v...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerSwin`

Occurrences: 1

Context: ...er` and `decoder`. By default, the `encoder` is a MaskFormerSwin Transformer and the `decoder` is a Feature     Py...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerSwinConfig`

Occurrences: 2

Context: ...Config from .configuration_maskformer_swin import MaskFormerSwinConfig   if is_accelerate_available():     from accelera...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskFormerTransformerModule`

Occurrences: 3

Context: ...f output_hidden_states else (),         )   class MaskFormerTransformerModule(nn.Module):     """     The MaskFormer's transfor...

[View in documentation](modeling_maskformer.py_docs.md)

### `MaskformerMLPPredictionHead`

Occurrences: 3

Context: ...hidden_state)         return hidden_state   class MaskformerMLPPredictionHead(nn.Module):     def __init__(self, input_dim: int...

[View in documentation](modeling_maskformer.py_docs.md)

### `ModelOutput`

Occurrences: 6

Context: ...tible_method_lru_cache from ...utils import (     ModelOutput,     auto_docstring,     is_accelerate_available,...

[View in documentation](modeling_maskformer.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...onfig.decoder_layerdrop          self.layers = nn.ModuleList([DetrDecoderLayer(config) for _ in range(config.d...

[View in documentation](modeling_maskformer.py_docs.md)

### `Number`

Occurrences: 2

Context: ... dataclasses import dataclass from numbers import Number from typing import Optional, Union  import numpy ...

[View in documentation](modeling_maskformer.py_docs.md)

### `Optional`

Occurrences: 57

Context: ...ass from numbers import Number from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_maskformer.py_docs.md)

### `PartialState`

Occurrences: 3

Context: ...ccelerate_available():     from accelerate import PartialState     from accelerate.utils import reduce  if is_sc...

[View in documentation](modeling_maskformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...WithCrossAttentions from ...modeling_utils import PreTrainedModel from ...pytorch_utils import compile_compatible_m...

[View in documentation](modeling_maskformer.py_docs.md)

### `PredictionBlock`

Occurrences: 2

Context: ...3).permute(0, 3, 1, 2)         return pos   class PredictionBlock(nn.Module):     def __init__(self, in_dim: int, o...

[View in documentation](modeling_maskformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MaskFormer model."""  import math from dataclasse...

[View in documentation](modeling_maskformer.py_docs.md)

### `RetinaNet`

Occurrences: 1

Context: ...face.co/papers/1708.02002) originally used in     RetinaNet. The loss is computed as follows:      $$ \mathca...

[View in documentation](modeling_maskformer.py_docs.md)

### `Tensor`

Occurrences: 126

Context: ...import numpy as np import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_maskformer.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...ch pairs.     """     if alpha < 0:         raise ValueError("alpha must be positive")      height_and_width =...

[View in documentation](modeling_maskformer.py_docs.md)

### `__init__`

Occurrences: 32

Context: ...as explained in the DETR paper).     """      def __init__(         self,         embed_dim: int,         nu...

[View in documentation](modeling_maskformer.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...        ]         return matched_indices      def __repr__(self):         head = "Matcher " + self.__class__...

[View in documentation](modeling_maskformer.py_docs.md)

### `_get_predictions_permutation_indices`

Occurrences: 3

Context: ...Loss(weight=self.empty_weight)         idx = self._get_predictions_permutation_indices(indices)         # shape = (batch_size, num_queri...

[View in documentation](modeling_maskformer.py_docs.md)

### `_get_targets_permutation_indices`

Occurrences: 2

Context: ...rmutation_indices(indices)         tgt_idx = self._get_targets_permutation_indices(indices)         # shape (batch_size * num_querie...

[View in documentation](modeling_maskformer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...odalities = "image"      @torch.no_grad()     def _init_weights(self, module: nn.Module):         xavier_std = se...

[View in documentation](modeling_maskformer.py_docs.md)

### `_max_by_axis`

Occurrences: 2

Context: ...ter_buffer("empty_weight", empty_weight)      def _max_by_axis(self, the_list: list[list[int]]) -> list[int]:   ...

[View in documentation](modeling_maskformer.py_docs.md)

### `_pad_images_to_max_in_batch`

Occurrences: 2

Context: ...maxes[index], item)         return maxes      def _pad_images_to_max_in_batch(self, tensors: list[Tensor]) -> tuple[Tensor, Ten...

[View in documentation](modeling_maskformer.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...rt ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_maskformer.py_docs.md)

### `_shape`

Occurrences: 6

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_s...

[View in documentation](modeling_maskformer.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...inConfig   if is_accelerate_available():     from accelerate import PartialState     from accelerate.utils imp...

[View in documentation](modeling_maskformer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...     from accelerate import PartialState     from accelerate.utils import reduce  if is_scipy_available():     from ...

[View in documentation](modeling_maskformer.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout          self.self_at...

[View in documentation](modeling_maskformer.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_maskformer.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_maskformer.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...eturned when `output_attentions=True` and `config.add_cross_attention=True` is passed or when `config.output_attentions...

[View in documentation](modeling_maskformer.py_docs.md)

### `add_module`

Occurrences: 3

Context: ...egister             # explicitly             self.add_module(str(i), layer)      def forward(self, input: Tens...

[View in documentation](modeling_maskformer.py_docs.md)

### `adds`

Occurrences: 1

Context: ...class for outputs of the DETR decoder. This class adds one attribute to BaseModelOutputWithCrossAttentio...

[View in documentation](modeling_maskformer.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...te(pixel_values, size=(height, width), mode=mode, align_corners=False)     return upsampled   # refactored from o...

[View in documentation](modeling_maskformer.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_maskformer.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ..._loss else None          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_maskformer.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_maskformer.py_docs.md)

### `alpha_t`

Occurrences: 2

Context: ... ((1 - p_t) ** gamma)      if alpha >= 0:         alpha_t = alpha * labels + (1 - alpha) * (1 - labels)    ...

[View in documentation](modeling_maskformer.py_docs.md)

### `as_tensor`

Occurrences: 3

Context: ...or         matched_indices = [             (torch.as_tensor(i, dtype=torch.int64), torch.as_tensor(j, dtype=t...

[View in documentation](modeling_maskformer.py_docs.md)

### `assigned_indices`

Occurrences: 2

Context: ...sing the hungarian algorithm in scipy             assigned_indices: tuple[np.array] = linear_sum_assignment(cost_mat...

[View in documentation](modeling_maskformer.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...coder_attention_heads,             dropout=config.attention_dropout,         )         self.dropout = config.dropout ...

[View in documentation](modeling_maskformer.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         object_qu...

[View in documentation](modeling_maskformer.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_maskformer.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_maskformer.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...         source_len = key_states.size(1)          attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_maskformer.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(batch_size, self.num_heads, t...

[View in documentation](modeling_maskformer.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...cache from ...utils import (     ModelOutput,     auto_docstring,     is_accelerate_available,     is_scipy_availa...

[View in documentation](modeling_maskformer.py_docs.md)

### `aux_binary_masks`

Occurrences: 2

Context: ...cause the last one is always used             for aux_binary_masks, aux_classes in zip(binaries_masks[:-1], classes[...

[View in documentation](modeling_maskformer.py_docs.md)

### `aux_classes`

Occurrences: 2

Context: ... is always used             for aux_binary_masks, aux_classes in zip(binaries_masks[:-1], classes[:-1]):       ...

[View in documentation](modeling_maskformer.py_docs.md)

### `aux_outputs`

Occurrences: 3

Context: ...ary_predictions is not None:             for idx, aux_outputs in enumerate(auxiliary_predictions):             ...

[View in documentation](modeling_maskformer.py_docs.md)

### `auxiliary_logits`

Occurrences: 14

Context: ...ng the proposed masks for each         query.     auxiliary_logits (`Dict[str, torch.FloatTensor]`, *optional*, retu...

[View in documentation](modeling_maskformer.py_docs.md)

### `auxiliary_loss`

Occurrences: 5

Context: ... hidden_size)`, *optional*, returned when `config.auxiliary_loss=True`):         Intermediate decoder activations,...

[View in documentation](modeling_maskformer.py_docs.md)

### `auxiliary_predictions`

Occurrences: 4

Context: ...sor],         class_labels: list[Tensor],         auxiliary_predictions: Optional[dict[str, Tensor]] = None,     ) -> dic...

[View in documentation](modeling_maskformer.py_docs.md)

### `backbone_config`

Occurrences: 9

Context: ...   super().__init__()         if getattr(config, "backbone_config") is not None and config.backbone_config.model_ty...

[View in documentation](modeling_maskformer.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...  logging,     requires_backends, ) from ...utils.backbone_utils import load_backbone from ..detr import DetrConfi...

[View in documentation](modeling_maskformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: MaskFormerConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_maskformer.py_docs.md)

### `batch_indices`

Occurrences: 4

Context: ...  # permute predictions following indices         batch_indices = torch.cat([torch.full_like(src, i) for i, (src,...

[View in documentation](modeling_maskformer.py_docs.md)

### `batch_shape`

Occurrences: 3

Context: ...len(tensors)         # compute finel size         batch_shape = [batch_size] + max_size         b, _, h, w = ba...

[View in documentation](modeling_maskformer.py_docs.md)

### `batch_size`

Occurrences: 76

Context: ...orch.FloatTensor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_len...

[View in documentation](modeling_maskformer.py_docs.md)

### `binaries_masks`

Occurrences: 3

Context: ...(stacked_transformer_decoder_outputs)             binaries_masks = torch.einsum("lbqc, bchw -> lbqhw", mask_embedd...

[View in documentation](modeling_maskformer.py_docs.md)

### `class_labels`

Occurrences: 22

Context: ...ueries_logits, class_queries_logits, mask_labels, class_labels) -> list[tuple[Tensor]]:         """Performs the ...

[View in documentation](modeling_maskformer.py_docs.md)

### `class_predictor`

Occurrences: 3

Context: ... + 1 because we add the "null" class         self.class_predictor = nn.Linear(hidden_size, config.num_labels + 1)  ...

[View in documentation](modeling_maskformer.py_docs.md)

### `class_queries_logits`

Occurrences: 32

Context: ...puted loss, returned when labels are present.     class_queries_logits (`torch.FloatTensor`):         A tensor of shape ...

[View in documentation](modeling_maskformer.py_docs.md)

### `compile_compatible_method_lru_cache`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import compile_compatible_method_lru_cache from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_maskformer.py_docs.md)

### `computes`

Occurrences: 2

Context: ...merHungarianMatcher(nn.Module):     """This class computes an assignment between the labels and the predicti...

[View in documentation](modeling_maskformer.py_docs.md)

### `configuration_maskformer`

Occurrences: 1

Context: ...load_backbone from ..detr import DetrConfig from .configuration_maskformer import MaskFormerConfig from .configuration_maskf...

[View in documentation](modeling_maskformer.py_docs.md)

### `configuration_maskformer_swin`

Occurrences: 1

Context: ...guration_maskformer import MaskFormerConfig from .configuration_maskformer_swin import MaskFormerSwinConfig   if is_accelerate_av...

[View in documentation](modeling_maskformer.py_docs.md)

### `cost_class`

Occurrences: 11

Context: ... as non-objects).     """      def __init__(self, cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: ...

[View in documentation](modeling_maskformer.py_docs.md)

### `cost_dice`

Occurrences: 11

Context: ... cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: float = 1.0):         """Creates the matcher    ...

[View in documentation](modeling_maskformer.py_docs.md)

### `cost_mask`

Occurrences: 11

Context: ...      def __init__(self, cost_class: float = 1.0, cost_mask: float = 1.0, cost_dice: float = 1.0):         ""...

[View in documentation](modeling_maskformer.py_docs.md)

### `cost_matrix`

Occurrences: 2

Context: ...flat)             # final cost matrix             cost_matrix = self.cost_mask * cost_mask + self.cost_class * ...

[View in documentation](modeling_maskformer.py_docs.md)

### `cross_attentions`

Occurrences: 3

Context: ...BaseModelOutputWithCrossAttentions):     r"""     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_maskformer.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ..._states)          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_maskformer.py_docs.md)

### `cross_entropy_loss`

Occurrences: 2

Context: ...eduction="none")     probs = inputs.sigmoid()     cross_entropy_loss = criterion(inputs, labels)     p_t = probs * lab...

[View in documentation](modeling_maskformer.py_docs.md)

### `cross_entropy_loss_neg`

Occurrences: 2

Context: ...ross_entropy_loss_pos     focal_pos *= alpha      cross_entropy_loss_neg = criterion(inputs, torch.zeros_like(inputs))    ...

[View in documentation](modeling_maskformer.py_docs.md)

### `cross_entropy_loss_pos`

Occurrences: 2

Context: ...reduction="none")     prob = inputs.sigmoid()     cross_entropy_loss_pos = criterion(inputs, torch.ones_like(inputs))     ...

[View in documentation](modeling_maskformer.py_docs.md)

### `cross_entropy_weight`

Occurrences: 1

Context: ...oat] = {             "loss_cross_entropy": config.cross_entropy_weight,             "loss_mask": config.mask_weight,    ...

[View in documentation](modeling_maskformer.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of the DETR decode...

[View in documentation](modeling_maskformer.py_docs.md)

### `d_model`

Occurrences: 2

Context: ...uper().__init__()         self.embed_dim = config.d_model          self.self_attn = DetrAttention(         ...

[View in documentation](modeling_maskformer.py_docs.md)

### `dataclass`

Occurrences: 7

Context: ...er model."""  import math from dataclasses import dataclass from numbers import Number from typing import Opt...

[View in documentation](modeling_maskformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ..."""PyTorch MaskFormer model."""  import math from dataclasses import dataclass from numbers import Number from ...

[View in documentation](modeling_maskformer.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_maskformer.py_docs.md)

### `decoder_config`

Occurrences: 4

Context: ...  super().__init__()         hidden_size = config.decoder_config.hidden_size         should_project = in_features ...

[View in documentation](modeling_maskformer.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_maskformer.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ...he model at         the output of each stage.     decoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_maskformer.py_docs.md)

### `decoder_last_hidden_state`

Occurrences: 4

Context: ...erred on the paper as **images features**, while `decoder_last_hidden_state`     as **pixel embeddings**     """ ) class Mask...

[View in documentation](modeling_maskformer.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_maskformer.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop          self.layers = nn.ModuleList([DetrDecoder...

[View in documentation](modeling_maskformer.py_docs.md)

### `decoder_layers`

Occurrences: 3

Context: ...den_states (`torch.FloatTensor` of shape `(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optiona...

[View in documentation](modeling_maskformer.py_docs.md)

### `decoder_output`

Occurrences: 7

Context: ...= self.encoder(pixel_values).feature_maps         decoder_output = self.decoder(features, output_hidden_states, re...

[View in documentation](modeling_maskformer.py_docs.md)

### `dice_loss`

Occurrences: 3

Context: ...d   # refactored from original implementation def dice_loss(inputs: Tensor, labels: Tensor, num_masks: int) -...

[View in documentation](modeling_maskformer.py_docs.md)

### `dice_weight`

Occurrences: 2

Context: ...her(             cost_class=1.0, cost_dice=config.dice_weight, cost_mask=config.mask_weight         )          ...

[View in documentation](modeling_maskformer.py_docs.md)

### `dim_t`

Occurrences: 5

Context: ... (x_embed[:, :, -1:] + eps) * self.scale          dim_t = torch.arange(self.num_pos_feats, dtype=torch.in...

[View in documentation](modeling_maskformer.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...s,)             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_maskformer.py_docs.md)

### `embed_dim`

Occurrences: 29

Context: ...     """      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_maskformer.py_docs.md)

### `empty_weight`

Occurrences: 5

Context: ...ght_dict         self.eos_coef = eos_coef         empty_weight = torch.ones(self.num_labels + 1)         empty_w...

[View in documentation](modeling_maskformer.py_docs.md)

### `encoder_attention_mask`

Occurrences: 11

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_maskformer.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = DetrAttention(             self.embed_dim,     ...

[View in documentation](modeling_maskformer.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...=config.attention_dropout,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_maskformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 26

Context: ...eature map) of the last stage of the decoder.     encoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_maskformer.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 10

Context: ...is a Feature     Pyramid Network (FPN).      The `encoder_last_hidden_state` are referred on the paper as **images features**...

[View in documentation](modeling_maskformer.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_maskformer.py_docs.md)

### `eos_coef`

Occurrences: 6

Context: ...r,         weight_dict: dict[str, float],         eos_coef: float,     ):         """         The MaskFormer...

[View in documentation](modeling_maskformer.py_docs.md)

### `feature_channels`

Occurrences: 3

Context: ...    self.encoder = load_backbone(config)          feature_channels = self.encoder.channels         self.decoder = Ma...

[View in documentation](modeling_maskformer.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...ut:         features = self.encoder(pixel_values).feature_maps         decoder_output = self.decoder(features, o...

[View in documentation](modeling_maskformer.py_docs.md)

### `feature_size`

Occurrences: 10

Context: ...elf, in_features: int, lateral_widths: list[int], feature_size: int = 256):         """         Feature Pyramid ...

[View in documentation](modeling_maskformer.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...orch.full(             (batch_size, num_queries), fill_value=self.num_labels, dtype=torch.int64, device=pred_l...

[View in documentation](modeling_maskformer.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...fig.decoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_maskformer.py_docs.md)

### `focal_neg`

Occurrences: 3

Context: ... criterion(inputs, torch.zeros_like(inputs))      focal_neg = (prob**gamma) * cross_entropy_loss_neg     foca...

[View in documentation](modeling_maskformer.py_docs.md)

### `focal_pos`

Occurrences: 3

Context: ... = criterion(inputs, torch.ones_like(inputs))     focal_pos = ((1 - prob) ** gamma) * cross_entropy_loss_pos ...

[View in documentation](modeling_maskformer.py_docs.md)

### `forward`

Occurrences: 19

Context: ...ies is None else tensor + object_queries      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_maskformer.py_docs.md)

### `fpn_feature_size`

Occurrences: 1

Context: ...ure_channels[-1],             feature_size=config.fpn_feature_size,             mask_feature_size=config.mask_featur...

[View in documentation](modeling_maskformer.py_docs.md)

### `fpn_features`

Occurrences: 7

Context: ... features: list[Tensor]) -> list[Tensor]:         fpn_features = []         last_feature = features[-1]         ...

[View in documentation](modeling_maskformer.py_docs.md)

### `from`

Occurrences: 50

Context: ...nse. """PyTorch MaskFormer model."""  import math from dataclasses import dataclass from numbers import ...

[View in documentation](modeling_maskformer.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...           backbone_config = MaskFormerSwinConfig.from_dict(backbone_config.to_dict())             backbone_c...

[View in documentation](modeling_maskformer.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("facebook/maskformer-swin-base-ade")         >>> ...

[View in documentation](modeling_maskformer.py_docs.md)

### `full_like`

Occurrences: 2

Context: ... indices         batch_indices = torch.cat([torch.full_like(src, i) for i, (src, _) in enumerate(indices)])  ...

[View in documentation](modeling_maskformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ze import linear_sum_assignment  logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_maskformer.py_docs.md)

### `get_logits`

Occurrences: 2

Context: ...:         return sum(loss_dict.values())      def get_logits(self, outputs: MaskFormerModelOutput) -> tuple[Te...

[View in documentation](modeling_maskformer.py_docs.md)

### `get_loss`

Occurrences: 2

Context: ...loss *= weight          return loss_dict      def get_loss(self, loss_dict: dict[str, Tensor]) -> Tensor:   ...

[View in documentation](modeling_maskformer.py_docs.md)

### `get_loss_dict`

Occurrences: 2

Context: ...ght,         )          self.post_init()      def get_loss_dict(         self,         masks_queries_logits: Tens...

[View in documentation](modeling_maskformer.py_docs.md)

### `get_num_masks`

Occurrences: 2

Context: ...ization purposes         num_masks: Number = self.get_num_masks(class_labels, device=class_labels[0].device)     ...

[View in documentation](modeling_maskformer.py_docs.md)

### `get_submodule`

Occurrences: 2

Context: ...el):             init.xavier_uniform_(module.stem.get_submodule("0").weight, gain=xavier_std)          elif isins...

[View in documentation](modeling_maskformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...norm = nn.LayerNorm(config.d_model)          self.gradient_checkpointing = False      def forward(         self,         i...

[View in documentation](modeling_maskformer.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         if self.head_dim...

[View in documentation](modeling_maskformer.py_docs.md)

### `height_and_width`

Occurrences: 2

Context: ...  raise ValueError("alpha must be positive")      height_and_width = inputs.shape[1]      criterion = nn.BCEWithLogi...

[View in documentation](modeling_maskformer.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ...n.Module):     def __init__(self, input_dim: int, hidden_dim: int, output_dim: int, num_layers: int = 3):     ...

[View in documentation](modeling_maskformer.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ...`(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optional*, returned when `config.auxiliary_lo...

[View in documentation](modeling_maskformer.py_docs.md)

### `hidden_state`

Occurrences: 12

Context: ...f forward(self, input: Tensor) -> Tensor:         hidden_state = input         for layer in self.layers:        ...

[View in documentation](modeling_maskformer.py_docs.md)

### `hidden_states`

Occurrences: 71

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_maskformer.py_docs.md)

### `hidden_states_original`

Occurrences: 2

Context: ...       if object_queries is not None:             hidden_states_original = hidden_states             hidden_states = self....

[View in documentation](modeling_maskformer.py_docs.md)

### `image_features`

Occurrences: 15

Context: ...r_config)      def forward(         self,         image_features: Tensor,         output_hidden_states: bool = Fal...

[View in documentation](modeling_maskformer.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...tuned on ADE20k semantic segmentation         >>> image_processor = AutoImageProcessor.from_pretrained("facebook/ma...

[View in documentation](modeling_maskformer.py_docs.md)

### `in_dim`

Occurrences: 4

Context: ...redictionBlock(nn.Module):     def __init__(self, in_dim: int, out_dim: int, activation: nn.Module) -> Non...

[View in documentation](modeling_maskformer.py_docs.md)

### `in_dims`

Occurrences: 2

Context: ...s.         """         super().__init__()         in_dims = [input_dim] + [hidden_dim] * (num_layers - 1)  ...

[View in documentation](modeling_maskformer.py_docs.md)

### `in_features`

Occurrences: 17

Context: ...erFPNConvLayer(nn.Module):     def __init__(self, in_features: int, out_features: int, kernel_size: int = 3, pa...

[View in documentation](modeling_maskformer.py_docs.md)

### `index_i`

Occurrences: 3

Context: ... A list of size batch_size, containing tuples of (index_i, index_j) where:                 - index_i is the...

[View in documentation](modeling_maskformer.py_docs.md)

### `index_j`

Occurrences: 3

Context: ...f size batch_size, containing tuples of (index_i, index_j) where:                 - index_i is the indices ...

[View in documentation](modeling_maskformer.py_docs.md)

### `inherited`

Occurrences: 2

Context: ...ovide backwards compatibility from when the class inherited from nn.Sequential             # In nn.Sequential...

[View in documentation](modeling_maskformer.py_docs.md)

### `init_std`

Occurrences: 1

Context: ....config.init_xavier_std         std = self.config.init_std         if isinstance(module, MaskFormerTransform...

[View in documentation](modeling_maskformer.py_docs.md)

### `init_xavier_std`

Occurrences: 1

Context: ...ule: nn.Module):         xavier_std = self.config.init_xavier_std         std = self.config.init_std         if isi...

[View in documentation](modeling_maskformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_maskformer.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ...PredictionHead(nn.Module):     def __init__(self, input_dim: int, hidden_dim: int, output_dim: int, num_layer...

[View in documentation](modeling_maskformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = "image"      @torch.no_grad()     def _init_wei...

[View in documentation](modeling_maskformer.py_docs.md)

### `input_projection`

Occurrences: 6

Context: ...der_config.num_queries, hidden_size)         self.input_projection = nn.Conv2d(in_features, hidden_size, kernel_size...

[View in documentation](modeling_maskformer.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds             input_shape = inputs_embeds.size()[:-1]          # expand enc...

[View in documentation](modeling_maskformer.py_docs.md)

### `inputs_embeds`

Occurrences: 10

Context: ...g = False      def forward(         self,         inputs_embeds=None,         attention_mask=None,         encode...

[View in documentation](modeling_maskformer.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 3

Context: ...eighted average in the cross-attention heads.     intermediate_hidden_states (`torch.FloatTensor` of shape `(config.decoder_la...

[View in documentation](modeling_maskformer.py_docs.md)

### `is_accelerate_available`

Occurrences: 3

Context: ...import (     ModelOutput,     auto_docstring,     is_accelerate_available,     is_scipy_available,     logging,     require...

[View in documentation](modeling_maskformer.py_docs.md)

### `is_cross_attention`

Occurrences: 2

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None         batch_size...

[View in documentation](modeling_maskformer.py_docs.md)

### `is_scipy_available`

Occurrences: 2

Context: ... auto_docstring,     is_accelerate_available,     is_scipy_available,     logging,     requires_backends, ) from ...ut...

[View in documentation](modeling_maskformer.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ... self.scaling = self.head_dim**-0.5          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_maskformer.py_docs.md)

### `kernel_size`

Occurrences: 6

Context: ...init__(self, in_features: int, out_features: int, kernel_size: int = 3, padding: int = 1):         """         ...

[View in documentation](modeling_maskformer.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...ntion:             # cross_attentions             key_states = self._shape(self.k_proj(key_value_states), -1, ...

[View in documentation](modeling_maskformer.py_docs.md)

### `key_value_states`

Occurrences: 8

Context: ...t_queries: Optional[torch.Tensor] = None,         key_value_states: Optional[torch.Tensor] = None,         spatial_p...

[View in documentation](modeling_maskformer.py_docs.md)

### `key_value_states_original`

Occurrences: 2

Context: ...tial_position_embeddings is not None:             key_value_states_original = key_value_states             key_value_states =...

[View in documentation](modeling_maskformer.py_docs.md)

### `labels`

Occurrences: 49

Context: ...ional*):         The computed loss, returned when labels are present.     class_queries_logits (`torch.Flo...

[View in documentation](modeling_maskformer.py_docs.md)

### `last_feature`

Occurrences: 2

Context: ...> list[Tensor]:         fpn_features = []         last_feature = features[-1]         other_features = features[...

[View in documentation](modeling_maskformer.py_docs.md)

### `last_feature_projected`

Occurrences: 4

Context: ...es)         # we use the last feature map         last_feature_projected = self.mask_projection(fpn_features[-1])         ...

[View in documentation](modeling_maskformer.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...rmerPixelDecoderOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_maskformer.py_docs.md)

### `lateral_features`

Occurrences: 3

Context: ...Module):     def __init__(self, in_features: int, lateral_features: int):         """         A Feature Pyramid Netw...

[View in documentation](modeling_maskformer.py_docs.md)

### `lateral_width`

Occurrences: 2

Context: ...l(             *[MaskFormerFPNLayer(feature_size, lateral_width) for lateral_width in lateral_widths[::-1]]      ...

[View in documentation](modeling_maskformer.py_docs.md)

### `lateral_widths`

Occurrences: 4

Context: ...Module):     def __init__(self, in_features: int, lateral_widths: list[int], feature_size: int = 256):         """...

[View in documentation](modeling_maskformer.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...erdrop:                     continue              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_maskformer.py_docs.md)

### `linear_sum_assignment`

Occurrences: 2

Context: ...scipy_available():     from scipy.optimize import linear_sum_assignment  logger = logging.get_logger(__name__)   @datacla...

[View in documentation](modeling_maskformer.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...s_backends, ) from ...utils.backbone_utils import load_backbone from ..detr import DetrConfig from .configuration...

[View in documentation](modeling_maskformer.py_docs.md)

### `loss_ce`

Occurrences: 2

Context: ..._transposed = pred_logits.transpose(1, 2)         loss_ce = criterion(pred_logits_transposed, target_classe...

[View in documentation](modeling_maskformer.py_docs.md)

### `loss_cross_entropy`

Occurrences: 4

Context: ...or` containing the following key:             - **loss_cross_entropy** -- The loss computed using cross entropy on the...

[View in documentation](modeling_maskformer.py_docs.md)

### `loss_dice`

Occurrences: 4

Context: ...predicted and ground truth masks.             - **loss_dice** -- The loss computed using dice loss on the pre...

[View in documentation](modeling_maskformer.py_docs.md)

### `loss_dict`

Occurrences: 12

Context: ...x_outputs["class_queries_logits"]                 loss_dict = self.forward(masks_queries_logits, class_querie...

[View in documentation](modeling_maskformer.py_docs.md)

### `loss_key`

Occurrences: 2

Context: ...ight in self.weight_dict.items():             for loss_key, loss in loss_dict.items():                 if ke...

[View in documentation](modeling_maskformer.py_docs.md)

### `loss_labels`

Occurrences: 2

Context: ...    return padded_tensors, padding_masks      def loss_labels(         self, class_queries_logits: Tensor, clas...

[View in documentation](modeling_maskformer.py_docs.md)

### `loss_mask`

Occurrences: 4

Context: ...orch.Tensor` containing two keys:             - **loss_mask** -- The loss computed using sigmoid focal loss o...

[View in documentation](modeling_maskformer.py_docs.md)

### `loss_masks`

Occurrences: 2

Context: ...entropy": loss_ce}         return losses      def loss_masks(         self, masks_queries_logits: Tensor, mask...

[View in documentation](modeling_maskformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...kFormerConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_maskformer.py_docs.md)

### `mask_embedder`

Occurrences: 3

Context: ...(hidden_size, config.num_labels + 1)         self.mask_embedder = MaskformerMLPPredictionHead(hidden_size, hidden...

[View in documentation](modeling_maskformer.py_docs.md)

### `mask_embeddings`

Occurrences: 4

Context: ...asses[-1]             # get the masks             mask_embeddings = self.mask_embedder(stacked_transformer_decoder_...

[View in documentation](modeling_maskformer.py_docs.md)

### `mask_feature_size`

Occurrences: 6

Context: ...ef __init__(self, *args, feature_size: int = 256, mask_feature_size: int = 256, **kwargs):         r"""         Pixel...

[View in documentation](modeling_maskformer.py_docs.md)

### `mask_labels`

Occurrences: 19

Context: ...self, masks_queries_logits, class_queries_logits, mask_labels, class_labels) -> list[tuple[Tensor]]:         ""...

[View in documentation](modeling_maskformer.py_docs.md)

### `mask_projection`

Occurrences: 2

Context: ...feature_size=feature_size, **kwargs)         self.mask_projection = nn.Conv2d(feature_size, mask_feature_size, kern...

[View in documentation](modeling_maskformer.py_docs.md)

### `mask_size`

Occurrences: 1

Context: ...s. Then, it projects the last one to the correct `mask_size`.          Args:             feature_size (`int`,...

[View in documentation](modeling_maskformer.py_docs.md)

### `mask_weight`

Occurrences: 2

Context: ...0, cost_dice=config.dice_weight, cost_mask=config.mask_weight         )          self.weight_dict: dict[str, fl...

[View in documentation](modeling_maskformer.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...os_like(attention_mask, dtype=attn_weights.dtype).masked_fill_(                     attention_mask, -torch.inf  ...

[View in documentation](modeling_maskformer.py_docs.md)

### `masks_queries_logits`

Occurrences: 32

Context: ...needed because we incorporate the null class.     masks_queries_logits (`torch.FloatTensor`):         A tensor of shape ...

[View in documentation](modeling_maskformer.py_docs.md)

### `matched_indices`

Occurrences: 2

Context: ...      # It could be stacked in one tensor         matched_indices = [             (torch.as_tensor(i, dtype=torch.i...

[View in documentation](modeling_maskformer.py_docs.md)

### `math`

Occurrences: 2

Context: ... License. """PyTorch MaskFormer model."""  import math from dataclasses import dataclass from numbers im...

[View in documentation](modeling_maskformer.py_docs.md)

### `max_size`

Occurrences: 2

Context: ...      # get the maximum size in the batch         max_size = self._max_by_axis([list(tensor.shape) for tenso...

[View in documentation](modeling_maskformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...e_config") is not None and config.backbone_config.model_type == "swin":             # for backwards compatibil...

[View in documentation](modeling_maskformer.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_maskformer.py_docs.md)

### `modeling_detr`

Occurrences: 3

Context: ...     """ ) # Copied from transformers.models.detr.modeling_detr.DetrDecoderOutput class DetrDecoderOutput(BaseMod...

[View in documentation](modeling_maskformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_maskformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithCrossAttentions from .....

[View in documentation](modeling_maskformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...import BaseModelOutputWithCrossAttentions from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_maskformer.py_docs.md)

### `my_layer_name`

Occurrences: 2

Context: ...bute they are assigned to e.g.             # self.my_layer_name = Layer()             # We can't give instance at...

[View in documentation](modeling_maskformer.py_docs.md)

### `nn.Sequential`

Occurrences: 6

Context: ... compatibility from when the class inherited from nn.Sequential             # In nn.Sequential subclasses, the na...

[View in documentation](modeling_maskformer.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...sk         self.cost_dice = cost_dice      @torch.no_grad()     def forward(self, masks_queries_logits, cla...

[View in documentation](modeling_maskformer.py_docs.md)

### `no_object`

Occurrences: 1

Context: ... efficiency reasons, the labels don't include the no_object. Because of this, in general, there are more     ...

[View in documentation](modeling_maskformer.py_docs.md)

### `no_object_weight`

Occurrences: 1

Context: ...ict=self.weight_dict,             eos_coef=config.no_object_weight,         )          self.post_init()      def get...

[View in documentation](modeling_maskformer.py_docs.md)

### `not_mask`

Occurrences: 3

Context: ...ape[3]), device=device, dtype=torch.bool)         not_mask = (~mask).to(dtype)         y_embed = not_mask.cu...

[View in documentation](modeling_maskformer.py_docs.md)

### `num_channels`

Occurrences: 16

Context: ..._state (`torch.FloatTensor` of shape`(batch_size, num_channels, height, width)`):         Last hidden states (fi...

[View in documentation](modeling_maskformer.py_docs.md)

### `num_heads`

Occurrences: 21

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Atte...

[View in documentation](modeling_maskformer.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...     A tensor of shape `(batch_size, num_queries, num_labels + 1)` representing the proposed classes for each ...

[View in documentation](modeling_maskformer.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...input_dim: int, hidden_dim: int, output_dim: int, num_layers: int = 3):         """         A classic Multi La...

[View in documentation](modeling_maskformer.py_docs.md)

### `num_masks`

Occurrences: 20

Context: ...ion def dice_loss(inputs: Tensor, labels: Tensor, num_masks: int) -> Tensor:     r"""     Compute the DICE lo...

[View in documentation](modeling_maskformer.py_docs.md)

### `num_pos_feats`

Occurrences: 6

Context: ... images.     """      def __init__(         self, num_pos_feats: int = 64, temperature: int = 10000, normalize: b...

[View in documentation](modeling_maskformer.py_docs.md)

### `num_processes`

Occurrences: 1

Context: ...asks)                 world_size = PartialState().num_processes          num_masks = torch.clamp(num_masks / worl...

[View in documentation](modeling_maskformer.py_docs.md)

### `num_queries`

Occurrences: 28

Context: ...or` of shape `(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optional*, returned when `config...

[View in documentation](modeling_maskformer.py_docs.md)

### `num_target_boxes`

Occurrences: 4

Context: ...torch.Tensor`):                 A tensor` of dim `num_target_boxes` (where num_target_boxes is the number           ...

[View in documentation](modeling_maskformer.py_docs.md)

### `num_total_labels`

Occurrences: 1

Context: ...rget_mask_flat = target_mask[:, 0].flatten(1)  # [num_total_labels, height*width]             # compute the focal lo...

[View in documentation](modeling_maskformer.py_docs.md)

### `numbers`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from numbers import Number from typing import Optional, Union ...

[View in documentation](modeling_maskformer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...Number from typing import Optional, Union  import numpy as np import torch from torch import Tensor, nn  ...

[View in documentation](modeling_maskformer.py_docs.md)

### `object_queries`

Occurrences: 22

Context: ...   def with_pos_embed(self, tensor: torch.Tensor, object_queries: Optional[Tensor]):         return tensor if obje...

[View in documentation](modeling_maskformer.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ... cross_entropy_loss_pos = criterion(inputs, torch.ones_like(inputs))     focal_pos = ((1 - prob) ** gamma) * ...

[View in documentation](modeling_maskformer.py_docs.md)

### `original`

Occurrences: 8

Context: ...s=False)     return upsampled   # refactored from original implementation def dice_loss(inputs: Tensor, labe...

[View in documentation](modeling_maskformer.py_docs.md)

### `other_features`

Occurrences: 2

Context: ... = []         last_feature = features[-1]         other_features = features[:-1]         output = self.stem(last_f...

[View in documentation](modeling_maskformer.py_docs.md)

### `out_dim`

Occurrences: 4

Context: ...k(nn.Module):     def __init__(self, in_dim: int, out_dim: int, activation: nn.Module) -> None:         sup...

[View in documentation](modeling_maskformer.py_docs.md)

### `out_dims`

Occurrences: 2

Context: ...ut_dim] + [hidden_dim] * (num_layers - 1)         out_dims = [hidden_dim] * (num_layers - 1) + [output_dim] ...

[View in documentation](modeling_maskformer.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...Module):     def __init__(self, in_features: int, out_features: int, kernel_size: int = 3, padding: int = 1):   ...

[View in documentation](modeling_maskformer.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_maskformer.py_docs.md)

### `output_attentions`

Occurrences: 39

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` and `config.add_cross_attention=True` is pa...

[View in documentation](modeling_maskformer.py_docs.md)

### `output_auxiliary_logits`

Occurrences: 8

Context: ..., torch.FloatTensor]`, *optional*, returned when `output_auxiliary_logits=True`):         Dictionary containing auxiliary p...

[View in documentation](modeling_maskformer.py_docs.md)

### `output_dim`

Occurrences: 3

Context: ...f __init__(self, input_dim: int, hidden_dim: int, output_dim: int, num_layers: int = 3):         """         A...

[View in documentation](modeling_maskformer.py_docs.md)

### `output_hidden_states`

Occurrences: 59

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_maskformer.py_docs.md)

### `padded_tensor`

Occurrences: 2

Context: ...o the size of the biggest one         for tensor, padded_tensor, padding_mask in zip(tensors, padded_tensors, pad...

[View in documentation](modeling_maskformer.py_docs.md)

### `padded_tensors`

Occurrences: 3

Context: ....dtype         device = tensors[0].device         padded_tensors = torch.zeros(batch_shape, dtype=dtype, device=de...

[View in documentation](modeling_maskformer.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_maskformer.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...he biggest one         for tensor, padded_tensor, padding_mask in zip(tensors, padded_tensors, padding_masks):  ...

[View in documentation](modeling_maskformer.py_docs.md)

### `padding_masks`

Occurrences: 3

Context: ...(batch_shape, dtype=dtype, device=device)         padding_masks = torch.ones((b, h, w), dtype=torch.bool, device=...

[View in documentation](modeling_maskformer.py_docs.md)

### `pair_wise_dice_loss`

Occurrences: 2

Context: ...s   # refactored from original implementation def pair_wise_dice_loss(inputs: Tensor, labels: Tensor) -> Tensor:     ""...

[View in documentation](modeling_maskformer.py_docs.md)

### `pair_wise_sigmoid_focal_loss`

Occurrences: 2

Context: ...s   # refactored from original implementation def pair_wise_sigmoid_focal_loss(inputs: Tensor, labels: Tensor, alpha: float = 0....

[View in documentation](modeling_maskformer.py_docs.md)

### `pixel_decoder_hidden_states`

Occurrences: 12

Context: ...er         model at the output of each stage.     pixel_decoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_maskformer.py_docs.md)

### `pixel_decoder_last_hidden_state`

Occurrences: 7

Context: ...e last stage of the encoder model (backbone).     pixel_decoder_last_hidden_state (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modeling_maskformer.py_docs.md)

### `pixel_embeddings`

Occurrences: 5

Context: ...e_features = pixel_level_module_output[0]         pixel_embeddings = pixel_level_module_output[1]          transform...

[View in documentation](modeling_maskformer.py_docs.md)

### `pixel_level_module`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.pixel_level_module = MaskFormerPixelLevelModule(config)         self...

[View in documentation](modeling_maskformer.py_docs.md)

### `pixel_level_module_output`

Occurrences: 5

Context: ...ght, width), device=pixel_values.device)          pixel_level_module_output = self.pixel_level_module(             pixel_valu...

[View in documentation](modeling_maskformer.py_docs.md)

### `pixel_mask`

Occurrences: 5

Context: ...      self,         pixel_values: Tensor,         pixel_mask: Optional[Tensor] = None,         output_hidden_s...

[View in documentation](modeling_maskformer.py_docs.md)

### `pixel_values`

Occurrences: 16

Context: ...le[torch.FloatTensor]] = None   def upsample_like(pixel_values: Tensor, like: Tensor, mode: str = "bilinear") ->...

[View in documentation](modeling_maskformer.py_docs.md)

### `pos_x`

Occurrences: 5

Context: ...ding_mode="floor") / self.num_pos_feats)          pos_x = x_embed[:, :, :, None] / dim_t         pos_y = ...

[View in documentation](modeling_maskformer.py_docs.md)

### `pos_y`

Occurrences: 5

Context: ...   pos_x = x_embed[:, :, :, None] / dim_t         pos_y = y_embed[:, :, :, None] / dim_t         pos_x = ...

[View in documentation](modeling_maskformer.py_docs.md)

### `position_embedder`

Occurrences: 2

Context: ...project = in_features != hidden_size         self.position_embedder = MaskFormerSinePositionEmbedding(num_pos_feats=h...

[View in documentation](modeling_maskformer.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...annels[-1], config=config         )          self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_maskformer.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...mentation`] or or     [`~MaskFormerImageProcessor.post_process_instance_segmentation`] or     [`~MaskFormerImageProcessor.post_process...

[View in documentation](modeling_maskformer.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 2

Context: ...segmentation`] or     [`~MaskFormerImageProcessor.post_process_panoptic_segmentation`] depending on the task. Please, see     [`~MaskF...

[View in documentation](modeling_maskformer.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...be directly passed to [`~MaskFormerImageProcessor.post_process_semantic_segmentation`] or or     [`~MaskFormerImageProcessor.post_proc...

[View in documentation](modeling_maskformer.py_docs.md)

### `pred_logits`

Occurrences: 5

Context: ...ted and ground truth labels.         """          pred_logits = class_queries_logits         batch_size, num_qu...

[View in documentation](modeling_maskformer.py_docs.md)

### `pred_logits_transposed`

Occurrences: 2

Context: ...d to permute pred_logits "b q c -> b c q"         pred_logits_transposed = pred_logits.transpose(1, 2)         loss_ce = c...

[View in documentation](modeling_maskformer.py_docs.md)

### `pred_mask`

Occurrences: 3

Context: ...terate through batch size         for pred_probs, pred_mask, target_mask, labels in zip(preds_probs, preds_ma...

[View in documentation](modeling_maskformer.py_docs.md)

### `pred_mask_flat`

Occurrences: 3

Context: ... spatial dimension "q h w -> q (h w)"             pred_mask_flat = pred_mask.flatten(1)  # [num_queries, height*wi...

[View in documentation](modeling_maskformer.py_docs.md)

### `pred_masks`

Occurrences: 7

Context: ...(batch_size * num_queries, height, width)         pred_masks = masks_queries_logits[src_idx]         # shape (...

[View in documentation](modeling_maskformer.py_docs.md)

### `pred_probs`

Occurrences: 4

Context: ...         # iterate through batch size         for pred_probs, pred_mask, target_mask, labels in zip(preds_prob...

[View in documentation](modeling_maskformer.py_docs.md)

### `predicted_panoptic_map`

Occurrences: 2

Context: ...rces" section in the MaskFormer docs)         >>> predicted_panoptic_map = result["segmentation"]         >>> list(predict...

[View in documentation](modeling_maskformer.py_docs.md)

### `predicted_semantic_map`

Occurrences: 2

Context: ...to image_processor for postprocessing         >>> predicted_semantic_map = image_processor.post_process_semantic_segmentat...

[View in documentation](modeling_maskformer.py_docs.md)

### `predictions_indices`

Occurrences: 2

Context: ...) for i, (src, _) in enumerate(indices)])         predictions_indices = torch.cat([src for (src, _) in indices])       ...

[View in documentation](modeling_maskformer.py_docs.md)

### `preds_masks`

Occurrences: 2

Context: ...     indices: list[tuple[np.array]] = []          preds_masks = masks_queries_logits         preds_probs = clas...

[View in documentation](modeling_maskformer.py_docs.md)

### `preds_probs`

Occurrences: 2

Context: ...       preds_masks = masks_queries_logits         preds_probs = class_queries_logits         # iterate through ...

[View in documentation](modeling_maskformer.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...hidden_states_original), -1, batch_size)          proj_shape = (batch_size * self.num_heads, -1, self.head_dim...

[View in documentation](modeling_maskformer.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import compile_compatible_method_lru_cache from ....

[View in documentation](modeling_maskformer.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_maskformer.py_docs.md)

### `queries_embedder`

Occurrences: 2

Context: ...ts=hidden_size // 2, normalize=True)         self.queries_embedder = nn.Embedding(config.decoder_config.num_queries,...

[View in documentation](modeling_maskformer.py_docs.md)

### `queries_embeddings`

Occurrences: 3

Context: ...     batch_size = image_features.shape[0]         queries_embeddings = self.queries_embedder.weight.unsqueeze(0).repea...

[View in documentation](modeling_maskformer.py_docs.md)

### `query_position_embeddings`

Occurrences: 9

Context: ...t_queries: Optional[torch.Tensor] = None,         query_position_embeddings: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_maskformer.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...ion_embeddings)          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_maskformer.py_docs.md)

### `raw_outputs`

Occurrences: 10

Context: ...ot None else self.config.use_return_dict          raw_outputs = self.model(             pixel_values,          ...

[View in documentation](modeling_maskformer.py_docs.md)

### `reduce`

Occurrences: 2

Context: ...ort PartialState     from accelerate.utils import reduce  if is_scipy_available():     from scipy.optimize...

[View in documentation](modeling_maskformer.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...    empty_weight[-1] = self.eos_coef         self.register_buffer("empty_weight", empty_weight)      def _max_by_ax...

[View in documentation](modeling_maskformer.py_docs.md)

### `requests`

Occurrences: 6

Context: ...     >>> from PIL import Image         >>> import requests          >>> # load MaskFormer fine-tuned on ADE2...

[View in documentation](modeling_maskformer.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ailable,     is_scipy_available,     logging,     requires_backends, ) from ...utils.backbone_utils import load_backb...

[View in documentation](modeling_maskformer.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...uts_embeds = torch.zeros_like(queries_embeddings, requires_grad=self.training)          # torch.export.export doe...

[View in documentation](modeling_maskformer.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...      if self.training:             inputs_embeds.requires_grad_(True)          batch_size, num_channels, height, ...

[View in documentation](modeling_maskformer.py_docs.md)

### `return_dict`

Occurrences: 29

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_maskformer.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...raw)          >>> inputs = image_processor(image, return_tensors="pt")          >>> # forward pass         >>> out...

[View in documentation](modeling_maskformer.py_docs.md)

### `returns`

Occurrences: 4

Context: ...""     MaskFormer's pixel level module output. It returns both the last and (optionally) the hidden states ...

[View in documentation](modeling_maskformer.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ..._t = self.temperature ** (2 * torch.div(dim_t, 2, rounding_mode="floor") / self.num_pos_feats)          pos_x = x...

[View in documentation](modeling_maskformer.py_docs.md)

### `scipy.optimize`

Occurrences: 1

Context: ... import reduce  if is_scipy_available():     from scipy.optimize import linear_sum_assignment  logger = logging.ge...

[View in documentation](modeling_maskformer.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...nal), -1, batch_size)         else:             # self_attention             key_states = self._shape(self.k_proj(...

[View in documentation](modeling_maskformer.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...    self.embed_dim = config.d_model          self.self_attn = DetrAttention(             embed_dim=self.embed...

[View in documentation](modeling_maskformer.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...dropout = config.activation_dropout          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.encod...

[View in documentation](modeling_maskformer.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_maskformer.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_size: int):         return tensor.vie...

[View in documentation](modeling_maskformer.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Attentions weights of...

[View in documentation](modeling_maskformer.py_docs.md)

### `should_project`

Occurrences: 2

Context: ..._size = config.decoder_config.hidden_size         should_project = in_features != hidden_size         self.positio...

[View in documentation](modeling_maskformer.py_docs.md)

### `sigmoid_focal_loss`

Occurrences: 3

Context: ...s   # refactored from original implementation def sigmoid_focal_loss(     inputs: Tensor, labels: Tensor, num_masks: i...

[View in documentation](modeling_maskformer.py_docs.md)

### `source_len`

Occurrences: 11

Context: ..._states = value_states.view(*proj_shape)          source_len = key_states.size(1)          attn_weights = torc...

[View in documentation](modeling_maskformer.py_docs.md)

### `spatial_position_embeddings`

Occurrences: 4

Context: ...ue_states: Optional[torch.Tensor] = None,         spatial_position_embeddings: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_maskformer.py_docs.md)

### `src_idx`

Occurrences: 2

Context: ...nd truth               masks.         """         src_idx = self._get_predictions_permutation_indices(indic...

[View in documentation](modeling_maskformer.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask = _prepare_4d...

[View in documentation](modeling_maskformer.py_docs.md)

### `stacked_transformer_decoder_outputs`

Occurrences: 3

Context: ...   if self.config.use_auxiliary_loss:             stacked_transformer_decoder_outputs = torch.stack(outputs.transformer_decoder_hidden_...

[View in documentation](modeling_maskformer.py_docs.md)

### `target_classes`

Occurrences: 4

Context: ...      # shape = (batch_size, num_queries)         target_classes = torch.full(             (batch_size, num_querie...

[View in documentation](modeling_maskformer.py_docs.md)

### `target_classes_o`

Occurrences: 2

Context: ...      # shape = (batch_size, num_queries)         target_classes_o = torch.cat([target[j] for target, (_, j) in zip(...

[View in documentation](modeling_maskformer.py_docs.md)

### `target_indices`

Occurrences: 2

Context: ...) for i, (_, tgt) in enumerate(indices)])         target_indices = torch.cat([tgt for (_, tgt) in indices])       ...

[View in documentation](modeling_maskformer.py_docs.md)

### `target_len`

Occurrences: 16

Context: ... key_value_states is not None         batch_size, target_len, embed_dim = hidden_states.size()          # add ...

[View in documentation](modeling_maskformer.py_docs.md)

### `target_mask`

Occurrences: 5

Context: ...ugh batch size         for pred_probs, pred_mask, target_mask, labels in zip(preds_probs, preds_masks, mask_lab...

[View in documentation](modeling_maskformer.py_docs.md)

### `target_mask_flat`

Occurrences: 3

Context: ...me for target_mask "c h w -> c (h w)"             target_mask_flat = target_mask[:, 0].flatten(1)  # [num_total_labe...

[View in documentation](modeling_maskformer.py_docs.md)

### `target_masks`

Occurrences: 8

Context: ...k the targets to the num_labels dimension         target_masks, _ = self._pad_images_to_max_in_batch(mask_labels...

[View in documentation](modeling_maskformer.py_docs.md)

### `target_sizes`

Occurrences: 2

Context: ...s_semantic_segmentation(         ...     outputs, target_sizes=[(image.height, image.width)]         ... )[0]   ...

[View in documentation](modeling_maskformer.py_docs.md)

### `tgt_idx`

Occurrences: 2

Context: ..._predictions_permutation_indices(indices)         tgt_idx = self._get_targets_permutation_indices(indices) ...

[View in documentation](modeling_maskformer.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...     encoder_attention_mask, inputs_embeds.dtype, tgt_len=input_shape[-1]             )          # optional...

[View in documentation](modeling_maskformer.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask ...

[View in documentation](modeling_maskformer.py_docs.md)

### `the_list`

Occurrences: 3

Context: ...eight", empty_weight)      def _max_by_axis(self, the_list: list[list[int]]) -> list[int]:         maxes = t...

[View in documentation](modeling_maskformer.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ... = MaskFormerSwinConfig.from_dict(backbone_config.to_dict())             backbone_config.out_features = ["s...

[View in documentation](modeling_maskformer.py_docs.md)

### `torch`

Occurrences: 183

Context: ...import Optional, Union  import numpy as np import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_maskformer.py_docs.md)

### `transformer_decoder_hidden_states`

Occurrences: 14

Context: ...   decoder model at the output of each stage.     transformer_decoder_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_maskformer.py_docs.md)

### `transformer_decoder_last_hidden_state`

Occurrences: 10

Context: ... last stage of the pixel decoder model (FPN).     transformer_decoder_last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_maskformer.py_docs.md)

### `transformer_module`

Occurrences: 2

Context: ...= MaskFormerPixelLevelModule(config)         self.transformer_module = MaskFormerTransformerModule(             in_fea...

[View in documentation](modeling_maskformer.py_docs.md)

### `transformer_module_output`

Occurrences: 4

Context: ...mbeddings = pixel_level_module_output[1]          transformer_module_output = self.transformer_module(image_features, output_...

[View in documentation](modeling_maskformer.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...uxiliary decoding losses.     """ ) # Copied from transformers.models.detr.modeling_detr.DetrDecoderOutput class...

[View in documentation](modeling_maskformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrAttention`

Occurrences: 1

Context: ...   return loss / height_and_width   # Copied from transformers.models.detr.modeling_detr.DetrAttention class DetrAttention(nn.Module):     """     Multi...

[View in documentation](modeling_maskformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrDecoderLayer`

Occurrences: 1

Context: ...ttn_output, attn_weights_reshaped   # Copied from transformers.models.detr.modeling_detr.DetrDecoderLayer class DetrDecoderLayer(GradientCheckpointingLayer...

[View in documentation](modeling_maskformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrDecoderOutput`

Occurrences: 1

Context: ...uxiliary decoding losses.     """ ) # Copied from transformers.models.detr.modeling_detr.DetrDecoderOutput class DetrDecoderOutput(BaseModelOutputWithCrossA...

[View in documentation](modeling_maskformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import dataclass from numbers import Number from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_maskformer.py_docs.md)

### `upsample_like`

Occurrences: 1

Context: ...: Optional[tuple[torch.FloatTensor]] = None   def upsample_like(pixel_values: Tensor, like: Tensor, mode: str = "...

[View in documentation](modeling_maskformer.py_docs.md)

### `use_auxiliary_loss`

Occurrences: 4

Context: ... torch.Tensor]`, *optional*):                 if `use_auxiliary_loss` was set to `true` in [`MaskFormerConfig`], then ...

[View in documentation](modeling_maskformer.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if inputs_embeds is not None:           ...

[View in documentation](modeling_maskformer.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_maskformer.py_docs.md)

### `value_states`

Occurrences: 5

Context: ...oj(key_value_states), -1, batch_size)             value_states = self._shape(self.v_proj(key_value_states_origin...

[View in documentation](modeling_maskformer.py_docs.md)

### `weight_dict`

Occurrences: 9

Context: ...     matcher: MaskFormerHungarianMatcher,         weight_dict: dict[str, float],         eos_coef: float,     )...

[View in documentation](modeling_maskformer.py_docs.md)

### `when`

Occurrences: 29

Context: ...them     gone through a layernorm. This is useful when training the model with auxiliary decoding losses...

[View in documentation](modeling_maskformer.py_docs.md)

### `with_pos_embed`

Occurrences: 3

Context: ...f.head_dim).transpose(1, 2).contiguous()      def with_pos_embed(self, tensor: torch.Tensor, object_queries: Optio...

[View in documentation](modeling_maskformer.py_docs.md)

### `world_size`

Occurrences: 3

Context: ..._masks, dtype=torch.float, device=device)         world_size = 1         if is_accelerate_available():        ...

[View in documentation](modeling_maskformer.py_docs.md)

### `x_embed`

Occurrences: 5

Context: ...ype)         y_embed = not_mask.cumsum(1)         x_embed = not_mask.cumsum(2)         if self.normalize:  ...

[View in documentation](modeling_maskformer.py_docs.md)

### `xavier_std`

Occurrences: 6

Context: ...f _init_weights(self, module: nn.Module):         xavier_std = self.config.init_xavier_std         std = self....

[View in documentation](modeling_maskformer.py_docs.md)

### `xavier_uniform_`

Occurrences: 5

Context: ...nput_projection is not None:                 init.xavier_uniform_(module.input_projection.weight, gain=xavier_std) ...

[View in documentation](modeling_maskformer.py_docs.md)

### `y_embed`

Occurrences: 5

Context: ...ool)         not_mask = (~mask).to(dtype)         y_embed = not_mask.cumsum(1)         x_embed = not_mask.c...

[View in documentation](modeling_maskformer.py_docs.md)

### `zeros_like`

Occurrences: 3

Context: ... cross_entropy_loss_neg = criterion(inputs, torch.zeros_like(inputs))      focal_neg = (prob**gamma) * cross_e...

[View in documentation](modeling_maskformer.py_docs.md)

