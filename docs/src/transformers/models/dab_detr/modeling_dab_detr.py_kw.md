# Keywords: modeling_dab_detr.py

**File**: `src/transformers/models/dab_detr/modeling_dab_detr.py`
**Keywords extracted**: 356

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `AutoBackbone`

Occurrences: 1

Context: ... """     Convolutional backbone, using either the AutoBackbone API or one from the timm library.      nn.BatchNo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoModel         >>> from PIL import Image     ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoModel         >>> from PIL import Image         >>> imp...

[View in documentation](modeling_dab_detr.py_docs.md)

### `AutoModelForObjectDetection`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoModelForObjectDetection         >>> from PIL import Image         >>> imp...

[View in documentation](modeling_dab_detr.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossAttentions, Seq2SeqModel...

[View in documentation](modeling_dab_detr.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossAttentions, Seq2SeqModelOutput from ...modeling_utils import...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ConditionalDetr`

Occurrences: 6

Context: ...onditional_detr.ConditionalDetrDecoderOutput with ConditionalDetr->DabDetr,Conditional DETR->DAB-DETR,2 (anchor poi...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ConditionalDetrAttention`

Occurrences: 1

Context: ...models.conditional_detr.modeling_conditional_detr.ConditionalDetrAttention with ConditionalDetr->DABDETR,Conditional DETR->D...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ConditionalDetrDecoder`

Occurrences: 1

Context: ...models.conditional_detr.modeling_conditional_detr.ConditionalDetrDecoder with ConditionalDetr->DabDetr,Conditional DETR->D...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ConditionalDetrDecoderLayer`

Occurrences: 1

Context: ...models.conditional_detr.modeling_conditional_detr.ConditionalDetrDecoderLayer with ConditionalDetr->DabDetr class DabDetrDecode...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ConditionalDetrDecoderOutput`

Occurrences: 1

Context: ...models.conditional_detr.modeling_conditional_detr.ConditionalDetrDecoderOutput with ConditionalDetr->DabDetr,Conditional DETR->D...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ConditionalDetrModelOutput`

Occurrences: 1

Context: ...models.conditional_detr.modeling_conditional_detr.ConditionalDetrModelOutput with ConditionalDetr->DabDetr,Conditional DETR->D...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ConditionalDetrSinePositionEmbedding`

Occurrences: 1

Context: ...models.conditional_detr.modeling_conditional_detr.ConditionalDetrSinePositionEmbedding with ConditionalDetr->DabDetr class DabDetrSinePo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetr`

Occurrences: 14

Context: ...onditionalDetrDecoderOutput with ConditionalDetr->DabDetr,Conditional DETR->DAB-DETR,2 (anchor points)->4 (...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrAttention`

Occurrences: 3

Context: ...onalDetr->DABDETR,Conditional DETR->DabDetr class DabDetrAttention(nn.Module):     """     Cross-Attention used in D...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrConfig`

Occurrences: 18

Context: ...load_backbone from .configuration_dab_detr import DabDetrConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrConvEncoder`

Occurrences: 3

Context: ...ing_detr.DetrConvEncoder with Detr->DabDetr class DabDetrConvEncoder(nn.Module):     """     Convolutional backbone, u...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrConvModel`

Occurrences: 2

Context: ...eling_detr.DetrConvModel with Detr->DabDetr class DabDetrConvModel(nn.Module):     """     This module adds 2D posit...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrDecoder`

Occurrences: 2

Context: ...nalDetr->DabDetr,Conditional DETR->DAB-DETR class DabDetrDecoder(DabDetrPreTrainedModel):     """     Transformer ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrDecoderLayer`

Occurrences: 4

Context: ...rDecoderLayer with ConditionalDetr->DabDetr class DabDetrDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrDecoderLayerCrossAttention`

Occurrences: 2

Context: ...       return hidden_states, attn_weights   class DabDetrDecoderLayerCrossAttention(nn.Module):     def __init__(self, config: DabDet...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrDecoderLayerFFN`

Occurrences: 2

Context: ... return hidden_states, cross_attn_weights   class DabDetrDecoderLayerFFN(nn.Module):     def __init__(self, config: DabDet...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrDecoderLayerSelfAttention`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class DabDetrDecoderLayerSelfAttention(nn.Module):     def __init__(self, config: DabDet...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrDecoderOutput`

Occurrences: 2

Context: ...B-DETR,2 (anchor points)->4 (anchor points) class DabDetrDecoderOutput(BaseModelOutputWithCrossAttentions):     r"""    ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrEncoder`

Occurrences: 2

Context: ...er with Detr->DabDetr,DETR->ConditionalDETR class DabDetrEncoder(DabDetrPreTrainedModel):     """     Transformer ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrEncoderLayer`

Occurrences: 5

Context: ...ling_detr.DetrEncoderLayer with DetrEncoderLayer->DabDetrEncoderLayer,DetrConfig->DabDetrConfig class DabDetrEncoderLay...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrForObjectDetection`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`DabDetrForObjectDetection`].     """ ) # Copied from transformers.models.de...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrFrozenBatchNorm2d`

Occurrences: 4

Context: ...tr.DetrFrozenBatchNorm2d with Detr->DabDetr class DabDetrFrozenBatchNorm2d(nn.Module):     """     BatchNorm2d where the bat...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrImageProcessor`

Occurrences: 1

Context: ...garding         possible padding). You can use [`~DabDetrImageProcessor.post_process_object_detection`] to retrieve the  ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrMHAttentionMap`

Occurrences: 2

Context: ...ig.init_xavier_std          if isinstance(module, DabDetrMHAttentionMap):             init.zeros_(module.k_linear.bias)  ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrMLP`

Occurrences: 7

Context: ...DetrMLPPredictionHead with DetrMLPPredictionHead->DabDetrMLP class DabDetrMLP(nn.Module):     """     Very sim...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrModel`

Occurrences: 3

Context: ...without any specific head on top.     """ ) class DabDetrModel(DabDetrPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrModelOutput`

Occurrences: 3

Context: ...B-DETR,2 (anchor points)->4 (anchor points) class DabDetrModelOutput(Seq2SeqModelOutput):     r"""     last_hidden_sta...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrObjectDetectionOutput`

Occurrences: 4

Context: ...etrObjectDetectionOutput with Detr->DabDetr class DabDetrObjectDetectionOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrPreTrainedModel`

Occurrences: 6

Context: ...nedModel with Detr->DabDetr @auto_docstring class DabDetrPreTrainedModel(PreTrainedModel):     config: DabDetrConfig     b...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DabDetrSinePositionEmbedding`

Occurrences: 2

Context: ...tionEmbedding with ConditionalDetr->DabDetr class DabDetrSinePositionEmbedding(nn.Module):     """     This is a more standard v...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DetrAttention`

Occurrences: 3

