# Keywords: modeling_grounding_dino.py

**File**: `src/transformers/models/grounding_dino/modeling_grounding_dino.py`
**Keywords extracted**: 529

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...file_utils import ModelOutput, is_timm_av...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `AutoBackbone`

Occurrences: 1

Context: ... """     Convolutional backbone, using either the AutoBackbone API or one from the timm library.      nn.BatchNo...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `AutoModel`

Occurrences: 5

Context: ...one_utils import load_backbone from ..auto import AutoModel from .configuration_grounding_dino import Groundi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `AutoModelForZeroShotObjectDetection`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForZeroShotObjectDetection          >>> model_id = "IDEA-Research/grounding-...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoProcessor, AutoModel         >>> from PIL import Image     ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... it.              Indices can be obtained using [`AutoTokenizer`]. See [`BertTokenizer.__call__`] for details.   ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `BaseModelOutput`

Occurrences: 1

Context: ...s of the GroundingDinoEncoder. This class extends BaseModelOutput, due to:     - vision and text last hidden states...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 1

Context: ...inoDecoder. This class adds two attributes to     BaseModelOutputWithCrossAttentions, namely:     - a stacked tensor of intermediate d...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->GroundingDino class GroundingDinoDropP...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`BertTokenizer.__call__`] for details.         token_type_ids (`...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `BoolTensor`

Occurrences: 15

Context: ...atTensor,         attention_masks: Optional[torch.BoolTensor] = None,         position_embeddings: Optional[to...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `DeformableDetr`

Occurrences: 1

Context: ....DeformableDetrMultiscaleDeformableAttention with DeformableDetr->GroundingDino, Deformable DETR->Grounding DINO c...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `DeformableDetrMultiscaleDeformableAttention`

Occurrences: 1

Context: ...s.models.deformable_detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention with DeformableDetr->GroundingDino, Deformable DE...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `DetrConvEncoder`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrConvEncoder.forward with Detr->GroundingDino     def forward(...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `DetrConvModel`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrConvModel with Detr->GroundingDino class GroundingDinoConvM...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `FloatTensor`

Occurrences: 148

Context: ...:     r"""     intermediate_hidden_states (`torch.FloatTensor` of shape `(batch_size, config.decoder_layers, nu...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDino`

Occurrences: 6

Context: ...tr.modeling_detr.DetrFrozenBatchNorm2d with Detr->GroundingDino class GroundingDinoFrozenBatchNorm2d(nn.Module): ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoBiMultiHeadAttention`

Occurrences: 3

Context: ...  return hidden_states, attention_weights   class GroundingDinoBiMultiHeadAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoConfig`

Occurrences: 11

Context: ...toModel from .configuration_grounding_dino import GroundingDinoConfig   if is_timm_available():     from timm import cr...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoContrastiveEmbedding`

Occurrences: 3

Context: ...oss_attn_weights)          return outputs   class GroundingDinoContrastiveEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoConvEncoder`

Occurrences: 2

Context: ...0:             replace_batch_norm(module)   class GroundingDinoConvEncoder(nn.Module):     """     Convolutional backbone, u...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoConvModel`

Occurrences: 2

Context: ...detr.DetrConvModel with Detr->GroundingDino class GroundingDinoConvModel(nn.Module):     """     This module adds 2D posit...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoDecoder`

Occurrences: 4

Context: ...ustom_intro="""     Base class for outputs of the GroundingDinoDecoder. This class adds two attributes to     BaseModelO...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoDecoderLayer`

Occurrences: 3

Context: ... (context_layer,)          return outputs   class GroundingDinoDecoderLayer(nn.Module):     def __init__(self, config: Ground...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoDecoderOutput`

Occurrences: 2

Context: ...of intermediate reference points.     """ ) class GroundingDinoDecoderOutput(ModelOutput):     r"""     intermediate_hidden_st...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoDeformableLayer`

Occurrences: 2

Context: ... vision_attn), (text_features, text_attn)   class GroundingDinoDeformableLayer(nn.Module):     def __init__(self, config: Ground...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoDropPath`

Occurrences: 2

Context: ..._beit.BeitDropPath with Beit->GroundingDino class GroundingDinoDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoEncoder`

Occurrences: 3

Context: ...ustom_intro="""     Base class for outputs of the GroundingDinoEncoder. This class extends BaseModelOutput, due to:     ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoEncoderLayer`

Occurrences: 4

Context: ...t encoder (AutoModel based on text_config) within GroundingDinoEncoderLayer          Args:             hidden_states (`torch....

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoEncoderOutput`

Occurrences: 6

Context: ...d text intermediate hidden states     """ ) class GroundingDinoEncoderOutput(ModelOutput):     r"""     last_hidden_state_visi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoForObjectDetection`

Occurrences: 3

Context: ...string(     custom_intro="""     Output type of [`GroundingDinoForObjectDetection`].     """ ) class GroundingDinoObjectDetectionOu...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoFrozenBatchNorm2d`

Occurrences: 4

Context: ...rFrozenBatchNorm2d with Detr->GroundingDino class GroundingDinoFrozenBatchNorm2d(nn.Module):     """     BatchNorm2d where the bat...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoFusionLayer`

Occurrences: 3

Context: ...str:         return f"p={self.drop_prob}"   class GroundingDinoFusionLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoLearnedPositionEmbedding`

Occurrences: 3

Context: ...3).permute(0, 3, 1, 2)         return pos   class GroundingDinoLearnedPositionEmbedding(nn.Module):     """     This module learns positi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoMLPPredictionHead`

Occurrences: 5

Context: ...ule.padding_idx])         elif isinstance(module, GroundingDinoMLPPredictionHead):             init.constant_(module.layers[-1].we...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoModel`

Occurrences: 4

Context: ... attention mask is (precomputed for all layers in GroundingDinoModel forward() function)             attention_scores ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoModelOutput`

Occurrences: 2

Context: ...nding DINO encoder-decoder model.     """ ) class GroundingDinoModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoMultiheadAttention`

Occurrences: 4

Context: ...      super().__init__()         self.self_attn = GroundingDinoMultiheadAttention(             config, num_attention_heads=config.e...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoMultiscaleDeformableAttention`

Occurrences: 5

Context: ...undingDino, Deformable DETR->Grounding DINO class GroundingDinoMultiscaleDeformableAttention(nn.Module):     """     Multiscale deformable att...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoObjectDetectionOutput`

Occurrences: 2

Context: ...roundingDinoForObjectDetection`].     """ ) class GroundingDinoObjectDetectionOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoPreTrainedModel`

Occurrences: 6

Context: ...        return new_output   @auto_docstring class GroundingDinoPreTrainedModel(PreTrainedModel):     config: GroundingDinoConfig...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoProcessor`

Occurrences: 1

Context: ...garding         possible padding). You can use [`~GroundingDinoProcessor.post_process_grounded_object_detection`] to retri...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoSinePositionEmbedding`

Occurrences: 2

Context: ...ture_map.dtype))          return out, pos   class GroundingDinoSinePositionEmbedding(nn.Module):     """     This is a more standard v...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroundingDinoTextEnhancerLayer`

Occurrences: 2

Context: ...         return output, attention_weights   class GroundingDinoTextEnhancerLayer(nn.Module):     """Vanilla Transformer with text ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `GroupNorm`

Occurrences: 4

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.ones_(module.weight)         ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2024 IDEA Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `Image`

Occurrences: 6

Context: ...orch.FloatTensor, torch.FloatTensor]]:         """Image-to-text and text-to-image cross-attention        ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `LayerNorm`

Occurrences: 13

Context: ...fig.d_model)          self.layer_norm_before = nn.LayerNorm(config.d_model, config.layer_norm_eps)         se...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `LongTensor`

Occurrences: 22

Context: ...g boxes in the first stage.     input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `ModelOutput`

Occurrences: 7

Context: ...tivations import ACT2FN from ...file_utils import ModelOutput, is_timm_available, requires_backends from ...int...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `ModuleList`

Occurrences: 7

