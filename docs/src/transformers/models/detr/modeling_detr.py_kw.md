# Keywords: modeling_detr.py

**File**: `src/transformers/models/detr/modeling_detr.py`
**Keywords extracted**: 313

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_detr.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... """     Convolutional backbone, using either the AutoBackbone API or one from the timm library.      nn.BatchNo...

[View in documentation](modeling_detr.py_docs.md)

### `AutoImageProcessor`

Occurrences: 6

Context: ...   ```python         >>> from transformers import AutoImageProcessor, DetrModel         >>> from PIL import Image     ...

[View in documentation](modeling_detr.py_docs.md)

### `BaseModelOutput`

Occurrences: 8

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossAttentions, Seq2SeqModel...

[View in documentation](modeling_detr.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossAttentions, Seq2SeqModelOutput from ...modeling_utils import...

[View in documentation](modeling_detr.py_docs.md)

### `DetrAttention`

Occurrences: 4

Context: ...ng_type}")      return position_embedding   class DetrAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_detr.py_docs.md)

### `DetrConfig`

Occurrences: 11

Context: ...ort load_backbone from .configuration_detr import DetrConfig   if is_timm_available():     from timm import cr...

[View in documentation](modeling_detr.py_docs.md)

### `DetrConvEncoder`

Occurrences: 3

Context: ...0:             replace_batch_norm(module)   class DetrConvEncoder(nn.Module):     """     Convolutional backbone, u...

[View in documentation](modeling_detr.py_docs.md)

### `DetrConvModel`

Occurrences: 2

Context: ...d((feature_map, mask))         return out   class DetrConvModel(nn.Module):     """     This module adds 2D posit...

[View in documentation](modeling_detr.py_docs.md)

### `DetrDecoder`

Occurrences: 2

Context: ...ates, attentions=all_attentions         )   class DetrDecoder(DetrPreTrainedModel):     """     Transformer dec...

[View in documentation](modeling_detr.py_docs.md)

### `DetrDecoderLayer`

Occurrences: 4

Context: ...= (attn_weights,)          return outputs   class DetrDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_detr.py_docs.md)

### `DetrDecoderOutput`

Occurrences: 2

Context: ...l with auxiliary decoding losses.     """ ) class DetrDecoderOutput(BaseModelOutputWithCrossAttentions):     r"""    ...

[View in documentation](modeling_detr.py_docs.md)

### `DetrEncoder`

Occurrences: 2

Context: ...zeros_(module.weight[module.padding_idx])   class DetrEncoder(DetrPreTrainedModel):     """     Transformer enc...

[View in documentation](modeling_detr.py_docs.md)

### `DetrEncoderLayer`

Occurrences: 4

Context: ...return attn_output, attn_weights_reshaped   class DetrEncoderLayer(nn.Module):     def __init__(self, config: DetrCo...

[View in documentation](modeling_detr.py_docs.md)

### `DetrForObjectDetection`

Occurrences: 6

Context: ...string(     custom_intro="""     Output type of [`DetrForObjectDetection`].     """ ) class DetrObjectDetectionOutput(Mode...

[View in documentation](modeling_detr.py_docs.md)

### `DetrForSegmentation`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`DetrForSegmentation`].     """ ) class DetrSegmentationOutput(ModelOu...

[View in documentation](modeling_detr.py_docs.md)

### `DetrFrozenBatchNorm2d`

Occurrences: 4

Context: ...cebookresearch/detr/blob/master/backbone.py class DetrFrozenBatchNorm2d(nn.Module):     """     BatchNorm2d where the bat...

[View in documentation](modeling_detr.py_docs.md)

### `DetrImageProcessor`

Occurrences: 5

Context: ...garding         possible padding). You can use [`~DetrImageProcessor.post_process_object_detection`] to retrieve the  ...

[View in documentation](modeling_detr.py_docs.md)

### `DetrLearnedPositionEmbedding`

Occurrences: 3

Context: ...3).permute(0, 3, 1, 2)         return pos   class DetrLearnedPositionEmbedding(nn.Module):     """     This module learns positi...

[View in documentation](modeling_detr.py_docs.md)

### `DetrMHAttentionMap`

Occurrences: 3

Context: ...ig.init_xavier_std          if isinstance(module, DetrMHAttentionMap):             init.zeros_(module.k_linear.bias)  ...

[View in documentation](modeling_detr.py_docs.md)

### `DetrMLPPredictionHead`

Occurrences: 2

Context: ...ookresearch/detr/blob/master/models/detr.py class DetrMLPPredictionHead(nn.Module):     """     Very simple multi-layer p...

[View in documentation](modeling_detr.py_docs.md)

### `DetrMaskHeadSmallConv`

Occurrences: 2

Context: ...ermediate_channel_sizes          self.mask_head = DetrMaskHeadSmallConv(             hidden_size + number_of_heads, inter...

[View in documentation](modeling_detr.py_docs.md)

### `DetrModel`

Occurrences: 5

Context: ...out     any specific head on top.     """ ) class DetrModel(DetrPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_detr.py_docs.md)

### `DetrModelOutput`

Occurrences: 3

Context: ...l with auxiliary decoding losses.     """ ) class DetrModelOutput(Seq2SeqModelOutput):     r"""     last_hidden_sta...

[View in documentation](modeling_detr.py_docs.md)

### `DetrObjectDetectionOutput`

Occurrences: 3

Context: ...pe of [`DetrForObjectDetection`].     """ ) class DetrObjectDetectionOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_detr.py_docs.md)

### `DetrPreTrainedModel`

Occurrences: 7

Context: ...)          return outputs   @auto_docstring class DetrPreTrainedModel(PreTrainedModel):     config: DetrConfig     base...

[View in documentation](modeling_detr.py_docs.md)

### `DetrSegmentationOutput`

Occurrences: 3

Context: ... type of [`DetrForSegmentation`].     """ ) class DetrSegmentationOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_detr.py_docs.md)