Context: ...ified from transformers.models.detr.modeling_detr.DetrAttention class DetrAttention(nn.Module):     """     Multi...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DetrConfig`

Occurrences: 1

Context: ...rLayer with DetrEncoderLayer->DabDetrEncoderLayer,DetrConfig->DabDetrConfig class DabDetrEncoderLayer(Gradient...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DetrConvEncoder`

Occurrences: 1

Context: ...ified from transformers.models.detr.modeling_detr.DetrConvEncoder with Detr->DabDetr class DabDetrConvEncoder(nn.Mo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DetrConvModel`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrConvModel with Detr->DabDetr class DabDetrConvModel(nn.Modu...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DetrEncoder`

Occurrences: 1

Context: ...ified from transformers.models.detr.modeling_detr.DetrEncoder with Detr->DabDetr,DETR->ConditionalDETR class Da...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DetrEncoderLayer`

Occurrences: 2

Context: ...ified from transformers.models.detr.modeling_detr.DetrEncoderLayer with DetrEncoderLayer->DabDetrEncoderLayer,DetrCo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DetrObjectDetectionOutput`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrObjectDetectionOutput with Detr->DabDetr class DabDetrObjectDetectionOu...

[View in documentation](modeling_dab_detr.py_docs.md)

### `DetrPreTrainedModel`

Occurrences: 1

Context: ...ified from transformers.models.detr.modeling_detr.DetrPreTrainedModel with Detr->DabDetr @auto_docstring class DabDetrP...

[View in documentation](modeling_dab_detr.py_docs.md)

### `FloatTensor`

Occurrences: 57

Context: ...ons):     r"""     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned when `output_attentions=T...

[View in documentation](modeling_dab_detr.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2024 IDEA Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_dab_detr.py_docs.md)

### `Image`

Occurrences: 4

Context: ...eProcessor, AutoModel         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_dab_detr.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...on(config)         self.self_attn_layer_norm = nn.LayerNorm(config.hidden_size)      def forward(         sel...

[View in documentation](modeling_dab_detr.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...h.FloatTensor,         pixel_mask: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...import PreTrainedModel from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from ...utils...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ..._dim] * (num_layers - 1)         self.layers = nn.ModuleList(nn.Linear(n, k) for n, k in zip([input_dim] + h, ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `Optional`

Occurrences: 70

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import Tensor, nn...

[View in documentation](modeling_dab_detr.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ... Seq2SeqModelOutput from ...modeling_utils import PreTrainedModel from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch DAB-DETR model."""  import math from dataclasses ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `Tensor`

Occurrences: 42

Context: ...t Optional, Union  import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...         if pixel_mask is None:             raise ValueError("No pixel mask provided")         y_embed = pixel...

[View in documentation](modeling_dab_detr.py_docs.md)

### `__init__`

Occurrences: 34

Context: ...snet[18,34,50,101] produce nans.     """      def __init__(self, n):         super().__init__()         self...

[View in documentation](modeling_dab_detr.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...bDetrDecoderLayer"]      @torch.no_grad()     def _init_weights(self, module):         std = self.config.init_std...

[View in documentation](modeling_dab_detr.py_docs.md)

### `_load_from_state_dict`

Occurrences: 2

Context: ...ter_buffer("running_var", torch.ones(n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata...

[View in documentation](modeling_dab_detr.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 3

Context: ...rt ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_dab_detr.py_docs.md)

### `_set_aux_loss`

Occurrences: 1

Context: ...tionalDETR/blob/master/models/dab_detr.py     def _set_aux_loss(self, outputs_class, outputs_coord):         retu...

[View in documentation](modeling_dab_detr.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...       self.dropout = config.dropout         self.activation_dropout = config.activation_dropout         self.keep_que...

[View in documentation](modeling_dab_detr.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...config.decoder_ffn_dim, hidden_size)         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_dab_detr.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ..._size)         self.activation_fn = ACT2FN[config.activation_function]         self.dropout = config.dropout         se...

[View in documentation](modeling_dab_detr.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...eturned when `output_attentions=True` and `config.add_cross_attention=True` is passed or when `config.output_attentions...

[View in documentation](modeling_dab_detr.py_docs.md)

### `adds`

Occurrences: 3

Context: ...tputs of the Conditional DETR decoder. This class adds one attribute to     BaseModelOutputWithCrossAtte...

[View in documentation](modeling_dab_detr.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_dab_detr.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...eds.size()[:-1]          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_dab_detr.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_dab_detr.py_docs.md)

### `attention_dropout`

Occurrences: 6

Context: ...ads = config.encoder_attention_heads         self.attention_dropout = config.attention_dropout         self.head_dim ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `attention_head_dim`

Occurrences: 5

Context: ...n_dropout = config.attention_dropout         self.attention_head_dim = self.embed_dim // self.attention_heads         ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `attention_heads`

Occurrences: 15

Context: ...self.output_dim = config.hidden_size         self.attention_heads = config.decoder_attention_heads         self.att...

[View in documentation](modeling_dab_detr.py_docs.md)

### `attention_mask`

Occurrences: 28

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         object_qu...

[View in documentation](modeling_dab_detr.py_docs.md)

### `attn_output`

Occurrences: 22