Context: ...dropout = config.dropout         self.layers = nn.ModuleList([GroundingDinoEncoderLayer(config) for _ in range...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `MultiScaleDeformableAttention`

Occurrences: 4

Context: ..._logger(__name__)   @use_kernel_forward_from_hub("MultiScaleDeformableAttention") # Copied from transformers.models.deformable_de...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `MultiheadAttention`

Occurrences: 1

Context: ...n.Module):     """Equivalent implementation of nn.MultiheadAttention with `batch_first=True`."""      def __init__(sel...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `Optional`

Occurrences: 93

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...el_forward_from_hub from ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...uti...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Grounding DINO model."""  import math import warn...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `Tensor`

Occurrences: 88

Context: ...import torch.nn.functional as F from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `ValueError`

Occurrences: 13

Context: ...config.model_type         else:             raise ValueError("Either `backbone` or `backbone_config` should be...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `__init__`

Occurrences: 40

Context: ...snet[18,34,50,101] produce nans.     """      def __init__(self, n):         super().__init__()         self...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...= ["image", "text"]      @torch.no_grad()     def _init_weights(self, module):         std = self.config.init_std...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `_load_from_state_dict`

Occurrences: 2

Context: ...ter_buffer("running_var", torch.ones(n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `_reshape`

Occurrences: 5

Context: ...nn.Linear(self.embed_dim, self.text_dim)      def _reshape(self, tensor: torch.Tensor, seq_len: int, batch_s...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `_set_gradient_checkpointing`

Occurrences: 1

Context: ...        init.normal_(module.level_embed)      def _set_gradient_checkpointing(self, module, value=False):         if isinstance...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `activation_function`

Occurrences: 3

Context: ...orm_eps)          self.activation = ACT2FN[config.activation_function]         self.num_heads = config.encoder_attentio...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `add_pooling_layer`

Occurrences: 1

Context: ...kbone = AutoModel.from_config(config.text_config, add_pooling_layer=False)         self.text_projection = nn.Linear(c...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `adds`

Occurrences: 2

Context: ...r outputs of the GroundingDinoDecoder. This class adds two attributes to     BaseModelOutputWithCrossAtt...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...            padding_mode="zeros",                 align_corners=False,             )             sampling_value_l...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `all_attn_deformable`

Occurrences: 3

Context: ..._text = () if output_attentions else None         all_attn_deformable = () if output_attentions else None         for i...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `all_attn_enhanced_text`

Occurrences: 3

Context: ...ision = () if output_attentions else None         all_attn_enhanced_text = () if output_attentions else None         all_a...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `all_attn_fused_text`

Occurrences: 3

Context: ...attns = () if output_attentions else None         all_attn_fused_text = () if output_attentions else None         all_a...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `all_attn_fused_vision`

Occurrences: 3

Context: ..._text = () if output_attentions else None         all_attn_fused_vision = () if output_attentions else None         all_a...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `all_attns`

Occurrences: 8

Context: ...es = () if output_hidden_states else None         all_attns = () if output_attentions else None         all_a...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `all_cross_attns_text`

Occurrences: 3

Context: ...oder_hidden_states is not None) else None         all_cross_attns_text = () if (output_attentions and text_encoder_hidde...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `all_cross_attns_vision`

Occurrences: 3

Context: ...attns = () if output_attentions else None         all_cross_attns_vision = () if (output_attentions and vision_encoder_hid...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...g.hidden_size / num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...= inputs_embeds          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_a...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `as_tensor`

Occurrences: 1

Context: ..._embed_flatten, 1)         spatial_shapes = torch.as_tensor(spatial_shapes_list, dtype=torch.long, device=sou...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `as_two_stage`

Occurrences: 1

Context: ...nsor` of shape `(batch_size, num_queries, 4)` is `as_two_stage` else `(batch_size, num_queries, 2)` or , *option...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...n_size)          self.dropout = nn.Dropout(config.attention_dropout)      def forward(         self,         queries:...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...ttention_heads = num_attention_heads         self.attention_head_size = int(config.hidden_size / num_attention_heads)  ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attention_mask`

Occurrences: 37

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attention_mask_text`

Occurrences: 4

Context: ...ision: Optional[torch.BoolTensor] = None,         attention_mask_text: Optional[torch.BoolTensor] = None,     ) -> tupl...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attention_mask_vision`

Occurrences: 4

Context: ...        text_features: torch.FloatTensor,         attention_mask_vision: Optional[torch.BoolTensor] = None,         atten...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attention_masks`

Occurrences: 14

Context: ...        hidden_states: torch.FloatTensor,         attention_masks: Optional[torch.BoolTensor] = None,         posit...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...embed(hidden_states, position_embeddings)         attention_output, attention_weights = self.self_attn(             ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attention_weights`

Occurrences: 16

Context: ...nsor,         sampling_locations: Tensor,         attention_weights: Tensor,         im2col_step: int,     ):        ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...        src_len = text_key_states.size(1)         attn_weights = torch.bmm(vision_query_states, text_key_states....

[View in documentation](modeling_grounding_dino.py_docs.md)

### `attn_weights_transposed`

Occurrences: 3

Context: ...amp(attn_weights, min=-50000, max=50000)          attn_weights_transposed = attn_weights.transpose(1, 2)         text_attn_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...ytorch_utils import meshgrid from ...utils import auto_docstring, logging from ...utils.backbone_utils import load...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `auxiliary_loss`

Occurrences: 1

Context: ...when auxiliary losses are activated (i.e. `config.auxiliary_loss` is set to `True`)         and labels are provide...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `auxiliary_outputs`

Occurrences: 10

Context: ...ieve the         unnormalized bounding boxes.     auxiliary_outputs (`list[Dict]`, *optional*):         Optional, onl...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ..._model_type = config.backbone         elif config.backbone_config is not None:             backbone_model_type = co...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ...     features_only=True,                 **config.backbone_kwargs,             )         else:             backbone...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `backbone_model_type`

Occurrences: 4

Context: ...kbone else self.model.channels         )          backbone_model_type = None         if config.backbone is not None:   ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import load_backbone from ..auto import AutoModel...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...rainedModel):     config: GroundingDinoConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...ent implementation of nn.MultiheadAttention with `batch_first=True`."""      def __init__(self, config, num_att...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `batch_size`

Occurrences: 150

Context: ... Tensor,         im2col_step: int,     ):         batch_size, _, num_heads, hidden_dim = value.shape         _...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `bbox_embed`

Occurrences: 15

Context: ...ment as in two-stage Deformable DETR         self.bbox_embed = None         self.class_embed = None         se...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `build_label_maps`

Occurrences: 2

Context: ...m_layers - 1 else layer(x)         return x   def build_label_maps(logits: torch.FloatTensor, input_ids: torch.LongT...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `build_position_encoding`

Occurrences: 2

Context: ...alues.shape[0], 1, 1, 1)         return pos   def build_position_encoding(config):     if config.position_embedding_type ==...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `build_text_mask`

Occurrences: 2

Context: ...maps += (label_map,)      return label_maps   def build_text_mask(logits, attention_mask):     """     Create text_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `center_x`

Occurrences: 1

Context: ...oxes coordinates for all queries, represented as (center_x, center_y, width, height). These         values a...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `center_y`

Occurrences: 1

Context: ...inates for all queries, represented as (center_x, center_y, width, height). These         values are normali...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...torch.isnan(hidden_states).any():                 clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `class_embed`

Occurrences: 5

Context: ... DETR         self.bbox_embed = None         self.class_embed = None         self.query_scale = None          #...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `class_labels`

Occurrences: 1

Context: ...ining at least the             following 2 keys: 'class_labels' and 'boxes' (the class labels and bounding boxes...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `column_embeddings`

Occurrences: 3

Context: ...gs = nn.Embedding(50, embedding_dim)         self.column_embeddings = nn.Embedding(50, embedding_dim)      def forwar...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `configuration_grounding_dino`

Occurrences: 1

Context: ... load_backbone from ..auto import AutoModel from .configuration_grounding_dino import GroundingDinoConfig   if is_timm_available...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `context_layer`

Occurrences: 10

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `conv_encoder`

Occurrences: 6

Context: ...lutional encoder.     """      def __init__(self, conv_encoder, position_embedding):         super().__init__() ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `create_custom_forward`

Occurrences: 2

Context: ...kpointing and self.training:                  def create_custom_forward(module):                     def custom_forward(*...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `create_model`

Occurrences: 2

Context: ...ig   if is_timm_available():     from timm import create_model   logger = logging.get_logger(__name__)   @use_ke...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ... hidden_states          # Cross-Attention         cross_attn_weights = None         hidden_states, cross_attn_weights ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `current_position`

Occurrences: 4

Context: ...nc_output.shape[0]         proposals = []         current_position = 0         for level, (height, width) in enumera...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `custom_forward`

Occurrences: 2

Context: ...e_custom_forward(module):                     def custom_forward(*inputs):                         return module(*...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `custom_intro`

Occurrences: 6

Context: ...2).contiguous()   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of the GroundingDi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `d_model`

Occurrences: 56

Context: ...().__init__()         self.embedding_dim = config.d_model // 2         self.temperature = config.positional...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... DINO model."""  import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `decoder_attention_heads`

Occurrences: 4

Context: ...iheadAttention(config, num_attention_heads=config.decoder_attention_heads)          self.dropout = config.dropout         s...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     decoder_attentions: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `decoder_bbox_embed_share`

Occurrences: 2

Context: ...stage_bbox_embed_share                 and config.decoder_bbox_embed_share                 and self.decoder.bbox_embed is no...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ...ce_points: Optional[torch.FloatTensor] = None     decoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...n_mask * torch.finfo(dtype).min          for idx, decoder_layer in enumerate(self.layers):             num_coordi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `decoder_layers`

Occurrences: 10

Context: ...`torch.FloatTensor` of shape `(batch_size, config.decoder_layers, num_queries, hidden_size)`):         Stacked int...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `decoder_n_points`

Occurrences: 1

Context: ...oder_attention_heads,             n_points=config.decoder_n_points,         )         self.encoder_attn_layer_norm =...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `decoder_outputs`

Occurrences: 8

Context: ...init_reference_points = reference_points          decoder_outputs = self.decoder(             inputs_embeds=target,...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `default_dtype`

Occurrences: 2

Context: ...(module.sampling_offsets.weight, 0.0)             default_dtype = torch.get_default_dtype()             thetas = ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `deformable_detr`

Occurrences: 2

Context: ...ableAttention") # Copied from transformers.models.deformable_detr.modeling_deformable_detr.MultiScaleDeformableAtte...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `deformable_layer`

Occurrences: 2

Context: ...r = GroundingDinoFusionLayer(config)         self.deformable_layer = GroundingDinoDeformableLayer(config)      def g...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `delimiter_token_masks`

Occurrences: 3

Context: ...ECIAL_TOKENS + [0], device=input_ids.device)      delimiter_token_masks = torch.isin(input_ids, delimiter_tokens)     lab...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `delimiter_tokens`

Occurrences: 2

Context: ...Add [PAD] token to the list of special tokens     delimiter_tokens = torch.tensor(SPECIAL_TOKENS + [0], device=input...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `delta_bbox`

Occurrences: 6

Context: ... coordinates (bbox regression branch)             delta_bbox = self.encoder_output_bbox_embed(object_query_emb...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `delta_t`

Occurrences: 2

Context: ...t(text_features)         (delta_v, vision_attn), (delta_t, text_attn) = self.attn(             vision_featu...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `delta_v`

Occurrences: 2

Context: ...es = self.layer_norm_text(text_features)         (delta_v, vision_attn), (delta_t, text_attn) = self.attn( ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `dict_outputs`

Occurrences: 2

Context: ...t is not None)             return output          dict_outputs = GroundingDinoObjectDetectionOutput(            ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `dim_per_head`

Occurrences: 5

Context: ...g.d_model} and {num_heads}"             )         dim_per_head = config.d_model // num_heads         # check if ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `dim_t`

Occurrences: 9

Context: ... (x_embed[:, :, -1:] + eps) * self.scale          dim_t = torch.arange(self.embedding_dim, dtype=torch.fl...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `disable_custom_kernels`

Occurrences: 2

Context: ...ear(config.d_model, config.d_model)          self.disable_custom_kernels = config.disable_custom_kernels      def with_pos...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `drop_path`

Occurrences: 9

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `embed`

Occurrences: 1

Context: ...l.decoder.class_embed = self.class_embed  # class embed has no weights so nothing to tie         self.mod...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `embed_dim`

Occurrences: 30

Context: ...:             raise ValueError(                 f"embed_dim (d_model) must be divisible by num_heads, but got...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `embedding_dim`

Occurrences: 6

Context: ... config):         super().__init__()         self.embedding_dim = config.d_model // 2         self.temperature = ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `embedding_init_target`

Occurrences: 2

Context: ...g.hidden_size, config.d_model)          if config.embedding_init_target or not config.two_stage:             self.query_p...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `enc_output`

Occurrences: 10

Context: ...))          if config.two_stage:             self.enc_output = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `enc_output_norm`

Occurrences: 2

Context: ...(config.d_model, config.d_model)             self.enc_output_norm = nn.LayerNorm(config.d_model, config.layer_norm_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `enc_outputs`

Occurrences: 4

Context: ...ormable)          if not return_dict:             enc_outputs = [vision_features, text_features, encoder_vision...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `enc_outputs_class`

Occurrences: 12

Context: ...ed average in the         bi-attention heads.     enc_outputs_class (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `enc_outputs_coord_logits`

Occurrences: 12

Context: ...ion (i.e. foreground and         background).     enc_outputs_coord_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `enc_text_hidden_state`

Occurrences: 2

Context: ...e 0) + (1 if output_hidden_states else 0)         enc_text_hidden_state = outputs.encoder_last_hidden_state_text if retur...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoded`

Occurrences: 1

Context: ...    """Generate the encoder output proposals from encoded enc_output.          Args:             enc_output...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder`

Occurrences: 34

Context: ...tes at the output of the last layer of the vision encoder.     last_hidden_state_text (`torch.FloatTensor` ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_attention_heads`

Occurrences: 4

Context: ...n(             config, num_attention_heads=config.encoder_attention_heads // 2         )          # Implementation of Feedf...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_attention_mask`

Occurrences: 3

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         position_embeddings: Optional[torch...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_attentions`

Occurrences: 6

Context: ...ach layer plus the initial embedding outputs.     encoder_attentions (`tuple(tuple(torch.FloatTensor))`, *optional*, r...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm_eps)         # cross-attention         self.encoder_attn = GroundingDinoMultiscaleDeformableAttention(    ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...s=config.decoder_n_points,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim, config.layer_norm_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_attn_text`

Occurrences: 2

Context: ..._eps)         # cross-attention text         self.encoder_attn_text = GroundingDinoMultiheadAttention(             co...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_attn_text_layer_norm`

Occurrences: 2

Context: ...ig.decoder_attention_heads         )         self.encoder_attn_text_layer_norm = nn.LayerNorm(self.embed_dim, config.layer_norm_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 5

Context: ...      self.fc1 = nn.Linear(config.d_model, config.encoder_ffn_dim // 2)         self.fc2 = nn.Linear(config.encoder...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_hidden_states`

Occurrences: 5

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_last_hidden_state_text`

Occurrences: 8

Context: ...f the last layer of the encoder of the model.     encoder_last_hidden_state_text (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_last_hidden_state_vision`

Occurrences: 7

Context: ...ference points of each layer of the decoder).     encoder_last_hidden_state_vision (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... () if output_attentions else None         for i, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* deformable attention layers. Each layer is a    ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_logits`

Occurrences: 12

Context: ...ounding boxes coordinates in the first stage.     encoder_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_n_points`

Occurrences: 1

Context: ...s=config.encoder_attention_heads, n_points=config.encoder_n_points         )         self.self_attn_layer_norm = nn....

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_output_bbox_embed`

Occurrences: 3

Context: ...d is not None             ):                 self.encoder_output_bbox_embed = self.decoder.bbox_embed             else:      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_output_class_embed`

Occurrences: 3

Context: ... num_layers=3                 )              self.encoder_output_class_embed = GroundingDinoContrastiveEmbedding(config)      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_outputs`

Occurrences: 24

Context: ...     pixel_mask: Optional[Tensor] = None,         encoder_outputs=None,         output_attentions=None,         out...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_pred_boxes`

Occurrences: 12

Context: ...s` scoring bounding boxes in the first stage.     encoder_pred_boxes (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_text_hidden_states`

Occurrences: 7

Context: ...ach layer plus the initial embedding outputs.     encoder_text_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_text_states`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         encoder_text_states = () if output_hidden_states else None         al...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_vision_hidden_states`

Occurrences: 7

Context: ...f the last layer of the encoder of the model.     encoder_vision_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `encoder_vision_states`

Occurrences: 5

Context: ...d_ratios, device=vision_features.device)          encoder_vision_states = () if output_hidden_states else None         en...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `error_msgs`

Occurrences: 2

Context: ..._metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix +...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `exchange_xy`

Occurrences: 5

Context: ...m_pos_feats: int = 128, temperature: int = 10000, exchange_xy: bool = True ) -> Tensor:     """     Generate si...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `extends`

Occurrences: 1

Context: ...r outputs of the GroundingDinoEncoder. This class extends BaseModelOutput, due to:     - vision and text la...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `feature_info`

Occurrences: 1

Context: ...rmediate_channel_sizes = (             self.model.feature_info.channels() if config.use_timm_backbone else self....

[View in documentation](modeling_grounding_dino.py_docs.md)

### `feature_map`

Occurrences: 8

Context: ...alues).feature_maps          out = []         for feature_map in features:             # downsample pixel_mask ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `feature_maps`

Occurrences: 8

Context: ...g.use_timm_backbone else self.model(pixel_values).feature_maps          out = []         for feature_map in feat...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...d=config.use_pretrained_backbone,                 features_only=True,                 **config.backbone_kwargs,  ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `file_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...file_utils import ModelOutput, is_timm_available, requires_b...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim, config.layer_norm_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `forward`

Occurrences: 24

Context: ...MultiScaleDeformableAttention(nn.Module):     def forward(         self,         value: Tensor,         val...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `freeze_backbone`

Occurrences: 1

Context: ...um_queries, 4)          self.post_init()      def freeze_backbone(self):         for name, param in self.backbone.c...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `from`

Occurrences: 41

Context: ...nding DINO model."""  import math import warnings from dataclasses import dataclass from typing import O...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...t backbone         self.text_backbone = AutoModel.from_config(config.text_config, add_pooling_layer=False)     ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...= "a cat."          >>> processor = AutoProcessor.from_pretrained("IDEA-Research/grounding-dino-tiny")         >>> ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `fusion_dropout`

Occurrences: 1

Context: ...der_attention_heads // 2         dropout = config.fusion_dropout          self.embed_dim = embed_dim         self....

[View in documentation](modeling_grounding_dino.py_docs.md)

### `fusion_droppath`

Occurrences: 1

Context: ...    super().__init__()         drop_path = config.fusion_droppath          # pre layer norm         self.layer_norm...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `fusion_layer`

Occurrences: 2

Context: ...oundingDinoTextEnhancerLayer(config)         self.fusion_layer = GroundingDinoFusionLayer(config)         self.d...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `generate_encoder_output_proposals`

Occurrences: 2

Context: ..._height], -1)         return valid_ratio      def generate_encoder_output_proposals(self, enc_output, padding_mask, spatial_shapes): ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `generate_masks_with_special_tokens_and_transfer_map`