### `DetrSinePositionEmbedding`

Occurrences: 2

Context: ...ture_map.dtype))          return out, pos   class DetrSinePositionEmbedding(nn.Module):     """     This is a more standard v...

[View in documentation](modeling_detr.py_docs.md)

### `FloatTensor`

Occurrences: 82

Context: ...ons):     r"""     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned when `output_attentions=T...

[View in documentation](modeling_detr.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_detr.py_docs.md)

### `GroupNorm`

Occurrences: 6

Context: ...y 8 as the number of groups in"                 " GroupNorm is set to 8"             )          inter_dims = ...

[View in documentation](modeling_detr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2021 Facebook AI Research The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_detr.py_docs.md)

### `Image`

Occurrences: 6

Context: ...eProcessor, DetrModel         >>> from PIL import Image         >>> import requests          >>> url = "h...

[View in documentation](modeling_detr.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_detr.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_detr.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...coder.             encoder_attention_mask (`torch.LongTensor` of shape `(batch_size, encoder_sequence_length)`...

[View in documentation](modeling_detr.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...import PreTrainedModel from ...utils import (     ModelOutput,     auto_docstring,     is_timm_available,     l...

[View in documentation](modeling_detr.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...onfig.encoder_layerdrop          self.layers = nn.ModuleList([DetrEncoderLayer(config) for _ in range(config.e...

[View in documentation](modeling_detr.py_docs.md)

### `Optional`

Occurrences: 71

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import Tensor, nn...

[View in documentation](modeling_detr.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ... Seq2SeqModelOutput from ...modeling_utils import PreTrainedModel from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_detr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch DETR model."""  import math from dataclasses impo...

[View in documentation](modeling_detr.py_docs.md)

### `Tensor`

Occurrences: 33

Context: ...t Optional, Union  import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_detr.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...config.model_type         else:             raise ValueError("Either `backbone` or `backbone_config` should be...

[View in documentation](modeling_detr.py_docs.md)

### `__init__`

Occurrences: 32

Context: ...snet[18,34,50,101] produce nans.     """      def __init__(self, n):         super().__init__()         self...

[View in documentation](modeling_detr.py_docs.md)

### `_expand`

Occurrences: 5

Context: ...tions=encoder_outputs.attentions,         )   def _expand(tensor, length: int):     return tensor.unsqueeze...

[View in documentation](modeling_detr.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..."DetrDecoderLayer"]      @torch.no_grad()     def _init_weights(self, module):         std = self.config.init_std...

[View in documentation](modeling_detr.py_docs.md)

### `_load_from_state_dict`

Occurrences: 2

Context: ...ter_buffer("running_var", torch.ones(n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata...

[View in documentation](modeling_detr.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 4

Context: ...rt ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_detr.py_docs.md)

### `_shape`

Occurrences: 6

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_s...

[View in documentation](modeling_detr.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_detr.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_detr.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_detr.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...eturned when `output_attentions=True` and `config.add_cross_attention=True` is passed or when `config.output_attentions...

[View in documentation](modeling_detr.py_docs.md)

### `adds`

Occurrences: 3

Context: ...class for outputs of the DETR decoder. This class adds one attribute to BaseModelOutputWithCrossAttentio...