Context: ...ttention_dropout, training=self.training)         attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...ype=torch.float32).to(query_states.dtype)         attn_probs = nn.functional.dropout(attn_weights, p=self.atte...

[View in documentation](modeling_dab_detr.py_docs.md)

### `attn_weights`

Occurrences: 22

Context: ...num_heads, self.head_dim).transpose(1, 2)         attn_weights = torch.matmul(query_states, key_states.transpose...

[View in documentation](modeling_dab_detr.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...Model from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from ...utils.backbone_utils impo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `aux_loss`

Occurrences: 1

Context: ...elf.num_patterns, self.hidden_size)          self.aux_loss = config.auxiliary_loss          # Initialize wei...

[View in documentation](modeling_dab_detr.py_docs.md)

### `auxiliary_loss`

Occurrences: 10

Context: ... hidden_size)`, *optional*, returned when `config.auxiliary_loss=True`):         Intermediate decoder activations,...

[View in documentation](modeling_dab_detr.py_docs.md)

### `auxiliary_outputs`

Occurrences: 8

Context: ...ieve the         unnormalized bounding boxes.     auxiliary_outputs (`list[Dict]`, *optional*):         Optional, onl...

[View in documentation](modeling_dab_detr.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...     auto_docstring,     logging, ) from ...utils.backbone_utils import load_backbone from .configuration_dab_detr...

[View in documentation](modeling_dab_detr.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: DabDetrConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `batch_size`

Occurrences: 62

Context: ...orch.FloatTensor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_len...

[View in documentation](modeling_dab_detr.py_docs.md)

### `bbox_embed`

Occurrences: 5

Context: ...size, self.hidden_size, 2         )          self.bbox_embed = None          # Default decoder_modulate_hw_att...

[View in documentation](modeling_dab_detr.py_docs.md)

### `bbox_embed_diff_each_layer`

Occurrences: 1

Context: ...idden_size, config.num_labels)          # Default bbox_embed_diff_each_layer is False         self.bbox_predictor = DabDetrMLP...

[View in documentation](modeling_dab_detr.py_docs.md)

### `bbox_predictor`

Occurrences: 6

Context: ...jectDetection):             init.constant_(module.bbox_predictor.layers[-1].weight, 0)             init.constant_(...

[View in documentation](modeling_dab_detr.py_docs.md)

### `bbox_with_refinement`

Occurrences: 3

Context: ...gmoid = inverse_sigmoid(reference_points)         bbox_with_refinement = self.bbox_predictor(intermediate_hidden_states)...

[View in documentation](modeling_dab_detr.py_docs.md)

### `bias_value`

Occurrences: 2

Context: ...b or 1 / (self.config.num_labels + 1)             bias_value = -math.log((1 - prior_prob) / prior_prob)       ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `center_x`

Occurrences: 1

Context: ...oxes coordinates for all queries, represented as (center_x, center_y, width, height). These         values a...

[View in documentation](modeling_dab_detr.py_docs.md)

### `center_y`

Occurrences: 1

Context: ...inates for all queries, represented as (center_x, center_y, width, height). These         values are normali...

[View in documentation](modeling_dab_detr.py_docs.md)

### `class_embed`

Occurrences: 4

Context: ...) / prior_prob)             init.constant_(module.class_embed.bias, bias_value)         elif isinstance(module,...

[View in documentation](modeling_dab_detr.py_docs.md)

### `class_labels`

Occurrences: 1

Context: ...ining at least the             following 2 keys: 'class_labels' and 'boxes' (the class labels and bounding boxes...

[View in documentation](modeling_dab_detr.py_docs.md)

### `conditional_detr`

Occurrences: 6

Context: ...sses.     """ ) # Copied from transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrDecoderO...

[View in documentation](modeling_dab_detr.py_docs.md)

### `configuration_dab_detr`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_dab_detr import DabDetrConfig   logger = logging.get_logge...

[View in documentation](modeling_dab_detr.py_docs.md)

### `conv_encoder`

Occurrences: 6

Context: ...lutional encoder.     """      def __init__(self, conv_encoder, position_embedding):         super().__init__() ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `cross_attentions`

Occurrences: 7

Context: ...BaseModelOutputWithCrossAttentions):     r"""     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_dab_detr.py_docs.md)

### `cross_attn`

Occurrences: 4

Context: ...yer_norm = nn.LayerNorm(hidden_size)         self.cross_attn = DabDetrAttention(config, is_cross=True)        ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `cross_attn_key_content_proj`

Occurrences: 2

Context: ... nn.Linear(hidden_size, hidden_size)         self.cross_attn_key_content_proj = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_dab_detr.py_docs.md)

### `cross_attn_key_pos_proj`

Occurrences: 2

Context: ... nn.Linear(hidden_size, hidden_size)         self.cross_attn_key_pos_proj = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_dab_detr.py_docs.md)

### `cross_attn_layer_norm`

Occurrences: 2

Context: ...ads = config.decoder_attention_heads         self.cross_attn_layer_norm = nn.LayerNorm(hidden_size)         self.cross_at...

[View in documentation](modeling_dab_detr.py_docs.md)

### `cross_attn_query_content_proj`

Occurrences: 2

Context: ...    hidden_size = config.hidden_size         self.cross_attn_query_content_proj = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_dab_detr.py_docs.md)

### `cross_attn_query_pos_proj`

Occurrences: 3

Context: ... nn.Linear(hidden_size, hidden_size)         self.cross_attn_query_pos_proj = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_dab_detr.py_docs.md)

### `cross_attn_query_pos_sine_proj`

Occurrences: 2

Context: ... nn.Linear(hidden_size, hidden_size)         self.cross_attn_query_pos_sine_proj = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_dab_detr.py_docs.md)

### `cross_attn_value_proj`

Occurrences: 2

Context: ... nn.Linear(hidden_size, hidden_size)         self.cross_attn_value_proj = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_dab_detr.py_docs.md)

### `cross_attn_weights`

Occurrences: 5

Context: ...del * 2)          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_dab_detr.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of the Conditional...

[View in documentation](modeling_dab_detr.py_docs.md)

### `dab_detr`

Occurrences: 3

Context: ...AutoImageProcessor.from_pretrained("IDEA-Research/dab_detr-base")         >>> model = AutoModel.from_pretrai...

[View in documentation](modeling_dab_detr.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...TR model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: .... """PyTorch DAB-DETR model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_dab_detr.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...er outputs consists of (dec_features, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...dden_size          # decoder outputs consists of (dec_features, dec_hidden, dec_attn)         decoder_outputs = ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_attention_heads`

Occurrences: 11

Context: ...hidden_size         self.attention_heads = config.decoder_attention_heads         self.attention_dropout = config.attention...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_attention_mask`

Occurrences: 6

Context: ..._mask: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     decoder_attentions: Optional[tuple[torch.FloatTensor]] = None     cr...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_cross_attention`

Occurrences: 1

Context: ...ntions:                 # decoder_self_attention, decoder_cross_attention, encoder_attentions                 output += (  ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...         self.fc1 = nn.Linear(hidden_size, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ...den_state: Optional[torch.FloatTensor] = None     decoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...ut_shape[-1]             )          for layer_id, decoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_layers`

Occurrences: 7