Occurrences: 2

Context: ...d ? SPECIAL_TOKENS = [101, 102, 1012, 1029]   def generate_masks_with_special_tokens_and_transfer_map(input_ids: torch.LongTensor) -> tuple[Tensor, Ten...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...ts.weight, 0.0)             default_dtype = torch.get_default_dtype()             thetas = torch.arange(module.n_head...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from timm import create_model   logger = logging.get_logger(__name__)   @use_kernel_forward_from_hub("MultiSc...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `get_reference_points`

Occurrences: 2

Context: ...      self.post_init()      @staticmethod     def get_reference_points(spatial_shapes, valid_ratios, device):         ""...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `get_sine_pos_embed`

Occurrences: 4

Context: ...oundingdino/models/GroundingDINO/utils.py#L24 def get_sine_pos_embed(     pos_tensor: torch.Tensor, num_pos_feats: int...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `get_text_position_embeddings`

Occurrences: 2

Context: ...r = GroundingDinoDeformableLayer(config)      def get_text_position_embeddings(         self,         text_features: Tensor,    ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `get_valid_ratio`

Occurrences: 2

Context: ...:             param.requires_grad_(True)      def get_valid_ratio(self, mask):         """Get the valid ratio of al...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...module, GroundingDinoDecoder):             module.gradient_checkpointing = value   class GroundingDinoEncoder(GroundingDin...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `grid_init`

Occurrences: 6

Context: ...ath.pi / module.n_heads             )             grid_init = torch.stack([thetas.cos(), thetas.sin()], -1)  ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `grid_sample`

Occurrences: 1

Context: ...nts             sampling_value_l_ = nn.functional.grid_sample(                 value_l_,                 sampli...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `grid_x`

Occurrences: 2

Context: ...ask_flatten_[:, 0, :, 0], 1)              grid_y, grid_x = meshgrid(                 torch.linspace(0, hei...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `grid_y`

Occurrences: 2

Context: ...h.sum(~mask_flatten_[:, 0, :, 0], 1)              grid_y, grid_x = meshgrid(                 torch.linspac...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...m         self.num_heads = num_heads         self.head_dim = embed_dim // num_heads         self.vision_dim ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `height_values`

Occurrences: 2

Context: ...arange(width, device=pixel_values.device)         height_values = torch.arange(height, device=pixel_values.device...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `hidden_dim`

Occurrences: 18

Context: ...ep: int,     ):         batch_size, _, num_heads, hidden_dim = value.shape         _, num_queries, num_heads, ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `hidden_din`

Occurrences: 1

Context: ...r` of shape `(batch_size, vision_sequence_length, hidden_din)`)               --                 Output of the...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `hidden_size`

Occurrences: 41

Context: ...`(batch_size, config.decoder_layers, num_queries, hidden_size)`):         Stacked intermediate hidden states (o...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `hidden_state`

Occurrences: 3

Context: ...xt_enhancer_dropout      def with_pos_embed(self, hidden_state: Tensor, position_embeddings: Optional[Tensor]): ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `hidden_states`

Occurrences: 135

Context: ...ce_points: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `https`

Occurrences: 3

Context: ...  return hidden_states, attn_weights   # Based on https://github.com/IDEA-Research/GroundingDINO/blob/2b6...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `image`

Occurrences: 28

Context: ...n [0, 1], relative to the size of each individual image in the batch (disregarding         possible paddi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `image_url`

Occurrences: 2

Context: ...from_pretrained(model_id).to(device)          >>> image_url = "http://images.cocodataset.org/val2017/00000003...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...or i in range(num_backbone_outs):                 in_channels = backbone.intermediate_channel_sizes[i]         ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `init_reference_points`

Occurrences: 14

Context: ...f the last layer of the decoder of the model.     init_reference_points (`torch.FloatTensor` of shape  `(batch_size, num_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `init_std`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.init_std          if isinstance(module, GroundingDinoLearn...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `init_values`

Occurrences: 3

Context: ...th) if drop_path > 0.0 else nn.Identity()         init_values = 1e-4         self.vision_param = nn.Parameter(i...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...s F from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_grounding_dino.py_docs.md)

### `input_dim`

Occurrences: 4

Context: ...oundingDinoMLPPredictionHead(                     input_dim=config.d_model, hidden_dim=config.d_model, output...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ...s` scoring bounding boxes in the first stage.     input_ids (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = ["image", "text"]      @torch.no_grad()     def...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `input_proj_list`

Occurrences: 4

Context: ...(backbone.intermediate_channel_sizes)             input_proj_list = []             for i in range(num_backbone_outs...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `input_proj_vision`

Occurrences: 5

Context: ...    in_channels = config.d_model             self.input_proj_vision = nn.ModuleList(input_proj_list)         else:   ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `inputs_embeds`

Occurrences: 5

Context: ...st_init()      def forward(         self,         inputs_embeds,         vision_encoder_hidden_states,         vi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `inter_references_points`

Occurrences: 2

Context: ...nce_points if return_dict else outputs[1]         inter_references_points = outputs.intermediate_reference_points if return...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 4

Context: ...kbone)         self.model = backbone         self.intermediate_channel_sizes = (             self.model.feature_info.channels(...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 12

Context: ...ndingDinoDecoderOutput(ModelOutput):     r"""     intermediate_hidden_states (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `intermediate_reference_points`

Occurrences: 18

Context: ...states (output of each layer of the decoder).     intermediate_reference_points (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...ort ACT2FN from ...file_utils import ModelOutput, is_timm_available, requires_backends from ...integrations import us...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...           nn.Conv2d(in_channels, config.d_model, kernel_size=1),                         nn.GroupNorm(32, conf...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(keys).view(batch_size, -...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `key_padding_mask`

Occurrences: 4

Context: ...int]],         level_start_index: Tensor,         key_padding_mask: Tensor,         reference_points: Tensor,       ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `label_group`

Occurrences: 4

Context: ...as we can have different number of labels     for label_group in label_groups:         # `label_group` is a ten...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `label_groups`

Occurrences: 2

Context: ...sks = torch.isin(input_ids, delimiter_tokens)     label_groups = torch.cumsum(delimiter_token_masks, dim=1) * (~...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `label_map`

Occurrences: 8

Context: ...ate one-hot encoding for each label group         label_map = label_group.unsqueeze(0).repeat(num_labels, 1) ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `label_maps`

Occurrences: 6

Context: ...el maps for each instance in the batch.         - label_maps (tuple of `torch.Tensor`):             A tuple of...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `labels`

Occurrences: 12

Context: ...nsor` of shape `(1,)`, *optional*, returned when `labels` are provided)):         Total loss as a linear c...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `last_hidden_state`

Occurrences: 12

Context: ...oints of each layer of the decoder).     """      last_hidden_state: Optional[torch.FloatTensor] = None     intermedi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `last_hidden_state_text`

Occurrences: 5

Context: ...tput of the last layer of the vision encoder.     last_hidden_state_text (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `last_hidden_state_vision`

Occurrences: 5

Context: ...ndingDinoEncoderOutput(ModelOutput):     r"""     last_hidden_state_vision (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...       >>> outputs = model(**inputs)          >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.layer_norm = nn.LayerNorm(config.d_model, config.layer_norm_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `layer_norm_after`

Occurrences: 2

Context: ...nfig.d_model, config.layer_norm_eps)         self.layer_norm_after = nn.LayerNorm(config.d_model, config.layer_norm_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `layer_norm_before`

Occurrences: 2

Context: ...coder_ffn_dim // 2, config.d_model)          self.layer_norm_before = nn.LayerNorm(config.d_model, config.layer_norm_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `layer_norm_eps`

Occurrences: 12

Context: ...norm_before = nn.LayerNorm(config.d_model, config.layer_norm_eps)         self.layer_norm_after = nn.LayerNorm(con...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `layer_norm_text`

Occurrences: 2

Context: ...nfig.d_model, config.layer_norm_eps)         self.layer_norm_text = nn.LayerNorm(config.d_model, config.layer_norm_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `layer_norm_vision`

Occurrences: 2

Context: ...n_droppath          # pre layer norm         self.layer_norm_vision = nn.LayerNorm(config.d_model, config.layer_norm_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `layer_outputs`

Occurrences: 6

Context: ...           return custom_forward                  layer_outputs = torch.utils.checkpoint.checkpoint(             ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `level_embed`

Occurrences: 4

Context: ...nce_points.bias, 0.0)         if hasattr(module, "level_embed"):             init.normal_(module.level_embed)  ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `level_id`

Occurrences: 3

Context: ... - 1         sampling_value_list = []         for level_id, (height, width) in enumerate(value_spatial_shape...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `level_start_index`

Occurrences: 28

Context: ...  value_spatial_shapes_list: list[tuple],         level_start_index: Tensor,         sampling_locations: Tensor,     ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import load_backbone from ..auto import AutoModel from .configuration_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `local_metadata`

Occurrences: 2

Context: ...rom_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msg...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `logical_or`

Occurrences: 1

Context: ...ECIAL_TOKENS:         special_tokens_mask = torch.logical_or(special_tokens_mask, input_ids == special_token) ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `logits`

Occurrences: 19

Context: ...ng the individual losses. Useful for logging.     logits (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `loss_dict`

Occurrences: 7

Context: ...generalized         scale-invariant IoU loss.     loss_dict (`Dict`, *optional*):         A dictionary contai...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...        loss, loss_dict, auxiliary_outputs = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `lvl_pos_embed`

Occurrences: 2

Context: ... pos_embed.flatten(2).transpose(1, 2)             lvl_pos_embed = pos_embed + self.level_embed[level].view(1, 1, ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `lvl_pos_embed_flatten`

Occurrences: 6

Context: ...ce_flatten = []         mask_flatten = []         lvl_pos_embed_flatten = []         spatial_shapes_list = []         for...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ingDinoConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = ["image",...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `mask_flatten`

Occurrences: 8

Context: ...y flattening)         source_flatten = []         mask_flatten = []         lvl_pos_embed_flatten = []         s...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `mask_flatten_`

Occurrences: 5

Context: ... width) in enumerate(spatial_shapes):             mask_flatten_ = padding_mask[:, current_position : (current_pos...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `masked_fill`

Occurrences: 6

Context: ...vert the attention_mask             value = value.masked_fill(~attention_mask[..., None], float(0))         val...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `masked_fill_`

Occurrences: 2

Context: ...0, 1)             )             text_attn_weights.masked_fill_(vision_attention_mask, float("-inf"))          te...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `math`

Occurrences: 5

Context: ...ense. """PyTorch Grounding DINO model."""  import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `max_seq_len`

Occurrences: 3

Context: ...ecial (e.g., `[CLS]`, `[SEP]`, etc.).     """     max_seq_len = logits.shape[-1]     # Add [PAD] token to the l...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `max_text_len`

Occurrences: 13

Context: ... config):         super().__init__()         self.max_text_len = config.max_text_len      def forward(         s...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `meshgrid`

Occurrences: 3

Context: ...port PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import auto_docstring, logging from...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_b...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `model_id`

Occurrences: 3

Context: ... AutoModelForZeroShotObjectDetection          >>> model_id = "IDEA-Research/grounding-dino-tiny"         >>>...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...     backbone_model_type = config.backbone_config.model_type         else:             raise ValueError("Eithe...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ...weights)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `modeling_deformable_detr`

Occurrences: 2

Context: ...# Copied from transformers.models.deformable_detr.modeling_deformable_detr.MultiScaleDeformableAttention class MultiScaleDef...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `modeling_detr`

Occurrences: 5

Context: ...] = None   # Copied from transformers.models.detr.modeling_detr.DetrFrozenBatchNorm2d with Detr->GroundingDino cl...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `n_heads`

Occurrences: 10

Context: ...n_levels = config.num_feature_levels         self.n_heads = num_heads         self.n_points = n_points     ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `n_levels`

Occurrences: 8

Context: ...       self.d_model = config.d_model         self.n_levels = config.num_feature_levels         self.n_heads ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `n_points`

Occurrences: 14

Context: ...elf, config: GroundingDinoConfig, num_heads: int, n_points: int):         super().__init__()          self.a...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...input model     """     for name, module in model.named_children():         if isinstance(module, nn.BatchNorm2d):...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `named_parameters`

Occurrences: 3

Context: ...pe:             for name, parameter in self.model.named_parameters():                 if config.use_timm_backbone:  ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `new_module`

Occurrences: 6

Context: ...f isinstance(module, nn.BatchNorm2d):             new_module = GroundingDinoFrozenBatchNorm2d(module.num_featu...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `new_output`

Occurrences: 3

Context: ...inf"))          # padding to max_text_len         new_output = torch.full((*output.shape[:-1], self.max_text_l...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `new_reference_points`

Occurrences: 8

Context: ...     if num_coordinates == 4:                     new_reference_points = tmp + torch.special.logit(reference_points, eps...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...    level_start_index = torch.cat((spatial_shapes.new_zeros((1,)), spatial_shapes.prod(1).cumsum(0)[:-1]))   ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...atch norm by frozen batch norm         with torch.no_grad():             replace_batch_norm(backbone)      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_attention_heads`

Occurrences: 13

Context: ...undingDinoMultiheadAttention(             config, num_attention_heads=config.encoder_attention_heads // 2         )    ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_backbone_outs`

Occurrences: 3

Context: ...    if config.num_feature_levels > 1:             num_backbone_outs = len(backbone.intermediate_channel_sizes)       ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_batches_tracked`

Occurrences: 1

Context: ...   ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_batches_tracked_key in state_dict...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_batches_tracked_key`

Occurrences: 3

Context: ..._keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_b...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...xt_projection(text_features)          batch_size, num_channels, height, width = pixel_values.shape         devic...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ....FloatTensor` of shape `(batch_size, num_queries, num_classes + 1)`):         Classification logits (including ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_coordinates`

Occurrences: 9

Context: ...m_queries, n_heads, n_levels, n_points, 2         num_coordinates = reference_points.shape[-1]         if num_coord...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_feature_levels`

Occurrences: 16

Context: ...l = config.d_model         self.n_levels = config.num_feature_levels         self.n_heads = num_heads         self.n_p...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...ew_module = GroundingDinoFrozenBatchNorm2d(module.num_features)              if module.weight.device != torch.de...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_heads`

Occurrences: 54

Context: ...  im2col_step: int,     ):         batch_size, _, num_heads, hidden_dim = value.shape         _, num_queries,...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_keys`

Occurrences: 1

Context: ....shape[0]:             # batch_size, num_queries, num_keys             attention_masks = attention_masks[:, ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_labels`

Occurrences: 8

Context: ...r` of shape `(batch_size, sequence_length, config.num_labels)`, *optional*, returned when `config.two_stage=Tr...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...d_model, hidden_dim=config.d_model, output_dim=4, num_layers=3                 )              self.encoder_out...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_levels`

Occurrences: 7

Context: ... = value.shape         _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape        ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_points`

Occurrences: 9

Context: ...pe         _, num_queries, num_heads, num_levels, num_points, _ = sampling_locations.shape         value_list ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_pos_feats`

Occurrences: 7

Context: ...get_sine_pos_embed(     pos_tensor: torch.Tensor, num_pos_feats: int = 128, temperature: int = 10000, exchange_xy...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_queries`

Occurrences: 43

Context: ..._, num_heads, hidden_dim = value.shape         _, num_queries, num_heads, num_levels, num_points, _ = sampling_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_stages`

Occurrences: 1

Context: ...        # hidden_states are of shape (batch_size, num_stages, height, width)         # predict class and bound...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `num_token`

Occurrences: 6

Context: ..._size, sequence_length)`)     """     batch_size, num_token = input_ids.shape     # special_tokens_mask: batc...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `object_query`

Occurrences: 9

Context: ...eature map and bbox prediction.                 - object_query (Tensor[batch_size, sequence_length, hidden_size]...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `object_query_embedding`

Occurrences: 4

Context: ...one         if self.config.two_stage:             object_query_embedding, output_proposals = self.generate_encoder_output_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `offset_normalizer`

Occurrences: 2

Context: ...[-1]         if num_coordinates == 2:             offset_normalizer = torch.stack([spatial_shapes[..., 1], spatial_sh...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `ones_like`

Occurrences: 3

Context: ...) + 0.5) / scale             width_height = torch.ones_like(grid) * 0.05 * (2.0**level)             proposal ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ig.hidden_size, self.all_head_size)          self.out_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `out_text_proj`

Occurrences: 4

Context: ...ear(self.embed_dim, self.vision_dim)         self.out_text_proj = nn.Linear(self.embed_dim, self.text_dim)      d...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `out_vision_proj`

Occurrences: 4

Context: ...near(self.text_dim, self.embed_dim)          self.out_vision_proj = nn.Linear(self.embed_dim, self.vision_dim)     ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `output_attentions`

Occurrences: 58

Context: ...(torch.FloatTensor))`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...ut_dim=config.d_model, hidden_dim=config.d_model, output_dim=4, num_layers=3                 )              se...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `output_hidden_states`

Occurrences: 46

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `output_proj`

Occurrences: 4

Context: ...near(config.d_model, config.d_model)         self.output_proj = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `output_proposals`

Occurrences: 14

Context: ...(without the need of a decoder)                 - output_proposals (Tensor[batch_size, sequence_length, 4]): Normali...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `output_proposals_valid`

Occurrences: 3

Context: ...utput_proposals = torch.cat(proposals, 1)         output_proposals_valid = ((output_proposals > 0.01) & (output_proposals ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `outputs_class`

Occurrences: 6

Context: ...ch.special.logit(reference, eps=1e-5)             outputs_class = self.class_embed[level](                 vision...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `outputs_classes`

Occurrences: 3

Context: ...# class logits + predicted bounding boxes         outputs_classes = []         outputs_coords = []          # hidde...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `outputs_coord`

Occurrences: 6

Context: ...or 2, but got {reference.shape[-1]}")             outputs_coord = outputs_coord_logits.sigmoid()             outp...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `outputs_coord_logits`

Occurrences: 3

Context: ...   if reference_coordinates == 4:                 outputs_coord_logits = delta_bbox + reference             elif referen...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `outputs_coords`

Occurrences: 3

Context: ...unding boxes         outputs_classes = []         outputs_coords = []          # hidden_states are of shape (batch...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `padding_mask`

Occurrences: 5

Context: ...nerate_encoder_output_proposals(self, enc_output, padding_mask, spatial_shapes):         """Generate the encoder...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...                 mode="bilinear",                 padding_mode="zeros",                 align_corners=False,    ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `pixel_mask`

Occurrences: 20

Context: ...    def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):         # send pixel_values throu...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `pixel_values`

Occurrences: 23

Context: ...rd with Detr->GroundingDino     def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):        ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `pos_embed`

Occurrences: 4

Context: ...hapes_list = []         for level, (source, mask, pos_embed) in enumerate(zip(feature_maps, masks, position_e...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `pos_l`

Occurrences: 2

Context: ...rce.shape[-2:]).to(torch.bool)[0]                 pos_l = self.backbone.position_embedding(source, mask)....

[View in documentation](modeling_grounding_dino.py_docs.md)

### `pos_tensor`

Occurrences: 7

Context: ...dingDINO/utils.py#L24 def get_sine_pos_embed(     pos_tensor: torch.Tensor, num_pos_feats: int = 128, temperat...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `pos_x`

Occurrences: 5

Context: ...ding_mode="floor") / self.embedding_dim)          pos_x = x_embed[:, :, :, None] / dim_t         pos_y = ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `pos_y`

Occurrences: 5

Context: ...   pos_x = x_embed[:, :, :, None] / dim_t         pos_y = y_embed[:, :, :, None] / dim_t         pos_x = ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `position_embedding`

Occurrences: 8

Context: ...er.     """      def __init__(self, conv_encoder, position_embedding):         super().__init__()         self.conv_en...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `position_embedding_type`

Occurrences: 3

Context: ...ef build_position_encoding(config):     if config.position_embedding_type == "sine":         position_embedding = Grounding...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `position_embeddings`

Occurrences: 39

Context: ...   def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: Optional[Tensor]):         return tensor if posi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `position_embeddings_list`

Occurrences: 3

Context: ...hich is a list of tuples         vision_features, position_embeddings_list = self.backbone(pixel_values, pixel_mask)        ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `position_ids`

Occurrences: 11

Context: ...ng attention mask between each special tokens and position_ids:         - **attention_mask** (`torch.BoolTensor`...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `positional_embedding_temperature`

Occurrences: 1

Context: ...ig.d_model // 2         self.temperature = config.positional_embedding_temperature         self.scale = 2 * math.pi      def forward...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      @staticmethod     def get_reference_points...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `post_process_grounded_object_detection`

Occurrences: 2

Context: ...e padding). You can use [`~GroundingDinoProcessor.post_process_grounded_object_detection`] to retrieve the         unnormalized bounding b...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `pred_boxes`

Occurrences: 8

Context: ...logits (including no-object) for all queries.     pred_boxes (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `prediction`

Occurrences: 2

Context: ...a negative log-likehood (cross-entropy) for class prediction and a         bounding box loss. The latter is de...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `previous_col`

Occurrences: 6

Context: ...ch_size, num_token), device=input_ids.device)     previous_col = 0     for i in range(idxs.shape[0]):         ro...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `proj_shape`

Occurrences: 5

Context: ...shape(text_value_states, -1, batch_size)          proj_shape = (batch_size * self.num_heads, -1, self.head_dim...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import meshgrid from ...utils import auto_docstri...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `query_dim`

Occurrences: 1

Context: ...roundingDinoMLPPredictionHead(             config.query_dim // 2 * config.d_model, config.d_model, config.d_m...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `query_embeds`

Occurrences: 5

Context: ...t.append(pos_l)          # Create queries         query_embeds = None         if self.config.embedding_init_targ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...batch_size, seq_length, _ = queries.shape         query_layer = (             self.query(queries)             ....

[View in documentation](modeling_grounding_dino.py_docs.md)

### `query_pos`

Occurrences: 5

Context: ...ut got {reference_points.shape[-1]}")             query_pos = get_sine_pos_embed(reference_points_input[:, :,...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `query_position_embeddings`

Occurrences: 2

Context: ..._target or not config.two_stage:             self.query_position_embeddings = nn.Embedding(config.num_queries, config.d_model...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `query_scale`

Occurrences: 1

Context: ...None         self.class_embed = None         self.query_scale = None          # Initialize weights and apply fi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `ref_x`

Occurrences: 4

Context: ... in enumerate(spatial_shapes):             ref_y, ref_x = meshgrid(                 torch.linspace(0.5, h...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `ref_y`

Occurrences: 4

Context: ... width) in enumerate(spatial_shapes):             ref_y, ref_x = meshgrid(                 torch.linspace...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `reference_coordinates`

Occurrences: 3

Context: ...mbed[level](hidden_states[:, level])              reference_coordinates = reference.shape[-1]             if reference_co...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `reference_points`

Occurrences: 52

Context: ...mbeddings: Optional[torch.Tensor] = None,         reference_points=None,         spatial_shapes=None,         spatia...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `reference_points_head`

Occurrences: 2

Context: ... _ in range(config.decoder_layers)])         self.reference_points_head = GroundingDinoMLPPredictionHead(             con...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `reference_points_input`

Occurrences: 5

Context: ...         if num_coordinates == 4:                 reference_points_input = (                     reference_points[:, :, No...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `reference_points_list`

Occurrences: 3

Context: ...ries, num_feature_levels, 2)`         """         reference_points_list = []         for level, (height, width) in enumer...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...self, n):         super().__init__()         self.register_buffer("weight", torch.ones(n))         self.register_bu...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `replace_batch_norm`