[View in documentation](modeling_detr.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         for i...

[View in documentation](modeling_detr.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_detr.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ..._loss else None          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_detr.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_detr.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...coder_attention_heads,             dropout=config.attention_dropout,         )         self.self_attn_layer_norm = nn...

[View in documentation](modeling_detr.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         object_qu...

[View in documentation](modeling_detr.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_detr.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_detr.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...         source_len = key_states.size(1)          attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_detr.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(batch_size, self.num_heads, t...

[View in documentation](modeling_detr.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...Model from ...utils import (     ModelOutput,     auto_docstring,     is_timm_available,     logging,     requires...

[View in documentation](modeling_detr.py_docs.md)

### `auxiliary_loss`

Occurrences: 10

Context: ... hidden_size)`, *optional*, returned when `config.auxiliary_loss=True`):         Intermediate decoder activations,...

[View in documentation](modeling_detr.py_docs.md)

### `auxiliary_outputs`

Occurrences: 16

Context: ...ieve the         unnormalized bounding boxes.     auxiliary_outputs (`list[Dict]`, *optional*):         Optional, onl...

[View in documentation](modeling_detr.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ..._model_type = config.backbone         elif config.backbone_config is not None:             backbone_model_type = co...

[View in documentation](modeling_detr.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ..., ["timm"])             kwargs = getattr(config, "backbone_kwargs", {})             kwargs = {} if kwargs is None e...

[View in documentation](modeling_detr.py_docs.md)

### `backbone_model_type`

Occurrences: 4

Context: ...kbone else self.model.channels         )          backbone_model_type = None         if config.backbone is not None:   ...

[View in documentation](modeling_detr.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...  logging,     requires_backends, ) from ...utils.backbone_utils import load_backbone from .configuration_detr imp...

[View in documentation](modeling_detr.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: DetrConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_detr.py_docs.md)

### `batch_size`

Occurrences: 80

Context: ...orch.FloatTensor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_len...

[View in documentation](modeling_detr.py_docs.md)

### `bbox_attention`

Occurrences: 3

Context: ...s[::-1][-3:], hidden_size         )          self.bbox_attention = DetrMHAttentionMap(             hidden_size, hi...

[View in documentation](modeling_detr.py_docs.md)

### `bbox_mask`

Occurrences: 7

Context: ... implementation the mask works reversed         # bbox_mask is of shape (batch_size, num_queries, number_of_a...

[View in documentation](modeling_detr.py_docs.md)

### `bbox_predictor`

Occurrences: 5

Context: ...We add one for the "no object" class         self.bbox_predictor = DetrMLPPredictionHead(             input_dim=co...

[View in documentation](modeling_detr.py_docs.md)

### `build_position_encoding`

Occurrences: 2

Context: ...alues.shape[0], 1, 1, 1)         return pos   def build_position_encoding(config):     n_steps = config.d_model // 2     if...

[View in documentation](modeling_detr.py_docs.md)

### `center_x`

Occurrences: 2

Context: ...oxes coordinates for all queries, represented as (center_x, center_y, width, height). These         values a...

[View in documentation](modeling_detr.py_docs.md)

### `center_y`

Occurrences: 2

Context: ...inates for all queries, represented as (center_x, center_y, width, height). These         values are normali...

[View in documentation](modeling_detr.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...torch.isnan(hidden_states).any():                 clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_detr.py_docs.md)

### `class_id`

Occurrences: 1

Context: ...     >>> # Get prediction score and segment_id to class_id mapping of each segment         >>> panoptic_segm...

[View in documentation](modeling_detr.py_docs.md)

### `class_labels`

Occurrences: 2

Context: ...ining at least the             following 2 keys: 'class_labels' and 'boxes' (the class labels and bounding boxes...

[View in documentation](modeling_detr.py_docs.md)

### `class_labels_classifier`

Occurrences: 5

Context: ...g)          # Object detection heads         self.class_labels_classifier = nn.Linear(             config.d_model, config.n...

[View in documentation](modeling_detr.py_docs.md)

### `column_embeddings`

Occurrences: 3

Context: ...gs = nn.Embedding(50, embedding_dim)         self.column_embeddings = nn.Embedding(50, embedding_dim)      def forwar...

[View in documentation](modeling_detr.py_docs.md)

### `combined_attention_mask`

Occurrences: 5

Context: ... input_shape = inputs_embeds.size()[:-1]          combined_attention_mask = None          if attention_mask is not None and...

[View in documentation](modeling_detr.py_docs.md)

### `configuration_detr`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_detr import DetrConfig   if is_timm_available():     f...

[View in documentation](modeling_detr.py_docs.md)

### `context_dim`

Occurrences: 6

Context: ...ch     """      def __init__(self, dim, fpn_dims, context_dim):         super().__init__()          if dim % 8 ...

[View in documentation](modeling_detr.py_docs.md)

### `conv_encoder`

Occurrences: 7

Context: ...lutional encoder.     """      def __init__(self, conv_encoder, position_embedding):         super().__init__() ...

[View in documentation](modeling_detr.py_docs.md)

### `create_model`

Occurrences: 2

Context: ...ig   if is_timm_available():     from timm import create_model   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_detr.py_docs.md)

### `cross_attentions`

Occurrences: 11

Context: ...BaseModelOutputWithCrossAttentions):     r"""     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_detr.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ..._states)          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_detr.py_docs.md)

### `cur_fpn`

Occurrences: 21

Context: ...gn2(x)         x = nn.functional.relu(x)          cur_fpn = self.adapter1(fpns[0])         if cur_fpn.size(...

[View in documentation](modeling_detr.py_docs.md)

### `custom_intro`

Occurrences: 7

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of the DETR decode...

[View in documentation](modeling_detr.py_docs.md)

### `d_model`

Occurrences: 14

Context: ...d_position_encoding(config):     n_steps = config.d_model // 2     if config.position_embedding_type == "si...

[View in documentation](modeling_detr.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...TR model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_detr.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ense. """PyTorch DETR model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_detr.py_docs.md)

### `dec_attn`

Occurrences: 2

Context: ...er outputs consists of (dec_features, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_detr.py_docs.md)

### `dec_features`

Occurrences: 2

Context: ...beddings)          # decoder outputs consists of (dec_features, dec_hidden, dec_attn)         decoder_outputs = ...

[View in documentation](modeling_detr.py_docs.md)

### `dec_hidden`

Occurrences: 2

Context: ...     # decoder outputs consists of (dec_features, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_detr.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_detr.py_docs.md)

### `decoder_attention_mask`

Occurrences: 8

Context: ..._mask: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_detr.py_docs.md)

### `decoder_attentions`

Occurrences: 6

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     decoder_attentions: Optional[tuple[torch.FloatTensor]] = None     cr...

[View in documentation](modeling_detr.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_detr.py_docs.md)

### `decoder_hidden_states`

Occurrences: 6

Context: ...den_state: Optional[torch.FloatTensor] = None     decoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_detr.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_detr.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_detr.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop          self.layers = nn.ModuleList([DetrDecoder...

[View in documentation](modeling_detr.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...den_states (`torch.FloatTensor` of shape `(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optiona...

[View in documentation](modeling_detr.py_docs.md)

### `decoder_outputs`

Occurrences: 17

Context: ...s of (dec_features, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             inputs_embeds=queries...

[View in documentation](modeling_detr.py_docs.md)

### `dim_t`

Occurrences: 5

Context: ...(x_embed[:, :, -1:] + 1e-6) * self.scale          dim_t = torch.arange(self.embedding_dim, dtype=torch.in...

[View in documentation](modeling_detr.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_detr.py_docs.md)

### `embed_dim`

Occurrences: 37

Context: ...     """      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_detr.py_docs.md)

### `embedding_dim`

Occurrences: 8

Context: ...o work on images.     """      def __init__(self, embedding_dim=64, temperature=10000, normalize=False, scale=Non...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_attention_mask`

Occurrences: 12

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_attentions`

Occurrences: 6

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     encoder_attentions: Optional[tuple[torch.FloatTensor]] = None   @dat...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = DetrAttention(             self.embed_dim,     ...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...=config.attention_dropout,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_hidden_states`

Occurrences: 18

Context: ...den_state: Optional[torch.FloatTensor] = None     encoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 6

Context: ...ns: Optional[tuple[torch.FloatTensor]] = None     encoder_last_hidden_state: Optional[torch.FloatTensor] = None     encoder_h...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_layer`

Occurrences: 3

Context: ... () if output_attentions else None         for i, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          self.layers = nn.ModuleList([DetrEncoder...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Det...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_outputs`

Occurrences: 37

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_outputs: Optional[torch.FloatTensor] = None,         inpu...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_detr.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ask(attention_mask, inputs_embeds.dtype)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_detr.py_docs.md)

### `error_msgs`

Occurrences: 2

Context: ..._metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix +...

[View in documentation](modeling_detr.py_docs.md)

### `feature_info`

Occurrences: 1

Context: ...rmediate_channel_sizes = (             self.model.feature_info.channels() if config.use_timm_backbone else self....

[View in documentation](modeling_detr.py_docs.md)

### `feature_map`

Occurrences: 13

Context: ...alues).feature_maps          out = []         for feature_map in features:             # downsample pixel_mask ...

[View in documentation](modeling_detr.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...g.use_timm_backbone else self.model(pixel_values).feature_maps          out = []         for feature_map in feat...

[View in documentation](modeling_detr.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...d=config.use_pretrained_backbone,                 features_only=True,                 out_indices=out_indices,   ...

[View in documentation](modeling_detr.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_detr.py_docs.md)

### `flattened_features`

Occurrences: 8

Context: ...batch_size, sequence_length, hidden_size)         flattened_features = projected_feature_map.flatten(2).permute(0, 2, ...

[View in documentation](modeling_detr.py_docs.md)

### `flattened_mask`

Occurrences: 11

Context: ...ies_list[-1].flatten(2).permute(0, 2, 1)          flattened_mask = mask.flatten(1)          # Fourth, sent flatten...

[View in documentation](modeling_detr.py_docs.md)

### `forward`

Occurrences: 20

Context: ...s, unexpected_keys, error_msgs         )      def forward(self, x):         # move reshapes to the beginnin...

[View in documentation](modeling_detr.py_docs.md)

### `fpn_dims`

Occurrences: 4

Context: ...FPN approach     """      def __init__(self, dim, fpn_dims, context_dim):         super().__init__()        ...

[View in documentation](modeling_detr.py_docs.md)

### `freeze_backbone`

Occurrences: 1

Context: ...coder(self):         return self.encoder      def freeze_backbone(self):         for name, param in self.backbone.c...

[View in documentation](modeling_detr.py_docs.md)

### `from`

Occurrences: 30

Context: ...e License. """PyTorch DETR model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_detr.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("facebook/detr-resnet-50")         >>> model = De...

[View in documentation](modeling_detr.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_encoder(self):         return self.encoder      def freez...

[View in documentation](modeling_detr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from timm import create_model   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_detr.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...norm = nn.LayerNorm(config.d_model)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_detr.py_docs.md)

### `h_boxes`

Occurrences: 1

Context: ....view(batch_size, height, width)          # FIXME h_boxes takes the last one computed, keep this in mind   ...

[View in documentation](modeling_detr.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         if self.head_dim...

[View in documentation](modeling_detr.py_docs.md)

### `height_values`

Occurrences: 2

Context: ...arange(width, device=pixel_values.device)         height_values = torch.arange(height, device=pixel_values.device...

[View in documentation](modeling_detr.py_docs.md)

### `hidden_dim`

Occurrences: 11

Context: ...tr.py      """      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init_...

[View in documentation](modeling_detr.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...`(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optional*, returned when `config.auxiliary_lo...

[View in documentation](modeling_detr.py_docs.md)

### `hidden_states`

Occurrences: 105

Context: ...t_queries      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_detr.py_docs.md)

### `hidden_states_original`

Occurrences: 2

Context: ...       if object_queries is not None:             hidden_states_original = hidden_states             hidden_states = self....

[View in documentation](modeling_detr.py_docs.md)

### `https`

Occurrences: 6

Context: ...ensor]] = None   # BELOW: utilities copied from # https://github.com/facebookresearch/detr/blob/master/ba...

[View in documentation](modeling_detr.py_docs.md)

### `image_processor`

Occurrences: 9

Context: ...(requests.get(url, stream=True).raw)          >>> image_processor = AutoImageProcessor.from_pretrained("facebook/de...

[View in documentation](modeling_detr.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...DetrForSegmentation         >>> from transformers.image_transforms import rgb_to_id          >>> url = "http://image...

[View in documentation](modeling_detr.py_docs.md)

### `in_chans`

Occurrences: 2

Context: ... 2, 3, 4))             num_channels = kwargs.pop("in_chans", config.num_channels)             if config.dila...

[View in documentation](modeling_detr.py_docs.md)

### `init_std`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.init_std         xavier_std = self.config.init_xavier_std ...

[View in documentation](modeling_detr.py_docs.md)

### `init_xavier_std`

Occurrences: 2

Context: ....config.init_std         xavier_std = self.config.init_xavier_std          if isinstance(module, DetrMHAttentionMap...

[View in documentation](modeling_detr.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_detr.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ...r/models/detr.py      """      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         sup...

[View in documentation](modeling_detr.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = [r"DetrConvEnco...

[View in documentation](modeling_detr.py_docs.md)

### `input_projection`

Occurrences: 3

Context: ...)          # Create projection layer         self.input_projection = nn.Conv2d(backbone.intermediate_channel_sizes[-...

[View in documentation](modeling_detr.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...        hidden_states = inputs_embeds             input_shape = inputs_embeds.size()[:-1]          combined_att...

[View in documentation](modeling_detr.py_docs.md)

### `inputs_embeds`

Occurrences: 23

Context: ...st_init()      def forward(         self,         inputs_embeds=None,         attention_mask=None,         object...

[View in documentation](modeling_detr.py_docs.md)

### `inter_dims`

Occurrences: 20

Context: ...  " GroupNorm is set to 8"             )          inter_dims = [dim, context_dim // 2, context_dim // 4, conte...

[View in documentation](modeling_detr.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 5

Context: ...kbone)         self.model = backbone         self.intermediate_channel_sizes = (             self.model.feature_info.channels(...

[View in documentation](modeling_detr.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 9

Context: ...eighted average in the cross-attention heads.     intermediate_hidden_states (`torch.FloatTensor` of shape `(config.decoder_la...

[View in documentation](modeling_detr.py_docs.md)

### `is_cross_attention`

Occurrences: 2

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None         batch_size...

[View in documentation](modeling_detr.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...import (     ModelOutput,     auto_docstring,     is_timm_available,     logging,     requires_backends, ) from ...ut...

[View in documentation](modeling_detr.py_docs.md)

### `k_linear`

Occurrences: 5

Context: ...trMHAttentionMap):             init.zeros_(module.k_linear.bias)             init.zeros_(module.q_linear.bia...

[View in documentation](modeling_detr.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ... self.scaling = self.head_dim**-0.5          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_detr.py_docs.md)

### `kaiming_uniform_`

Occurrences: 1

Context: ...if isinstance(m, nn.Conv2d):                 init.kaiming_uniform_(m.weight, a=1)                 init.constant_(m.b...

[View in documentation](modeling_detr.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...e.intermediate_channel_sizes[-1], config.d_model, kernel_size=1)          self.query_position_embeddings = nn.E...

[View in documentation](modeling_detr.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...ntion:             # cross_attentions             key_states = self._shape(self.k_proj(key_value_states), -1, ...

[View in documentation](modeling_detr.py_docs.md)

### `key_value_states`

Occurrences: 8

Context: ...t_queries: Optional[torch.Tensor] = None,         key_value_states: Optional[torch.Tensor] = None,         spatial_p...

[View in documentation](modeling_detr.py_docs.md)

### `key_value_states_original`

Occurrences: 2

Context: ...tial_position_embeddings is not None:             key_value_states_original = key_value_states             key_value_states =...

[View in documentation](modeling_detr.py_docs.md)

### `keys_per_head`

Occurrences: 2

Context: ...heads, self.hidden_dim // self.num_heads)         keys_per_head = k.view(k.shape[0], self.num_heads, self.hidden_...

[View in documentation](modeling_detr.py_docs.md)

### `labels`

Occurrences: 17

Context: ...nsor` of shape `(1,)`, *optional*, returned when `labels` are provided)):         Total loss as a linear c...

[View in documentation](modeling_detr.py_docs.md)

### `last_hidden_state`

Occurrences: 18

Context: ...DetrModelOutput(Seq2SeqModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_detr.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...batch_size, num_queries, hidden_size)         >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_detr.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...p = True              if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modeling_detr.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...s_backends, ) from ...utils.backbone_utils import load_backbone from .configuration_detr import DetrConfig   if i...

[View in documentation](modeling_detr.py_docs.md)

### `local_metadata`

Occurrences: 2

Context: ...rom_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msg...

[View in documentation](modeling_detr.py_docs.md)

### `logits`

Occurrences: 24

Context: ...ng the individual losses. Useful for logging.     logits (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_detr.py_docs.md)

### `loss_dict`

Occurrences: 14

Context: ...generalized         scale-invariant IoU loss.     loss_dict (`Dict`, *optional*):         A dictionary contai...

[View in documentation](modeling_detr.py_docs.md)

### `loss_function`

Occurrences: 2

Context: ...        loss, loss_dict, auxiliary_outputs = self.loss_function(                 logits, labels, self.device, pre...

[View in documentation](modeling_detr.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...g: DetrConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_detr.py_docs.md)

### `mask_head`

Occurrences: 2

Context: ..._encoder.intermediate_channel_sizes          self.mask_head = DetrMaskHeadSmallConv(             hidden_size ...

[View in documentation](modeling_detr.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...f mask is not None:             weights = weights.masked_fill(mask.unsqueeze(1).unsqueeze(1), torch.finfo(weigh...

[View in documentation](modeling_detr.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...os_like(attention_mask, dtype=attn_weights.dtype).masked_fill_(                     attention_mask, -torch.inf  ...

[View in documentation](modeling_detr.py_docs.md)

### `math`

Occurrences: 2

Context: ...er the License. """PyTorch DETR model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_detr.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_b...

[View in documentation](modeling_detr.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...     backbone_model_type = config.backbone_config.model_type         else:             raise ValueError("Eithe...

[View in documentation](modeling_detr.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_detr.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_detr.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossA...

[View in documentation](modeling_detr.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...utWithCrossAttentions, Seq2SeqModelOutput from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_detr.py_docs.md)

### `n_heads`

Occurrences: 1

Context: ...e attention maps of shape (batch_size, n_queries, n_heads, height/32, width/32).         # We expand the pr...

[View in documentation](modeling_detr.py_docs.md)

### `n_queries`

Occurrences: 1

Context: ...x_mask = the attention maps of shape (batch_size, n_queries, n_heads, height/32, width/32).         # We expa...

[View in documentation](modeling_detr.py_docs.md)

### `n_steps`

Occurrences: 3

Context: ...rn pos   def build_position_encoding(config):     n_steps = config.d_model // 2     if config.position_embe...

[View in documentation](modeling_detr.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...input model     """     for name, module in model.named_children():         if isinstance(module, nn.BatchNorm2d):...

[View in documentation](modeling_detr.py_docs.md)

### `named_parameters`

Occurrences: 3

Context: ...pe:             for name, parameter in self.model.named_parameters():                 if config.use_timm_backbone:  ...

[View in documentation](modeling_detr.py_docs.md)

### `new_module`

Occurrences: 6

Context: ...f isinstance(module, nn.BatchNorm2d):             new_module = DetrFrozenBatchNorm2d(module.num_features)     ...

[View in documentation](modeling_detr.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...atch norm by frozen batch norm         with torch.no_grad():             replace_batch_norm(backbone)      ...

[View in documentation](modeling_detr.py_docs.md)

### `normalize_before`

Occurrences: 1

Context: ... layernorm is used at the end of the encoder, as "normalize_before" is set to False by default          # Initialize...

[View in documentation](modeling_detr.py_docs.md)

### `normalize_fact`

Occurrences: 2

Context: ...r(query_dim, hidden_dim, bias=bias)          self.normalize_fact = float(hidden_dim / self.num_heads) ** -0.5     ...

[View in documentation](modeling_detr.py_docs.md)

### `num_batches_tracked`

Occurrences: 1

Context: ...   ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_batches_tracked_key in state_dict...

[View in documentation](modeling_detr.py_docs.md)

### `num_batches_tracked_key`

Occurrences: 3

Context: ..._keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_b...

[View in documentation](modeling_detr.py_docs.md)

### `num_channels`

Occurrences: 7

Context: ...args.pop("out_indices", (1, 2, 3, 4))             num_channels = kwargs.pop("in_chans", config.num_channels)    ...

[View in documentation](modeling_detr.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ....FloatTensor` of shape `(batch_size, num_queries, num_classes + 1)`):         Classification logits (including ...

[View in documentation](modeling_detr.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...        new_module = DetrFrozenBatchNorm2d(module.num_features)              if module.weight.device != torch.de...

[View in documentation](modeling_detr.py_docs.md)

### `num_heads`

Occurrences: 30

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Atte...

[View in documentation](modeling_detr.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...r = nn.Linear(             config.d_model, config.num_labels + 1         )  # We add one for the "no object" c...

[View in documentation](modeling_detr.py_docs.md)

### `num_layers`

Occurrences: 6

Context: ...__init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init__()         self.num_lay...

[View in documentation](modeling_detr.py_docs.md)

### `num_queries`

Occurrences: 17

Context: ...or` of shape `(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optional*, returned when `config...

[View in documentation](modeling_detr.py_docs.md)

### `number_of_attention_heads`

Occurrences: 1

Context: ...# bbox_mask is of shape (batch_size, num_queries, number_of_attention_heads in bbox_attention, height/32, width/32)         b...

[View in documentation](modeling_detr.py_docs.md)

### `number_of_heads`

Occurrences: 3

Context: ...         # segmentation head         hidden_size, number_of_heads = config.d_model, config.encoder_attention_heads ...

[View in documentation](modeling_detr.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...Image         >>> import torch         >>> import numpy          >>> from transformers import AutoImagePr...

[View in documentation](modeling_detr.py_docs.md)

### `object_queries`

Occurrences: 39

Context: ...   def with_pos_embed(self, tensor: torch.Tensor, object_queries: Optional[Tensor]):         return tensor if obje...

[View in documentation](modeling_detr.py_docs.md)

### `object_queries_list`

Occurrences: 4

Context: ...ape (batch_size, height, width)         features, object_queries_list = self.backbone(pixel_values, pixel_mask)        ...

[View in documentation](modeling_detr.py_docs.md)

### `out_indices`

Occurrences: 4

Context: ... if kwargs is None else kwargs.copy()             out_indices = kwargs.pop("out_indices", (1, 2, 3, 4))        ...

[View in documentation](modeling_detr.py_docs.md)

### `out_lay`

Occurrences: 2

Context: ...in(8, inter_dims[4]), inter_dims[4])         self.out_lay = nn.Conv2d(inter_dims[4], 1, 3, padding=1)      ...

[View in documentation](modeling_detr.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_detr.py_docs.md)

### `output_attentions`

Occurrences: 54

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` and `config.add_cross_attention=True` is pa...

[View in documentation](modeling_detr.py_docs.md)

### `output_dim`

Occurrences: 3

Context: ...""      def __init__(self, input_dim, hidden_dim, output_dim, num_layers):         super().__init__()         ...

[View in documentation](modeling_detr.py_docs.md)

### `output_hidden_states`

Occurrences: 35

Context: ...ies=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,     ):         r"...

[View in documentation](modeling_detr.py_docs.md)

### `output_stride`

Occurrences: 2

Context: ...      if config.dilation:                 kwargs["output_stride"] = kwargs.get("output_stride", 16)             b...

[View in documentation](modeling_detr.py_docs.md)

### `outputs_class`

Occurrences: 6

Context: ..., None         if labels is not None:             outputs_class, outputs_coord = None, None             if self.c...

[View in documentation](modeling_detr.py_docs.md)

### `outputs_coord`

Occurrences: 6

Context: ...if labels is not None:             outputs_class, outputs_coord = None, None             if self.config.auxiliary...

[View in documentation](modeling_detr.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_detr.py_docs.md)

### `panoptic_seg`

Occurrences: 1

Context: ...filled with -1 if no segment is found         >>> panoptic_seg = result[0]["segmentation"]         >>> # Get pre...

[View in documentation](modeling_detr.py_docs.md)

### `panoptic_segments_info`

Occurrences: 1

Context: ...d to class_id mapping of each segment         >>> panoptic_segments_info = result[0]["segments_info"]         ```"""      ...

[View in documentation](modeling_detr.py_docs.md)

### `pixel_mask`

Occurrences: 26

Context: ...    def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):         # send pixel_values throu...

[View in documentation](modeling_detr.py_docs.md)

### `pixel_values`

Occurrences: 28

Context: ...eter.requires_grad_(False)      def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):        ...

[View in documentation](modeling_detr.py_docs.md)

### `pos_x`

Occurrences: 5

Context: ...ding_mode="floor") / self.embedding_dim)          pos_x = x_embed[:, :, :, None] / dim_t         pos_y = ...

[View in documentation](modeling_detr.py_docs.md)

### `pos_y`

Occurrences: 5

Context: ...   pos_x = x_embed[:, :, :, None] / dim_t         pos_y = y_embed[:, :, :, None] / dim_t         pos_x = ...

[View in documentation](modeling_detr.py_docs.md)

### `position_embedding`

Occurrences: 7

Context: ...er.     """      def __init__(self, conv_encoder, position_embedding):         super().__init__()         self.conv_en...

[View in documentation](modeling_detr.py_docs.md)

### `position_embedding_type`

Occurrences: 3

Context: ...:     n_steps = config.d_model // 2     if config.position_embedding_type == "sine":         # TODO find a better way of ex...

[View in documentation](modeling_detr.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         inputs_...

[View in documentation](modeling_detr.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...c_segmentation`] or         [`~DetrImageProcessor.post_process_instance_segmentation`]         [`~DetrImageProcessor.post_process_pano...

[View in documentation](modeling_detr.py_docs.md)

### `post_process_object_detection`

Occurrences: 3

Context: ...sible padding). You can use [`~DetrImageProcessor.post_process_object_detection`] to retrieve the         unnormalized bounding b...

[View in documentation](modeling_detr.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 3

Context: ...ance_segmentation`]         [`~DetrImageProcessor.post_process_panoptic_segmentation`] to evaluate semantic, instance and panoptic    ...

[View in documentation](modeling_detr.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 1

Context: ...l queries. See also         [`~DetrImageProcessor.post_process_semantic_segmentation`] or         [`~DetrImageProcessor.post_process_i...

[View in documentation](modeling_detr.py_docs.md)

### `pred_boxes`

Occurrences: 19

Context: ...logits (including no-object) for all queries.     pred_boxes (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_detr.py_docs.md)

### `pred_masks`

Occurrences: 9

Context: ...ieve the         unnormalized bounding boxes.     pred_masks (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_detr.py_docs.md)

### `prediction`

Occurrences: 3

Context: ...a negative log-likehood (cross-entropy) for class prediction and a         bounding box loss. The latter is de...

[View in documentation](modeling_detr.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...hidden_states_original), -1, batch_size)          proj_shape = (batch_size * self.num_heads, -1, self.head_dim...

[View in documentation](modeling_detr.py_docs.md)

### `projected_feature_map`

Occurrences: 5

Context: ...nel dimension to d_model (256 by default)         projected_feature_map = self.input_projection(feature_map)          # T...

[View in documentation](modeling_detr.py_docs.md)

### `q_linear`

Occurrences: 4

Context: ...ule.k_linear.bias)             init.zeros_(module.q_linear.bias)             init.xavier_uniform_(module.k_l...

[View in documentation](modeling_detr.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_detr.py_docs.md)

### `queries_per_head`

Occurrences: 2

Context: ...ze(-1).unsqueeze(-1), self.k_linear.bias)         queries_per_head = q.view(q.shape[0], q.shape[1], self.num_heads, ...

[View in documentation](modeling_detr.py_docs.md)

### `query_dim`

Occurrences: 3

Context: ...ltiplication by value)"""      def __init__(self, query_dim, hidden_dim, num_heads, dropout=0.0, bias=True, s...

[View in documentation](modeling_detr.py_docs.md)

### `query_position_embeddings`

Occurrences: 19

Context: ...t_queries: Optional[torch.Tensor] = None,         query_position_embeddings: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_detr.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...ion_embeddings)          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_detr.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...self, n):         super().__init__()         self.register_buffer("weight", torch.ones(n))         self.register_bu...

[View in documentation](modeling_detr.py_docs.md)

### `replace_batch_norm`

Occurrences: 3

Context: ...ean * scale         return x * scale + bias   def replace_batch_norm(model):     r"""     Recursively replace all `tor...

[View in documentation](modeling_detr.py_docs.md)

### `requests`

Occurrences: 6

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_detr.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ocstring,     is_timm_available,     logging,     requires_backends, ) from ...utils.backbone_utils import load_backb...

[View in documentation](modeling_detr.py_docs.md)

### `requires_grad_`

Occurrences: 4

Context: ...4" not in name:                         parameter.requires_grad_(False)                 else:                     ...

[View in documentation](modeling_detr.py_docs.md)

### `return_dict`

Occurrences: 43

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_detr.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> # forward pass         >>> out...

[View in documentation](modeling_detr.py_docs.md)

### `rgb_to_id`

Occurrences: 1

Context: ...    >>> from transformers.image_transforms import rgb_to_id          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_detr.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ..._t = self.temperature ** (2 * torch.div(dim_t, 2, rounding_mode="floor") / self.embedding_dim)          pos_x = x...

[View in documentation](modeling_detr.py_docs.md)

### `row_embeddings`

Occurrences: 3

Context: ...dim=256):         super().__init__()         self.row_embeddings = nn.Embedding(50, embedding_dim)         self.co...

[View in documentation](modeling_detr.py_docs.md)

### `running_mean`

Occurrences: 6

Context: ...s", torch.zeros(n))         self.register_buffer("running_mean", torch.zeros(n))         self.register_buffer("r...

[View in documentation](modeling_detr.py_docs.md)

### `running_var`

Occurrences: 6

Context: ...n", torch.zeros(n))         self.register_buffer("running_var", torch.ones(n))      def _load_from_state_dict( ...

[View in documentation](modeling_detr.py_docs.md)

### `seg_masks`

Occurrences: 4

Context: ...ion(sequence_output, memory, mask=~mask)          seg_masks = self.mask_head(projected_feature_map, bbox_mask...

[View in documentation](modeling_detr.py_docs.md)

### `segment_id`

Occurrences: 1

Context: ...entation"]         >>> # Get prediction score and segment_id to class_id mapping of each segment         >>> p...

[View in documentation](modeling_detr.py_docs.md)

### `segments_info`

Occurrences: 1

Context: ...t         >>> panoptic_segments_info = result[0]["segments_info"]         ```"""          return_dict = return_di...

[View in documentation](modeling_detr.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...nal), -1, batch_size)         else:             # self_attention             key_states = self._shape(self.k_proj(...

[View in documentation](modeling_detr.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...     self.embed_dim = config.d_model         self.self_attn = DetrAttention(             embed_dim=self.embed...

[View in documentation](modeling_detr.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...=config.attention_dropout,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_detr.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_detr.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ...bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_size: int):         return tensor.vie...

[View in documentation](modeling_detr.py_docs.md)

### `sequence_length`

Occurrences: 17

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Attentions weights of...

[View in documentation](modeling_detr.py_docs.md)

### `sequence_output`

Occurrences: 7

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          # class logits + predicted ...

[View in documentation](modeling_detr.py_docs.md)

### `source_len`

Occurrences: 12

Context: ..._states = value_states.view(*proj_shape)          source_len = key_states.size(1)          attn_weights = torc...

[View in documentation](modeling_detr.py_docs.md)

### `source_seq_len`

Occurrences: 3

Context: ...size, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_detr.py_docs.md)

### `spatial_position_embeddings`

Occurrences: 4

Context: ...ue_states: Optional[torch.Tensor] = None,         spatial_position_embeddings: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_detr.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, un...

[View in documentation](modeling_detr.py_docs.md)

### `target_len`

Occurrences: 17

Context: ... key_value_states is not None         batch_size, target_len, embed_dim = hidden_states.size()          # add ...

[View in documentation](modeling_detr.py_docs.md)

### `target_seq_len`

Occurrences: 3

Context: ...       # [batch_size, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = _pr...

[View in documentation](modeling_detr.py_docs.md)

### `target_sizes`

Occurrences: 4

Context: ...l VOC format (xmin, ymin, xmax, ymax)         >>> target_sizes = torch.tensor([image.size[::-1]])         >>> re...

[View in documentation](modeling_detr.py_docs.md)

### `tgt_len`

Occurrences: 2

Context: ...             attention_mask, inputs_embeds.dtype, tgt_len=input_shape[-1]             )          # expand e...

[View in documentation](modeling_detr.py_docs.md)

### `timm`

Occurrences: 4

Context: ...ort DetrConfig   if is_timm_available():     from timm import create_model   logger = logging.get_logger...

[View in documentation](modeling_detr.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_detr.py_docs.md)

### `torch`

Occurrences: 156

Context: ...aclass from typing import Optional, Union  import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_detr.py_docs.md)

### `torchvision.misc.ops`

Occurrences: 1

Context: ...affine parameters are fixed.      Copy-paste from torchvision.misc.ops with added eps before rqsrt, without which any ot...

[View in documentation](modeling_detr.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...    Examples:          ```python         >>> from transformers import AutoImageProcessor, DetrModel         >>> ...

[View in documentation](modeling_detr.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ...geProcessor, DetrForSegmentation         >>> from transformers.image_transforms import rgb_to_id          >>> url = "http://image...

[View in documentation](modeling_detr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_detr.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...ct, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_ke...

[View in documentation](modeling_detr.py_docs.md)

### `unfreeze_backbone`

Occurrences: 1

Context: ...             param.requires_grad_(False)      def unfreeze_backbone(self):         for name, param in self.backbone.c...

[View in documentation](modeling_detr.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...onfig.backbone,                 pretrained=config.use_pretrained_backbone,                 features_only=True,             ...

[View in documentation](modeling_detr.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states = inputs_embeds         hi...

[View in documentation](modeling_detr.py_docs.md)

### `use_timm_backbone`

Occurrences: 4

Context: ...instead of the AutoBackbone API         if config.use_timm_backbone:             # We default to values which were pr...

[View in documentation](modeling_detr.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_detr.py_docs.md)

### `value_states`

Occurrences: 5

Context: ...oj(key_value_states), -1, batch_size)             value_states = self._shape(self.v_proj(key_value_states_origin...

[View in documentation](modeling_detr.py_docs.md)

### `width_values`

Occurrences: 2

Context: ...  height, width = pixel_values.shape[-2:]         width_values = torch.arange(width, device=pixel_values.device)...

[View in documentation](modeling_detr.py_docs.md)

### `with_pos_embed`

Occurrences: 3

Context: ...f.head_dim).transpose(1, 2).contiguous()      def with_pos_embed(self, tensor: torch.Tensor, object_queries: Optio...

[View in documentation](modeling_detr.py_docs.md)

### `x_emb`

Occurrences: 2

Context: ...range(height, device=pixel_values.device)         x_emb = self.column_embeddings(width_values)         y_...

[View in documentation](modeling_detr.py_docs.md)

### `x_embed`

Occurrences: 5

Context: ...pixel_mask.cumsum(1, dtype=torch.float32)         x_embed = pixel_mask.cumsum(2, dtype=torch.float32)      ...

[View in documentation](modeling_detr.py_docs.md)

### `xavier_std`

Occurrences: 3

Context: ...dule):         std = self.config.init_std         xavier_std = self.config.init_xavier_std          if isinsta...

[View in documentation](modeling_detr.py_docs.md)

### `xavier_uniform_`

Occurrences: 2

Context: ...nit.zeros_(module.q_linear.bias)             init.xavier_uniform_(module.k_linear.weight, gain=xavier_std)         ...

[View in documentation](modeling_detr.py_docs.md)

### `y_emb`

Occurrences: 2

Context: ...mb = self.column_embeddings(width_values)         y_emb = self.row_embeddings(height_values)         pos ...

[View in documentation](modeling_detr.py_docs.md)

### `y_embed`

Occurrences: 5

Context: ...aise ValueError("No pixel mask provided")         y_embed = pixel_mask.cumsum(1, dtype=torch.float32)      ...

[View in documentation](modeling_detr.py_docs.md)

### `zeros_like`

Occurrences: 3

Context: ...orch.bool:                 attention_mask = torch.zeros_like(attention_mask, dtype=attn_weights.dtype).masked_...

[View in documentation](modeling_detr.py_docs.md)