Context: ...den_states (`torch.FloatTensor` of shape `(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optiona...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_modulate_hw_attn`

Occurrences: 1

Context: ...        self.bbox_embed = None          # Default decoder_modulate_hw_attn is True         self.ref_anchor_head = DabDetrMLP...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_outputs`

Occurrences: 18

Context: ...s of (dec_features, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             inputs_embeds=queries...

[View in documentation](modeling_dab_detr.py_docs.md)

### `decoder_self_attention`

Occurrences: 1

Context: ...        elif output_attentions:                 # decoder_self_attention, decoder_cross_attention, encoder_attentions     ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `dim_t`

Occurrences: 7

Context: ...cale = 2 * math.pi     dim = hidden_size // 2     dim_t = torch.arange(dim, dtype=torch.float32, device=p...

[View in documentation](modeling_dab_detr.py_docs.md)

### `dim_tx`

Occurrences: 9

Context: ...ducibility of the original implementation         dim_tx = torch.arange(self.embedding_dim, dtype=torch.fl...

[View in documentation](modeling_dab_detr.py_docs.md)

### `dim_ty`

Occurrences: 9

Context: ...ducibility of the original implementation         dim_ty = torch.arange(self.embedding_dim, dtype=torch.fl...

[View in documentation](modeling_dab_detr.py_docs.md)

### `embed_dim`

Occurrences: 11

Context: ...ch x Time x Channel"""         batch_size, q_len, embed_dim = hidden_states.size()         # add position emb...

[View in documentation](modeling_dab_detr.py_docs.md)

### `embedding_dim`

Occurrences: 7

Context: ...nit__()         self.config = config         self.embedding_dim = config.hidden_size / 2         self.temperature...

[View in documentation](modeling_dab_detr.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...onfig.hidden_size         self.num_heads = config.encoder_attention_heads         self.attention_dropout = config.attention...

[View in documentation](modeling_dab_detr.py_docs.md)

### `encoder_attention_mask`

Occurrences: 7

Context: ...t_queries: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         query_sin...

[View in documentation](modeling_dab_detr.py_docs.md)

### `encoder_attentions`

Occurrences: 5

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     encoder_attentions: Optional[tuple[torch.FloatTensor]] = None   # Co...

[View in documentation](modeling_dab_detr.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...    self.fc1 = nn.Linear(self.hidden_size, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `encoder_hidden_states`

Occurrences: 20

Context: ...den_state: Optional[torch.FloatTensor] = None     encoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_dab_detr.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 5

Context: ...ns: Optional[tuple[torch.FloatTensor]] = None     encoder_last_hidden_state: Optional[torch.FloatTensor] = None     encoder_h...

[View in documentation](modeling_dab_detr.py_docs.md)

### `encoder_layer`

Occurrences: 3

Context: ... = () if output_attentions else None          for encoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_dab_detr.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Dab...

[View in documentation](modeling_dab_detr.py_docs.md)

### `encoder_outputs`

Occurrences: 24

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[torch.FloatTensor] = None,         inpu...

[View in documentation](modeling_dab_detr.py_docs.md)

### `encoder_sequence_length`

Occurrences: 1

Context: ...der_hidden_states (`torch.FloatTensor` of shape `(encoder_sequence_length, batch_size, hidden_size)`, *optional*):         ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ask(attention_mask, inputs_embeds.dtype)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_dab_detr.py_docs.md)

### `error_msgs`

Occurrences: 2

Context: ..._metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix +...

[View in documentation](modeling_dab_detr.py_docs.md)

### `feature_map`

Occurrences: 10

Context: ...alues).feature_maps          out = []         for feature_map in features:             # downsample pixel_mask ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ... maps         features = self.model(pixel_values).feature_maps          out = []         for feature_map in feat...

[View in documentation](modeling_dab_detr.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...    hidden_size = config.hidden_size         self.final_layer_norm = nn.LayerNorm(hidden_size)         self.fc1 = nn...

[View in documentation](modeling_dab_detr.py_docs.md)

### `flattened_features`

Occurrences: 4

Context: ...sequence_length, batch_size, hidden_size)         flattened_features = projected_feature_map.flatten(2).permute(0, 2, ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `flattened_mask`

Occurrences: 5

Context: ...does not return downsampled pixel mask")          flattened_mask = mask.flatten(1)          # Second, apply 1x1 co...

[View in documentation](modeling_dab_detr.py_docs.md)

### `forward`

Occurrences: 20

Context: ...s, unexpected_keys, error_msgs         )      def forward(self, x):         # move reshapes to the beginnin...

[View in documentation](modeling_dab_detr.py_docs.md)

### `freeze_backbone`

Occurrences: 1

Context: ...coder(self):         return self.encoder      def freeze_backbone(self):         for name, param in self.backbone.c...

[View in documentation](modeling_dab_detr.py_docs.md)

### `from`

Occurrences: 41

Context: ...cense. """PyTorch DAB-DETR model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_dab_detr.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("IDEA-Research/dab_detr-base")         >>> model ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `gen_sine_position_embeddings`

Occurrences: 2

Context: ... sine positional embedding for 4d coordinates def gen_sine_position_embeddings(pos_tensor, hidden_size=256):     """     This fu...

[View in documentation](modeling_dab_detr.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_encoder(self):         return self.encoder      def freez...

[View in documentation](modeling_dab_detr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._dab_detr import DabDetrConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...if config.normalize_before else None         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_dab_detr.py_docs.md)

### `h_embed`

Occurrences: 2

Context: ..._w[:, :, 1::2].cos()), dim=3).flatten(2)          h_embed = pos_tensor[:, :, 3] * scale         pos_h = h_e...

[View in documentation](modeling_dab_detr.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...n_dropout = config.attention_dropout         self.head_dim = self.hidden_size // self.num_heads         if s...

[View in documentation](modeling_dab_detr.py_docs.md)

### `height_width`

Occurrences: 4

Context: ...queries, n_model = query_content.shape         _, height_width, _ = key_content.shape          key_pos = self.cr...

[View in documentation](modeling_dab_detr.py_docs.md)

### `hidden_dim`

Occurrences: 10

Context: ...tr.py      """      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `hidden_size`

Occurrences: 105

Context: ...`(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optional*, returned when `config.auxiliary_lo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `hidden_states`

Occurrences: 119

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_dab_detr.py_docs.md)

### `hidden_states_original`

Occurrences: 2

Context: ...       if object_queries is not None:             hidden_states_original = hidden_states             hidden_states = hidde...

[View in documentation](modeling_dab_detr.py_docs.md)

### `https`

Occurrences: 2

Context: ... a bounding box w.r.t. an image.      Copied from https://github.com/facebookresearch/detr/blob/master/mo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("IDEA-Resear...

[View in documentation](modeling_dab_detr.py_docs.md)

### `init_std`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.init_std         xavier_std = self.config.init_xavier_std ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `init_xavier_std`

Occurrences: 1

Context: ....config.init_std         xavier_std = self.config.init_xavier_std          if isinstance(module, DabDetrMHAttention...

[View in documentation](modeling_dab_detr.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_dab_detr.py_docs.md)

### `initializer_bias_prior_prob`

Occurrences: 1

Context: ...r focal loss             prior_prob = self.config.initializer_bias_prior_prob or 1 / (self.config.num_labels + 1)             b...

[View in documentation](modeling_dab_detr.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ...r/models/detr.py      """      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         sup...

[View in documentation](modeling_dab_detr.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = [r"DabDetrConvE...

[View in documentation](modeling_dab_detr.py_docs.md)

### `input_projection`

Occurrences: 2

Context: ...e          # Create projection layer         self.input_projection = nn.Conv2d(             self.backbone.intermedia...

[View in documentation](modeling_dab_detr.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...        hidden_states = inputs_embeds             input_shape = inputs_embeds.size()[:-1]          # decoder la...

[View in documentation](modeling_dab_detr.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...m] + h, h + [output_dim]))      def forward(self, input_tensor):         for i, layer in enumerate(self.layers):...

[View in documentation](modeling_dab_detr.py_docs.md)

### `inputs_embeds`

Occurrences: 18

Context: ...st_init()      def forward(         self,         inputs_embeds,         attention_mask,         object_queries, ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 2

Context: ...kbone)         self.model = backbone         self.intermediate_channel_sizes = self.model.channels      def forward(self, pixe...

[View in documentation](modeling_dab_detr.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 16

Context: ...eighted average in the cross-attention heads.     intermediate_hidden_states (`torch.FloatTensor` of shape `(config.decoder_la...

[View in documentation](modeling_dab_detr.py_docs.md)

### `intermedieate_hidden_states`

Occurrences: 1

Context: ...ctDetectionOutput doesn't have reference points + intermedieate_hidden_states we cut down.             return ((loss, loss_dict...

[View in documentation](modeling_dab_detr.py_docs.md)

### `inverse_sigmoid`

Occurrences: 4

Context: ...(-1)}")     return pos.to(pos_tensor.dtype)   def inverse_sigmoid(x, eps=1e-5):     x = x.clamp(min=0, max=1)     x...

[View in documentation](modeling_dab_detr.py_docs.md)

### `is_cross`

Occurrences: 3

Context: ..._(self, config: DabDetrConfig, bias: bool = True, is_cross: bool = False):         super().__init__()       ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `is_first`

Occurrences: 8

Context: ...e):     def __init__(self, config: DabDetrConfig, is_first: bool = False):         super().__init__()       ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `iter_update`

Occurrences: 1

Context: ...ize, config.hidden_size, 4, 3)          # Default iter_update is True         self.model.decoder.bbox_embed = s...

[View in documentation](modeling_dab_detr.py_docs.md)

### `k_linear`

Occurrences: 5

Context: ...trMHAttentionMap):             init.zeros_(module.k_linear.bias)             init.zeros_(module.q_linear.bia...

[View in documentation](modeling_dab_detr.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.k_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modeling_dab_detr.py_docs.md)

### `keep_query_pos`

Occurrences: 6

Context: ...etrAttention(config, is_cross=True)          self.keep_query_pos = config.keep_query_pos          if not self.keep...

[View in documentation](modeling_dab_detr.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...termediate_channel_sizes[-1], config.hidden_size, kernel_size=1         )         self.backbone = DabDetrConvMo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `key_content`

Occurrences: 6

Context: ...query_pos_proj(query_position_embeddings)         key_content = self.self_attn_key_content_proj(hidden_states) ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `key_pos`

Occurrences: 7

Context: ...self_attn_key_content_proj(hidden_states)         key_pos = self.self_attn_key_pos_proj(query_position_embe...

[View in documentation](modeling_dab_detr.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...self.q_proj(hidden_states) * self.scaling         key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modeling_dab_detr.py_docs.md)

### `key_value_states`

Occurrences: 1

Context: ...t_queries: Optional[torch.Tensor] = None,         key_value_states: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_dab_detr.py_docs.md)

### `keys_per_head`

Occurrences: 2

Context: ...heads, self.hidden_dim // self.num_heads)         keys_per_head = k.view(k.shape[0], self.num_heads, self.hidden_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `labels`

Occurrences: 9

Context: ...nsor` of shape `(1,)`, *optional*, returned when `labels` are provided)):         Total loss as a linear c...

[View in documentation](modeling_dab_detr.py_docs.md)

### `last_hidden_state`

Occurrences: 13

Context: ...DetrModelOutput(Seq2SeqModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_dab_detr.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...batch_size, num_queries, hidden_size)         >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_dab_detr.py_docs.md)

### `layer_id`

Occurrences: 5

Context: ...           [DabDetrDecoderLayer(config, is_first=(layer_id == 0)) for layer_id in range(config.decoder_layer...

[View in documentation](modeling_dab_detr.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ...ueries = object_queries * pos_scales              layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...   logging, ) from ...utils.backbone_utils import load_backbone from .configuration_dab_detr import DabDetrConfig...

[View in documentation](modeling_dab_detr.py_docs.md)

### `local_metadata`

Occurrences: 2

Context: ...rom_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msg...

[View in documentation](modeling_dab_detr.py_docs.md)

### `logits`

Occurrences: 13

Context: ...ng the individual losses. Useful for logging.     logits (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_dab_detr.py_docs.md)

### `loss_dict`

Occurrences: 7

Context: ...generalized         scale-invariant IoU loss.     loss_dict (`Dict`, *optional*):         A dictionary contai...

[View in documentation](modeling_dab_detr.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...        loss, loss_dict, auxiliary_outputs = self.loss_function(                 logits, labels, self.device, pre...

[View in documentation](modeling_dab_detr.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...DabDetrConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...f mask is not None:             weights = weights.masked_fill(mask.unsqueeze(1).unsqueeze(1), torch.finfo(weigh...

[View in documentation](modeling_dab_detr.py_docs.md)

### `math`

Occurrences: 4

Context: ...he License. """PyTorch DAB-DETR model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_dab_detr.py_docs.md)

### `memory_key_padding_mask`

Occurrences: 8

Context: ...ts_embeds,         encoder_hidden_states,         memory_key_padding_mask,         object_queries,         query_position_e...

[View in documentation](modeling_dab_detr.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_b...

[View in documentation](modeling_dab_detr.py_docs.md)

### `model_outputs`

Occurrences: 14

Context: ...model to obtain encoder + decoder outputs         model_outputs = self.model(             pixel_values,          ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_dab_detr.py_docs.md)

### `modeling_conditional_detr`

Occurrences: 6

Context: ... Copied from transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrDecoderOutput with ConditionalDetr...

[View in documentation](modeling_dab_detr.py_docs.md)

### `modeling_detr`

Occurrences: 11

Context: ...     """ ) # Copied from transformers.models.detr.modeling_detr.DetrObjectDetectionOutput with Detr->DabDetr clas...

[View in documentation](modeling_dab_detr.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_dab_detr.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossA...

[View in documentation](modeling_dab_detr.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...utWithCrossAttentions, Seq2SeqModelOutput from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `n_model`

Occurrences: 7

Context: ..._hidden_states)          batch_size, num_queries, n_model = query_content.shape         _, height_width, _ ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `n_pat`

Occurrences: 2

Context: ...       .permute(1, 0, 2)             )  # bs, n_q*n_pat, hidden_size             reference_position_embed...

[View in documentation](modeling_dab_detr.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...input model     """     for name, module in model.named_children():         if isinstance(module, nn.BatchNorm2d):...

[View in documentation](modeling_dab_detr.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...r name, param in self.backbone.conv_encoder.model.named_parameters():             param.requires_grad_(False)      d...

[View in documentation](modeling_dab_detr.py_docs.md)

### `new_module`

Occurrences: 6

Context: ...f isinstance(module, nn.BatchNorm2d):             new_module = DabDetrFrozenBatchNorm2d(module.num_features)  ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `new_reference_points`

Occurrences: 6

Context: ...  if self.bbox_embed is not None:                 new_reference_points = self.bbox_embed(hidden_states)                 ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...atch norm by frozen batch norm         with torch.no_grad():             replace_batch_norm(backbone)      ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `normalize_before`

Occurrences: 1

Context: ...norm = nn.LayerNorm(config.hidden_size) if config.normalize_before else None         self.gradient_checkpointing = F...

[View in documentation](modeling_dab_detr.py_docs.md)

### `normalize_fact`

Occurrences: 2

Context: ...r(query_dim, hidden_dim, bias=bias)          self.normalize_fact = float(hidden_dim / self.num_heads) ** -0.5     ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `num_batches_tracked`

Occurrences: 1

Context: ...   ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_batches_tracked_key in state_dict...

[View in documentation](modeling_dab_detr.py_docs.md)

### `num_batches_tracked_key`

Occurrences: 3

Context: ..._keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_b...

[View in documentation](modeling_dab_detr.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...   # pixel_values should be of shape (batch_size, num_channels, height, width)         # pixel_mask should be of...

[View in documentation](modeling_dab_detr.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ....FloatTensor` of shape `(batch_size, num_queries, num_classes + 1)`):         Classification logits (including ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...     new_module = DabDetrFrozenBatchNorm2d(module.num_features)              if module.weight.device != torch.de...

[View in documentation](modeling_dab_detr.py_docs.md)

### `num_heads`

Occurrences: 21

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Atte...

[View in documentation](modeling_dab_detr.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...g.initializer_bias_prior_prob or 1 / (self.config.num_labels + 1)             bias_value = -math.log((1 - prio...

[View in documentation](modeling_dab_detr.py_docs.md)

### `num_layers`

Occurrences: 7

Context: ...__init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init__()         self.num_lay...

[View in documentation](modeling_dab_detr.py_docs.md)

### `num_patterns`

Occurrences: 10

Context: ...lf.num_queries = config.num_queries          self.num_patterns = config.num_patterns         if not isinstance(s...

[View in documentation](modeling_dab_detr.py_docs.md)

### `num_queries`

Occurrences: 23

Context: ...or` of shape `(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optional*, returned when `config...

[View in documentation](modeling_dab_detr.py_docs.md)

### `number_of_anchor_points`

Occurrences: 1

Context: ....FloatTensor` of shape `(num_queries, batch_size, number_of_anchor_points)`):                 Position embeddings that are ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `obj_center`

Occurrences: 4

Context: ...ll_hidden_states += (hidden_states,)              obj_center = reference_points[..., : self.config.query_dim] ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `object_queries`

Occurrences: 35

Context: ...tion_mask: Optional[torch.Tensor] = None,         object_queries: Optional[torch.Tensor] = None,         key_value...

[View in documentation](modeling_dab_detr.py_docs.md)

### `object_queries_list`

Occurrences: 2

Context: ...ape (batch_size, height, width)         features, object_queries_list = self.backbone(pixel_values, pixel_mask)        ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...n_size, self.hidden_size, bias=bias)         self.out_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modeling_dab_detr.py_docs.md)

### `output_attentions`

Occurrences: 69

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` and `config.add_cross_attention=True` is pa...

[View in documentation](modeling_dab_detr.py_docs.md)

### `output_dim`

Occurrences: 11

Context: ... if is_cross else config.hidden_size         self.output_dim = config.hidden_size         self.attention_heads...

[View in documentation](modeling_dab_detr.py_docs.md)

### `output_hidden_states`

Occurrences: 42

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_dab_detr.py_docs.md)

### `output_intermediate_hidden_states`

Occurrences: 3

Context: ...   all_hidden_states += (hidden_states,)          output_intermediate_hidden_states = torch.stack(intermediate)         output_refere...

[View in documentation](modeling_dab_detr.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...ling = self.attention_head_dim**-0.5         self.output_proj = nn.Linear(self.output_dim, self.output_dim, bia...

[View in documentation](modeling_dab_detr.py_docs.md)

### `output_reference_points`

Occurrences: 3

Context: ...hidden_states = torch.stack(intermediate)         output_reference_points = torch.stack(ref_points)          if not return_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `outputs_class`

Occurrences: 5

Context: ...er/models/dab_detr.py     def _set_aux_loss(self, outputs_class, outputs_coord):         return [{"logits": a, "p...

[View in documentation](modeling_dab_detr.py_docs.md)

### `outputs_coord`

Occurrences: 5

Context: ...etr.py     def _set_aux_loss(self, outputs_class, outputs_coord):         return [{"logits": a, "pred_boxes": b} ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_dab_detr.py_docs.md)

### `pixel_mask`

Occurrences: 20

Context: ...    def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):         # send pixel_values throu...

[View in documentation](modeling_dab_detr.py_docs.md)

### `pixel_values`

Occurrences: 18

Context: ...izes = self.model.channels      def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):        ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `pos_h`

Occurrences: 5

Context: ...    h_embed = pos_tensor[:, :, 3] * scale         pos_h = h_embed[:, :, None] / dim_t         pos_h = tor...

[View in documentation](modeling_dab_detr.py_docs.md)

### `pos_scaler`

Occurrences: 1

Context: ...den_states)             # we add object_queries * pos_scaler as extra input to the encoder_layer             s...

[View in documentation](modeling_dab_detr.py_docs.md)

### `pos_scales`

Occurrences: 2

Context: ...den_states,)             # pos scaler             pos_scales = self.query_scale(hidden_states)             # w...

[View in documentation](modeling_dab_detr.py_docs.md)

### `pos_tensor`

Occurrences: 11

Context: ...r 4d coordinates def gen_sine_position_embeddings(pos_tensor, hidden_size=256):     """     This function comp...

[View in documentation](modeling_dab_detr.py_docs.md)

### `pos_transformation`

Occurrences: 2

Context: ... do not apply transformation over p_s             pos_transformation = 1 if layer_id == 0 else self.query_scale(hidden...

[View in documentation](modeling_dab_detr.py_docs.md)

### `pos_w`

Occurrences: 5

Context: ...    w_embed = pos_tensor[:, :, 2] * scale         pos_w = w_embed[:, :, None] / dim_t         pos_w = tor...

[View in documentation](modeling_dab_detr.py_docs.md)

### `pos_x`

Occurrences: 10

Context: ..._tx.copy_(self.temperature_width**dim_tx)         pos_x = x_embed[:, :, :, None] / dim_tx          # We u...

[View in documentation](modeling_dab_detr.py_docs.md)

### `pos_y`

Occurrences: 10

Context: ...ty.copy_(self.temperature_height**dim_ty)         pos_y = y_embed[:, :, :, None] / dim_ty          pos_x ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `position_embedding`

Occurrences: 4

Context: ...er.     """      def __init__(self, conv_encoder, position_embedding):         super().__init__()         self.conv_en...

[View in documentation](modeling_dab_detr.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         inputs_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `post_process_object_detection`

Occurrences: 2

Context: ...le padding). You can use [`~DabDetrImageProcessor.post_process_object_detection`] to retrieve the         unnormalized bounding b...

[View in documentation](modeling_dab_detr.py_docs.md)

### `pred_boxes`

Occurrences: 10

Context: ...logits (including no-object) for all queries.     pred_boxes (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_dab_detr.py_docs.md)

### `prediction`

Occurrences: 1

Context: ...a negative log-likehood (cross-entropy) for class prediction and a         bounding box loss. The latter is de...

[View in documentation](modeling_dab_detr.py_docs.md)

### `prior_prob`

Occurrences: 4

Context: ...predictor.layers[-1].bias, 0)              # init prior_prob setting for focal loss             prior_prob = s...

[View in documentation](modeling_dab_detr.py_docs.md)

### `projected_feature_map`

Occurrences: 2

Context: ...dimension to hidden_size (256 by default)         projected_feature_map = self.input_projection(feature_map)          # T...

[View in documentation](modeling_dab_detr.py_docs.md)

### `q_len`

Occurrences: 9

Context: ...pe: Batch x Time x Channel"""         batch_size, q_len, embed_dim = hidden_states.size()         # add p...

[View in documentation](modeling_dab_detr.py_docs.md)

### `q_linear`

Occurrences: 4

Context: ...ule.k_linear.bias)             init.zeros_(module.q_linear.bias)             init.xavier_uniform_(module.k_l...

[View in documentation](modeling_dab_detr.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...n_size, self.hidden_size, bias=bias)         self.q_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modeling_dab_detr.py_docs.md)

### `queries_per_head`

Occurrences: 2

Context: ...ze(-1).unsqueeze(-1), self.k_linear.bias)         queries_per_head = q.view(q.shape[0], q.shape[1], self.num_heads, ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `query_content`

Occurrences: 6

Context: ...,     ):         residual = hidden_states         query_content = self.self_attn_query_content_proj(hidden_states...

[View in documentation](modeling_dab_detr.py_docs.md)

### `query_dim`

Occurrences: 11

Context: ...f.ref_point_head = DabDetrMLP(             config.query_dim // 2 * self.hidden_size, self.hidden_size, self.h...

[View in documentation](modeling_dab_detr.py_docs.md)

### `query_pos`

Occurrences: 6

Context: ...lf_attn_query_content_proj(hidden_states)         query_pos = self.self_attn_query_pos_proj(query_position_em...

[View in documentation](modeling_dab_detr.py_docs.md)

### `query_position_embeddings`

Occurrences: 16

Context: ...elf,         hidden_states: torch.Tensor,         query_position_embeddings: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_dab_detr.py_docs.md)

### `query_refpoint_embeddings`

Occurrences: 6

Context: ...abDetrSinePositionEmbedding(config)          self.query_refpoint_embeddings = nn.Embedding(config.num_queries, config.query_d...

[View in documentation](modeling_dab_detr.py_docs.md)

### `query_scale`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.query_scale = DabDetrMLP(config.hidden_size, config.hidden_si...

[View in documentation](modeling_dab_detr.py_docs.md)

### `query_sine_embed`

Occurrences: 16

Context: ...tion_mask: Optional[torch.Tensor] = None,         query_sine_embed: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_dab_detr.py_docs.md)

### `query_states`

Occurrences: 10

Context: ..._states = hidden_states + object_queries          query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `random_refpoints_xy`

Occurrences: 3

Context: ...onfig.num_queries, config.query_dim)         self.random_refpoints_xy = config.random_refpoints_xy         if self.rand...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ref_anchor_head`

Occurrences: 2

Context: ...ult decoder_modulate_hw_attn is True         self.ref_anchor_head = DabDetrMLP(self.hidden_size, self.hidden_size, ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ref_point_head`

Occurrences: 2

Context: ...f.hidden_size, self.hidden_size, 2)          self.ref_point_head = DabDetrMLP(             config.query_dim // 2 *...

[View in documentation](modeling_dab_detr.py_docs.md)

### `ref_points`

Occurrences: 3

Context: ...nts = query_position_embeddings.sigmoid()         ref_points = [reference_points]          # expand encoder at...

[View in documentation](modeling_dab_detr.py_docs.md)

### `reference_anchor_size`

Occurrences: 3

Context: ...  # modulated Height Width attentions             reference_anchor_size = self.ref_anchor_head(hidden_states).sigmoid()  ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `reference_before_sigmoid`

Occurrences: 2

Context: ...ss_embed(intermediate_hidden_states[-1])          reference_before_sigmoid = inverse_sigmoid(reference_points)         bbox_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `reference_points`

Occurrences: 19

Context: ...ach of them gone through a         layernorm.     reference_points (`torch.FloatTensor` of shape `(config.decoder_la...

[View in documentation](modeling_dab_detr.py_docs.md)

### `reference_position_embeddings`

Occurrences: 5

Context: ...ries_list[-1].flatten(2).permute(0, 2, 1)         reference_position_embeddings = self.query_refpoint_embeddings.weight.unsqueeze...

[View in documentation](modeling_dab_detr.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...self, n):         super().__init__()         self.register_buffer("weight", torch.ones(n))         self.register_bu...

[View in documentation](modeling_dab_detr.py_docs.md)

### `replace_batch_norm`

Occurrences: 4

Context: ...opied from transformers.models.detr.modeling_detr.replace_batch_norm with Detr->DabDetr def replace_batch_norm(model):...

[View in documentation](modeling_dab_detr.py_docs.md)

### `requests`

Occurrences: 4

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_dab_detr.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...self.query_refpoint_embeddings.weight.data[:, :2].requires_grad = False          # Create projection layer       ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `requires_grad_`

Occurrences: 2

Context: ...coder.model.named_parameters():             param.requires_grad_(False)      def unfreeze_backbone(self):         ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `reset_parameters`

Occurrences: 1

Context: ... isinstance(module, nn.PReLU):             module.reset_parameters()   # Modified from transformers.models.detr.mode...

[View in documentation](modeling_dab_detr.py_docs.md)

### `return_dict`

Occurrences: 32

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ):         r"""      ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> # forward pass         >>> out...

[View in documentation](modeling_dab_detr.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...ce)     dim_t = 10000 ** (2 * torch.div(dim_t, 2, rounding_mode="floor") / dim)     x_embed = pos_tensor[:, :, 0]...

[View in documentation](modeling_dab_detr.py_docs.md)

### `running_mean`

Occurrences: 6

Context: ...s", torch.zeros(n))         self.register_buffer("running_mean", torch.zeros(n))         self.register_buffer("r...

[View in documentation](modeling_dab_detr.py_docs.md)

### `running_var`

Occurrences: 6

Context: ...n", torch.zeros(n))         self.register_buffer("running_var", torch.ones(n))      def _load_from_state_dict( ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `scaled_object_queries`

Occurrences: 2

Context: ...r as extra input to the encoder_layer             scaled_object_queries = object_queries * pos_scales              layer_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...fig.hidden_size, config.hidden_size)         self.self_attn = DabDetrAttention(config)         self.self_attn...

[View in documentation](modeling_dab_detr.py_docs.md)

### `self_attn_key_content_proj`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.self_attn_key_content_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_dab_detr.py_docs.md)

### `self_attn_key_pos_proj`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.self_attn_key_pos_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_dab_detr.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...self_attn = DabDetrAttention(config)         self.self_attn_layer_norm = nn.LayerNorm(config.hidden_size)      def forwa...

[View in documentation](modeling_dab_detr.py_docs.md)

### `self_attn_query_content_proj`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.self_attn_query_content_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_dab_detr.py_docs.md)

### `self_attn_query_pos_proj`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.self_attn_query_pos_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_dab_detr.py_docs.md)

### `self_attn_value_proj`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.self_attn_value_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_dab_detr.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ... more detail.          """         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_dab_detr.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...orch.FloatTensor`): input to the layer of shape `(seq_len, batch, embed_dim)`             attention_mask (`...

[View in documentation](modeling_dab_detr.py_docs.md)

### `sequence_length`

Occurrences: 14

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Attentions weights of...

[View in documentation](modeling_dab_detr.py_docs.md)

### `sine_position_embedding_scale`

Occurrences: 1

Context: ...= config.temperature_width         scale = config.sine_position_embedding_scale         if scale is None:             scale = 2 *...

[View in documentation](modeling_dab_detr.py_docs.md)

### `source_len`

Occurrences: 3

Context: ...: attention mask of size                 `(batch, source_len)` where padding elements are indicated by very la...

[View in documentation](modeling_dab_detr.py_docs.md)

### `source_seq_len`

Occurrences: 2

Context: ...size, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_dab_detr.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, un...

[View in documentation](modeling_dab_detr.py_docs.md)

### `target_len`

Occurrences: 2

Context: ...ttention mask of size                 `(batch, 1, target_len, source_len)` where padding elements are indicate...

[View in documentation](modeling_dab_detr.py_docs.md)

### `target_seq_len`

Occurrences: 2

Context: ...       # [batch_size, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = _pr...

[View in documentation](modeling_dab_detr.py_docs.md)

### `target_sizes`

Occurrences: 3

Context: ...l VOC format (xmin, ymin, xmax, ymax)         >>> target_sizes = torch.tensor([(image.height, image.width)])    ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `temperature_height`

Occurrences: 4

Context: ...bedding_dim = config.hidden_size / 2         self.temperature_height = config.temperature_height         self.temperat...

[View in documentation](modeling_dab_detr.py_docs.md)

### `temperature_width`

Occurrences: 4

Context: ...e_height = config.temperature_height         self.temperature_width = config.temperature_width         scale = config...

[View in documentation](modeling_dab_detr.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...    memory_key_padding_mask, inputs_embeds.dtype, tgt_len=input_shape[-1]             )          for layer_...

[View in documentation](modeling_dab_detr.py_docs.md)

### `torch`

Occurrences: 146

Context: ...aclass from typing import Optional, Union  import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_dab_detr.py_docs.md)

### `torchvision.misc.ops`

Occurrences: 1

Context: ...affine parameters are fixed.      Copy-paste from torchvision.misc.ops with added eps before rqsrt, without which any ot...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers`

Occurrences: 19

Context: ...iary     decoding losses.     """ ) # Copied from transformers.models.conditional_detr.modeling_conditional_detr...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrAttention`

Occurrences: 1

Context: ...eturn attn_output, attn_weights   # Modified from transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrAttention with ConditionalDetr->DABDETR,Conditional DETR->D...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrDecoder`

Occurrences: 1

Context: ...ntions=all_attentions         )   # Modified from transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrDecoder with ConditionalDetr->DabDetr,Conditional DETR->D...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrDecoderLayer`

Occurrences: 1

Context: ...ights,)          return outputs   # Modified from transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrDecoderLayer with ConditionalDetr->DabDetr class DabDetrDecode...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrDecoderOutput`

Occurrences: 1

Context: ...iary     decoding losses.     """ ) # Copied from transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrDecoderOutput with ConditionalDetr->DabDetr,Conditional DETR->D...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrModelOutput`

Occurrences: 1

Context: ...iary decoding     losses.     """ ) # Copied from transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrModelOutput with ConditionalDetr->DabDetr,Conditional DETR->D...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrSinePositionEmbedding`

Occurrences: 1

Context: ...type))          return out, pos   # Modified from transformers.models.conditional_detr.modeling_conditional_detr.ConditionalDetrSinePositionEmbedding with ConditionalDetr->DabDetr class DabDetrSinePo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrAttention`