Occurrences: 4

Context: ...opied from transformers.models.detr.modeling_detr.replace_batch_norm with Detr->GroundingDino def replace_batch_norm(m...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...file_utils import ModelOutput, is_timm_available, requires_backends from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...rameter(init_values * torch.ones(config.d_model), requires_grad=True)         self.text_param = nn.Parameter(init...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `requires_grad_`

Occurrences: 4

Context: ...4" not in name:                         parameter.requires_grad_(False)                 else:                     ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `return_dict`

Occurrences: 37

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  >>> inputs = processor(images=image, text=text, return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `rounding_mode`

Occurrences: 2

Context: ..._t = self.temperature ** (2 * torch.div(dim_t, 2, rounding_mode="floor") / self.embedding_dim)          pos_x = x...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `row_embeddings`

Occurrences: 3

Context: ... embedding_dim = config.d_model // 2         self.row_embeddings = nn.Embedding(50, embedding_dim)         self.co...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `running_mean`

Occurrences: 6

Context: ...s", torch.zeros(n))         self.register_buffer("running_mean", torch.zeros(n))         self.register_buffer("r...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `running_var`

Occurrences: 6

Context: ...n", torch.zeros(n))         self.register_buffer("running_var", torch.ones(n))      def _load_from_state_dict( ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `sampling_grid_l_`

Occurrences: 2

Context: ...num_heads, num_queries, num_points, 2             sampling_grid_l_ = sampling_grids[:, :, :, level_id].transpose(1, ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `sampling_grids`

Occurrences: 2

Context: ...dth in value_spatial_shapes_list], dim=1)         sampling_grids = 2 * sampling_locations - 1         sampling_val...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `sampling_locations`

Occurrences: 6

Context: ...uple],         level_start_index: Tensor,         sampling_locations: Tensor,         attention_weights: Tensor,      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `sampling_offsets`

Occurrences: 7

Context: ...ds         self.n_points = n_points          self.sampling_offsets = nn.Linear(config.d_model, num_heads * self.n_le...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `sampling_value_l_`

Occurrences: 2

Context: ..., hidden_dim, num_queries, num_points             sampling_value_l_ = nn.functional.grid_sample(                 valu...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `sampling_value_list`

Occurrences: 3

Context: ...mpling_grids = 2 * sampling_locations - 1         sampling_value_list = []         for level_id, (height, width) in enu...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `second_residual`

Occurrences: 2

Context: ...self.self_attn_layer_norm(hidden_states)          second_residual = hidden_states          # Cross-Attention Text  ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ... config):         super().__init__()         self.self_attn = GroundingDinoMultiheadAttention(             co...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...ts=config.encoder_n_points         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim, config.layer_norm_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `self_attn_mask`

Occurrences: 8

Context: ...tion_mask: Optional[torch.Tensor] = None,         self_attn_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...ates, position_embeddings)         hidden_states, self_attn_weights = self.self_attn(             queries=queries,   ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...im)      def _reshape(self, tensor: torch.Tensor, seq_len: int, batch_size: int):         return tensor.vie...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...rch.Tensor],     ) -> Tensor:         batch_size, seq_length, _ = text_features.shape         if text_position...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `sequence_length`