Occurrences: 1

Context: ...)     return torch.log(x1 / x2)   # Modified from transformers.models.detr.modeling_detr.DetrAttention class DetrAttention(nn.Module):     """     Multi...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrConvEncoder`

Occurrences: 1

Context: ...     replace_batch_norm(module)   # Modified from transformers.models.detr.modeling_detr.DetrConvEncoder with Detr->DabDetr class DabDetrConvEncoder(nn.Mo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrConvModel`

Occurrences: 1

Context: ...re_map, mask))         return out   # Copied from transformers.models.detr.modeling_detr.DetrConvModel with Detr->DabDetr class DabDetrConvModel(nn.Modu...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrEncoder`

Occurrences: 1

Context: ...      module.reset_parameters()   # Modified from transformers.models.detr.modeling_detr.DetrEncoder with Detr->DabDetr,DETR->ConditionalDETR class Da...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrEncoderLayer`

Occurrences: 1

Context: ...)          return hidden_states   # Modified from transformers.models.detr.modeling_detr.DetrEncoderLayer with DetrEncoderLayer->DabDetrEncoderLayer,DetrCo...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrFrozenBatchNorm2d`

Occurrences: 1

Context: ...[tuple[torch.FloatTensor]] = None   # Copied from transformers.models.detr.modeling_detr.DetrFrozenBatchNorm2d with Detr->DabDetr class DabDetrFrozenBatchNorm2d...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrMHAttentionMap`

Occurrences: 1

Context: ...oints=reference_points,         )   # Copied from transformers.models.detr.modeling_detr.DetrMHAttentionMap with Detr->DabDetr class DabDetrMHAttentionMap(nn...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrMLPPredictionHead`

Occurrences: 1

Context: ...eights)          return outputs   # Modified from transformers.models.detr.modeling_detr.DetrMLPPredictionHead with DetrMLPPredictionHead->DabDetrMLP class DabD...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrObjectDetectionOutput`

Occurrences: 1

Context: ...DetrForObjectDetection`].     """ ) # Copied from transformers.models.detr.modeling_detr.DetrObjectDetectionOutput with Detr->DabDetr class DabDetrObjectDetectionOu...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrPreTrainedModel`

Occurrences: 1

Context: ...or)         return input_tensor   # Modified from transformers.models.detr.modeling_detr.DetrPreTrainedModel with Detr->DabDetr @auto_docstring class DabDetrP...

[View in documentation](modeling_dab_detr.py_docs.md)

### `transformers.models.detr.modeling_detr.replace_batch_norm`

Occurrences: 1

Context: ...e         return x * scale + bias   # Copied from transformers.models.detr.modeling_detr.replace_batch_norm with Detr->DabDetr def replace_batch_norm(model):...

[View in documentation](modeling_dab_detr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_dab_detr.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...ct, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_ke...

[View in documentation](modeling_dab_detr.py_docs.md)

### `unfreeze_backbone`

Occurrences: 1

Context: ...             param.requires_grad_(False)      def unfreeze_backbone(self):         for name, param in self.backbone.c...

[View in documentation](modeling_dab_detr.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states = inputs_embeds          #...

[View in documentation](modeling_dab_detr.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...n_size, self.hidden_size, bias=bias)         self.v_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modeling_dab_detr.py_docs.md)

### `value_states`

Occurrences: 10

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states_original)          qu...