Occurrences: 47

Context: ...or` of shape `(batch_size, config.decoder_layers, sequence_length, hidden_size)`):         Stacked intermediate ref...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `sin_x`

Occurrences: 5

Context: ...ats)      def sine_func(x: torch.Tensor):         sin_x = x * scale / dim_t         sin_x = torch.stack((...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `sine_func`

Occurrences: 2

Context: ... rounding_mode="floor") / num_pos_feats)      def sine_func(x: torch.Tensor):         sin_x = x * scale / dim...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `source_flatten`

Occurrences: 7

Context: ... # Prepare encoder inputs (by flattening)         source_flatten = []         mask_flatten = []         lvl_pos_em...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `spatial_shape`

Occurrences: 2

Context: ...hannels, height, width = source.shape             spatial_shape = (height, width)             spatial_shapes_list...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `spatial_shapes`

Occurrences: 42

Context: ...r] = None,         reference_points=None,         spatial_shapes=None,         spatial_shapes_list=None,         l...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `spatial_shapes_list`

Occurrences: 27

Context: ...points=None,         spatial_shapes=None,         spatial_shapes_list=None,         level_start_index=None,         out...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `special_token`

Occurrences: 2

Context: ...m_token), device=input_ids.device).bool()     for special_token in SPECIAL_TOKENS:         special_tokens_mask = ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `special_tokens_mask`

Occurrences: 5

Context: ...    batch_size, num_token = input_ids.shape     # special_tokens_mask: batch_size, num_token. 1 for special tokens. 0 f...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `src_len`

Occurrences: 7

Context: ...es = text_value_states.view(*proj_shape)          src_len = text_key_states.size(1)         attn_weights = ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, un...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...      ...     text_threshold=0.3,         ...     target_sizes=[(image.height, image.width)]         ... )      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text`