[View in documentation](modeling_dab_detr.py_docs.md)

### `values_head_dim`

Occurrences: 5

Context: ...)         # head dimension of values         self.values_head_dim = self.output_dim // self.attention_heads        ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `w_embed`

Occurrences: 2

Context: ...atten(2)     if pos_tensor.size(-1) == 4:         w_embed = pos_tensor[:, :, 2] * scale         pos_w = w_e...

[View in documentation](modeling_dab_detr.py_docs.md)

### `x_embed`

Occurrences: 7

Context: ...pixel_mask.cumsum(1, dtype=torch.float32)         x_embed = pixel_mask.cumsum(2, dtype=torch.float32)      ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `xavier_std`

Occurrences: 3

Context: ...dule):         std = self.config.init_std         xavier_std = self.config.init_xavier_std          if isinsta...

[View in documentation](modeling_dab_detr.py_docs.md)

### `xavier_uniform_`

Occurrences: 2

Context: ...nit.zeros_(module.q_linear.bias)             init.xavier_uniform_(module.k_linear.weight, gain=xavier_std)         ...

[View in documentation](modeling_dab_detr.py_docs.md)

### `y_embed`

Occurrences: 7

Context: ...aise ValueError("No pixel mask provided")         y_embed = pixel_mask.cumsum(1, dtype=torch.float32)      ...

[View in documentation](modeling_dab_detr.py_docs.md)