Occurrences: 60

Context: ...extends BaseModelOutput, due to:     - vision and text last hidden states     - vision and text intermed...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_attention_mask`

Occurrences: 14

Context: ..._mask: Optional[torch.BoolTensor] = None,         text_attention_mask: Optional[torch.BoolTensor] = None,     ) -> tupl...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_attn`

Occurrences: 2

Context: ...atures)         (delta_v, vision_attn), (delta_t, text_attn) = self.attn(             vision_features,       ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_attn_output`

Occurrences: 14

Context: ...ge-to-text cross-attention layer.             - **text_attn_output** (`torch.FloatTensor` of shape `(batch_size, tex...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_attn_probs`

Occurrences: 2

Context: ..., p=self.dropout, training=self.training)         text_attn_probs = F.dropout(text_attn_weights, p=self.dropout, tr...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_attn_weights`

Occurrences: 10

Context: ...t-to-image cross-attention layer.             - **text_attn_weights** (`torch.FloatTensor` of shape `(batch_size, num...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_backbone`

Occurrences: 2

Context: ...   )          # Create text backbone         self.text_backbone = AutoModel.from_config(config.text_config, add_p...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_config`

Occurrences: 3

Context: ...d by         the text encoder (AutoModel based on text_config) within GroundingDinoEncoderLayer          Args: ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_cross_attn_weights`

Occurrences: 2

Context: ...ates, position_embeddings)         hidden_states, text_cross_attn_weights = self.encoder_attn_text(             queries=que...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_dim`

Occurrences: 7

Context: ...         super().__init__()          vision_dim = text_dim = config.d_model         embed_dim = config.encod...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_encoder_attention_mask`

Occurrences: 17

Context: ...en_states: Optional[torch.Tensor] = None,         text_encoder_attention_mask: Optional[torch.Tensor] = None,         self_attn...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_encoder_hidden_states`

Occurrences: 12

Context: ...tion_mask: Optional[torch.Tensor] = None,         text_encoder_hidden_states: Optional[torch.Tensor] = None,         text_enco...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_enhanced_attn`

Occurrences: 2

Context: ...ttention_mask,         )          (text_features, text_enhanced_attn) = self.text_enhancer_layer(             hidden_s...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_enhancer_dropout`

Occurrences: 1

Context: ...ttention_heads // 2         self.dropout = config.text_enhancer_dropout      def with_pos_embed(self, hidden_state: Tenso...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_enhancer_layer`

Occurrences: 2

Context: ...      self.d_model = config.d_model          self.text_enhancer_layer = GroundingDinoTextEnhancerLayer(config)         ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_features`

Occurrences: 39

Context: ...      vision_features: torch.FloatTensor,         text_features: torch.FloatTensor,         vision_attention_mask...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_fused_attn`

Occurrences: 2

Context: ...ion_features, vision_fused_attn), (text_features, text_fused_attn) = self.fusion_layer(             vision_features...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_hidden_state`

Occurrences: 3

Context: ...  vision_hidden_state: torch.FloatTensor,         text_hidden_state: torch.FloatTensor,         text_token_mask: torc...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_hidden_states`

Occurrences: 5

Context: ...ach layer plus the initial embedding outputs.     text_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_key_states`

Occurrences: 7

Context: ...ision_query_states, tgt_len, batch_size)          text_key_states = self.text_proj(text_features)         text_key_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_label`

Occurrences: 2

Context: ...> result = results[0]         >>> for box, score, text_label in zip(result["boxes"], result["scores"], result[...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_labels`

Occurrences: 3

Context: ... # Check for cats and remote controls         >>> text_labels = [["a cat", "a remote control"]]          >>> in...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_mask`

Occurrences: 6

Context: ..._mask(logits, attention_mask):     """     Create text_mask based on the matching indices     """     seq_len...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_outputs`

Occurrences: 3

Context: ... Extract text features from text backbone         text_outputs = self.text_backbone(             input_ids, text...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_param`

Occurrences: 3

Context: ...config.d_model), requires_grad=True)         self.text_param = nn.Parameter(init_values * torch.ones(config.d_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_position_embedding`

Occurrences: 23

Context: ...     self,         text_features: Tensor,         text_position_embedding: Optional[torch.Tensor],         text_position_id...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_position_ids`

Occurrences: 11

Context: ...sition_embedding: Optional[torch.Tensor],         text_position_ids: Optional[torch.Tensor],     ) -> Tensor:        ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_proj`

Occurrences: 4

Context: ...ear(self.vision_dim, self.embed_dim)         self.text_proj = nn.Linear(self.text_dim, self.embed_dim)       ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_projection`

Occurrences: 2

Context: ...ext_config, add_pooling_layer=False)         self.text_projection = nn.Linear(config.text_config.hidden_size, confi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_self_attention_masks`

Occurrences: 16

Context: ...ition_embedding: Optional[Tensor] = None,         text_self_attention_masks: Optional[Tensor] = None,         text_position_i...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_seq_len`

Occurrences: 8

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, text_seq_len, hidden_size)`):                 Flattened text f...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_sequence_length`

Occurrences: 12

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, text_sequence_length, hidden_dim)`):                 Projected text fe...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_threshold`

Occurrences: 1

Context: ...s,         ...     threshold=0.4,         ...     text_threshold=0.3,         ...     target_sizes=[(image.height,...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_token_mask`

Occurrences: 10

Context: ...    text_hidden_state: torch.FloatTensor,         text_token_mask: torch.BoolTensor,     ) -> torch.FloatTensor:   ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `text_value_states`

Occurrences: 6

Context: ...ape(vision_value_states, -1, batch_size)          text_value_states = self.values_text_proj(text_features)         te...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `tgt_len`

Occurrences: 8

Context: ...-attention layer.         """         batch_size, tgt_len, _ = vision_features.size()          vision_query...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `third_residual`

Occurrences: 2

Context: ...oder_attn_text_layer_norm(hidden_states)          third_residual = hidden_states          # Cross-Attention       ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `timm`

Occurrences: 3

Context: ...dingDinoConfig   if is_timm_available():     from timm import create_model   logger = logging.get_logger...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `token_type_ids`

Occurrences: 11

Context: ...alues: Tensor,         input_ids: Tensor,         token_type_ids: Optional[Tensor] = None,         attention_mask:...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `topk_coords_logits`

Occurrences: 4

Context: ...rch.topk(topk_logits, topk, dim=1)[1]             topk_coords_logits = torch.gather(                 enc_outputs_coord...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `topk_logits`

Occurrences: 2

Context: ...       topk = self.config.num_queries             topk_logits = enc_outputs_class.max(-1)[0]             topk_p...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `topk_proposals`

Occurrences: 4

Context: ...          # Fifth, prepare decoder inputs         topk_proposals = None         enc_outputs_class = None         e...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `torch`

Occurrences: 346

Context: ...aclass from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import Tensor, nn  from ... impor...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `torchvision.misc.ops`

Occurrences: 1

Context: ...affine parameters are fixed.      Copy-paste from torchvision.misc.ops with added eps before rqsrt, without which any ot...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...ub("MultiScaleDeformableAttention") # Copied from transformers.models.deformable_detr.modeling_deformable_detr.M...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->GroundingDino class GroundingDinoDropP...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...t_attn_output, text_attn_weights)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `transformers.models.deformable_detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention`

Occurrences: 1

Context: ...")      return position_embedding   # Copied from transformers.models.deformable_detr.modeling_deformable_detr.DeformableDetrMultiscaleDeformableAttention with DeformableDetr->GroundingDino, Deformable DE...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `transformers.models.deformable_detr.modeling_deformable_detr.MultiScaleDeformableAttention`

Occurrences: 1

Context: ...ub("MultiScaleDeformableAttention") # Copied from transformers.models.deformable_detr.modeling_deformable_detr.MultiScaleDeformableAttention class MultiScaleDeformableAttention(nn.Module):  ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrConvEncoder.forward`

Occurrences: 1

Context: ...arameter.requires_grad_(False)      # Copied from transformers.models.detr.modeling_detr.DetrConvEncoder.forward with Detr->GroundingDino     def forward(self, pi...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrConvModel`

Occurrences: 1

Context: ...re_map, mask))         return out   # Copied from transformers.models.detr.modeling_detr.DetrConvModel with Detr->GroundingDino class GroundingDinoConvM...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrFrozenBatchNorm2d`

Occurrences: 1

Context: ...Optional[torch.LongTensor] = None   # Copied from transformers.models.detr.modeling_detr.DetrFrozenBatchNorm2d with Detr->GroundingDino class GroundingDinoFroze...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrMLPPredictionHead`

Occurrences: 1

Context: ...xes=encoder_pred_boxes,         )   # Copied from transformers.models.detr.modeling_detr.DetrMLPPredictionHead class GroundingDinoMLPPredictionHead(nn.Module): ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `transformers.models.detr.modeling_detr.replace_batch_norm`

Occurrences: 1

Context: ...e         return x * scale + bias   # Copied from transformers.models.detr.modeling_detr.replace_batch_norm with Detr->GroundingDino def replace_batch_norm(m...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `tuple_outputs`

Occurrences: 2

Context: ...   if value is not None             )             tuple_outputs = (                 (decoder_outputs[0], init_ref...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `two_stage`

Occurrences: 13

Context: ...g.num_labels)`, *optional*, returned when `config.two_stage=True`):         Predicted bounding boxes scores w...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `two_stage_bbox_embed_share`

Occurrences: 1

Context: ...norm_eps)             if (                 config.two_stage_bbox_embed_share                 and config.decoder_bbox_embed_sha...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...ct, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_ke...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `unfreeze_backbone`

Occurrences: 1

Context: ...             param.requires_grad_(False)      def unfreeze_backbone(self):         for name, param in self.backbone.c...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `unique_labels`

Occurrences: 3

Context: ...els and exclude 0 (i.e. non-label tokens)         unique_labels = torch.unique(label_group)[1:, None]         num...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...le, requires_backends from ...integrations import use_kernel_forward_from_hub from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...onfig.backbone,                 pretrained=config.use_pretrained_backbone,                 features_only=True,             ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          reference_points = self.get_reference_po...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `use_timm_backbone`

Occurrences: 4

Context: ...          self.config = config          if config.use_timm_backbone:             requires_backends(self, ["timm"])   ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `valid_height`

Occurrences: 4

Context: ...""          _, height, width = mask.shape         valid_height = torch.sum(mask[:, :, 0], 1)         valid_width...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `valid_ratio`

Occurrences: 2

Context: ...ratio_width = valid_width.float() / width         valid_ratio = torch.stack([valid_ratio_width, valid_ratio_hei...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `valid_ratio_height`

Occurrences: 2

Context: ...valid_width = torch.sum(mask[:, 0, :], 1)         valid_ratio_height = valid_height.float() / height         valid_rat...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `valid_ratio_width`

Occurrences: 2

Context: ...io_height = valid_height.float() / height         valid_ratio_width = valid_width.float() / width         valid_ratio...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `valid_ratios`

Occurrences: 23

Context: ...thod     def get_reference_points(spatial_shapes, valid_ratios, device):         """         Get reference point...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `valid_width`

Occurrences: 4

Context: ...alid_height = torch.sum(mask[:, :, 0], 1)         valid_width = torch.sum(mask[:, 0, :], 1)         valid_ratio...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `value_l_`

Occurrences: 2

Context: ...*num_heads, hidden_dim, height, width             value_l_ = (                 value_list[level_id]         ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...tion_head_size).transpose(1, 2)         )         value_layer = (             self.value(values).view(batch_siz...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `value_list`

Occurrences: 2

Context: ... num_points, _ = sampling_locations.shape         value_list = value.split([height * width for height, width i...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `value_proj`

Occurrences: 4

Context: ...um_heads * self.n_levels * n_points)         self.value_proj = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `value_spatial_shapes`

Occurrences: 1

Context: ...ard(         self,         value: Tensor,         value_spatial_shapes: Tensor,         value_spatial_shapes_list: list[...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `value_spatial_shapes_list`

Occurrences: 3

Context: ...or,         value_spatial_shapes: Tensor,         value_spatial_shapes_list: list[tuple],         level_start_index: Tensor, ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `values_text_proj`

Occurrences: 4

Context: ...ear(self.vision_dim, self.embed_dim)         self.values_text_proj = nn.Linear(self.text_dim, self.embed_dim)       ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `values_vision_proj`

Occurrences: 4

Context: ...inear(self.text_dim, self.embed_dim)         self.values_vision_proj = nn.Linear(self.vision_dim, self.embed_dim)     ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_attention_mask`

Occurrences: 11

Context: ...        text_features: torch.FloatTensor,         vision_attention_mask: Optional[torch.BoolTensor] = None,         text_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_attn`

Occurrences: 2

Context: ....layer_norm_text(text_features)         (delta_v, vision_attn), (delta_t, text_attn) = self.attn(             v...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_attn_output`

Occurrences: 14

Context: ...n             output and weights:             - **vision_attn_output** (`torch.FloatTensor` of shape `(batch_size, vis...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_attn_probs`

Occurrences: 2

Context: ...n_weights = attn_weights.softmax(dim=-1)          vision_attn_probs = F.dropout(vision_attn_weights, p=self.dropout, ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_attn_weights`

Occurrences: 5

Context: ...ge-to-text cross-attention layer.             - **vision_attn_weights** (`torch.FloatTensor` of shape `(batch_size, num...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_deformable_attn`

Occurrences: 2

Context: ... else None),         )          (vision_features, vision_deformable_attn) = self.deformable_layer(             hidden_stat...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_dim`

Occurrences: 7

Context: ...elf, config):         super().__init__()          vision_dim = text_dim = config.d_model         embed_dim = c...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_encoder_attention_mask`

Occurrences: 9

Context: ...en_states: Optional[torch.Tensor] = None,         vision_encoder_attention_mask: Optional[torch.Tensor] = None,         text_enco...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_encoder_hidden_states`

Occurrences: 10

Context: ...ist=None,         level_start_index=None,         vision_encoder_hidden_states: Optional[torch.Tensor] = None,         vision_en...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_features`

Occurrences: 35

Context: ...tiguous()      def forward(         self,         vision_features: torch.FloatTensor,         text_features: torch....

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_fused_attn`

Occurrences: 2

Context: ...position_ids         )          (vision_features, vision_fused_attn), (text_features, text_fused_attn) = self.fusion_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_hidden_state`

Occurrences: 3

Context: ..._text_len      def forward(         self,         vision_hidden_state: torch.FloatTensor,         text_hidden_state: to...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_hidden_states`

Occurrences: 5

Context: ...output of the last layer of the text encoder.     vision_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_param`

Occurrences: 3

Context: ...dentity()         init_values = 1e-4         self.vision_param = nn.Parameter(init_values * torch.ones(config.d_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_position_embedding`

Occurrences: 7

Context: ...   self,         vision_features: Tensor,         vision_position_embedding: Tensor,         spatial_shapes: Tensor,         ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_proj`

Occurrences: 4

Context: ...0.5)         self.dropout = dropout          self.vision_proj = nn.Linear(self.vision_dim, self.embed_dim)     ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_query_states`

Occurrences: 6

Context: ...ize, tgt_len, _ = vision_features.size()          vision_query_states = self.vision_proj(vision_features) * self.scale ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_sequence_length`

Occurrences: 8

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, vision_sequence_length, hidden_dim)`):                 Projected flatten...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `vision_value_states`

Occurrences: 6

Context: ...reshape(text_key_states, -1, batch_size)          vision_value_states = self.values_vision_proj(vision_features)       ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...orch Grounding DINO model."""  import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `width_height`

Occurrences: 2

Context: ...atch_size, -1, -1, -1) + 0.5) / scale             width_height = torch.ones_like(grid) * 0.05 * (2.0**level)    ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `width_values`

Occurrences: 2

Context: ...  height, width = pixel_values.shape[-2:]         width_values = torch.arange(width, device=pixel_values.device)...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `with_pos_embed`

Occurrences: 7

Context: ..._kernels = config.disable_custom_kernels      def with_pos_embed(self, tensor: torch.Tensor, position_embeddings: ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `x_emb`

Occurrences: 2

Context: ...range(height, device=pixel_values.device)         x_emb = self.column_embeddings(width_values)         y_...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `x_embed`

Occurrences: 5

Context: ...pixel_mask.cumsum(1, dtype=torch.float32)         x_embed = pixel_mask.cumsum(2, dtype=torch.float32)      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `xavier_uniform_`

Occurrences: 9

Context: ...ule.attention_weights.bias, 0.0)             init.xavier_uniform_(module.value_proj.weight)             init.consta...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `y_emb`

Occurrences: 2

Context: ...mb = self.column_embeddings(width_values)         y_emb = self.row_embeddings(height_values)         pos ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `y_embed`

Occurrences: 5

Context: ... forward(self, pixel_values, pixel_mask):         y_embed = pixel_mask.cumsum(1, dtype=torch.float32)      ...

[View in documentation](modeling_grounding_dino.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...e_ids is None:             token_type_ids = torch.zeros_like(input_ids)          text_token_mask = attention_m...

[View in documentation](modeling_grounding_dino.py_docs.md)

