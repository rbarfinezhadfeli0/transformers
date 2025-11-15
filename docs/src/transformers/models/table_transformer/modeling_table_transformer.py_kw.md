# Keywords: modeling_table_transformer.py

**File**: `src/transformers/models/table_transformer/modeling_table_transformer.py`
**Keywords extracted**: 307

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_table_transformer.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... """     Convolutional backbone, using either the AutoBackbone API or one from the timm library.      nn.BatchNo...

[View in documentation](modeling_table_transformer.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoImageProcessor, TableTransformerModel         >>> from huggingfa...

[View in documentation](modeling_table_transformer.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossAttentions, Seq2SeqModel...

[View in documentation](modeling_table_transformer.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossAttentions, Seq2SeqModelOutput from ...modeling_utils import...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrAttention`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrAttention with DETR->TABLE_TRANSFORMER,Detr->TableTransform...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrConvEncoder`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrConvEncoder with Detr->TableTransformer class TableTransforme...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrConvModel`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrConvModel with Detr->TableTransformer class TableTransforme...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrDecoder`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrDecoder with DETR->TABLE_TRANSFORMER,Detr->TableTransform...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrDecoderLayer`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrDecoderLayer.__init__ with Detr->TableTransformer     def __in...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrDecoderOutput`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrDecoderOutput with DETR->TABLE_TRANSFORMER,Detr->TableTransform...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrEncoderLayer`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrEncoderLayer.__init__ with Detr->TableTransformer     def __in...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrForObjectDetection`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrForObjectDetection.__init__ with Detr->TableTransformer     def __in...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrImageProcessor`

Occurrences: 2

Context: ...ObjectDetectionOutput with Detr->TableTransformer,DetrImageProcessor->DetrImageProcessor class TableTransformerObjectD...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrLearnedPositionEmbedding`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrLearnedPositionEmbedding with Detr->TableTransformer class TableTransforme...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrModel`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrModel.__init__ with Detr->TableTransformer     def __in...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrModelOutput`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrModelOutput with DETR->TABLE_TRANSFORMER,Detr->TableTransform...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrObjectDetectionOutput`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrObjectDetectionOutput with Detr->TableTransformer,DetrImageProcessor->D...

[View in documentation](modeling_table_transformer.py_docs.md)

### `DetrSinePositionEmbedding`

Occurrences: 1

Context: ...opied from transformers.models.detr.modeling_detr.DetrSinePositionEmbedding with Detr->TableTransformer class TableTransforme...

[View in documentation](modeling_table_transformer.py_docs.md)

### `FloatTensor`

Occurrences: 57

Context: ...ons):     r"""     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned when `output_attentions=T...

[View in documentation](modeling_table_transformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2022 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_table_transformer.py_docs.md)

### `Image`

Occurrences: 4

Context: ...mport hf_hub_download         >>> from PIL import Image          >>> file_path = hf_hub_download(repo_id=...

[View in documentation](modeling_table_transformer.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_table_transformer.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_table_transformer.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...coder.             encoder_attention_mask (`torch.LongTensor` of shape `(batch_size, encoder_sequence_length)`...

[View in documentation](modeling_table_transformer.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...import PreTrainedModel from ...utils import (     ModelOutput,     auto_docstring,     is_timm_available,     l...

[View in documentation](modeling_table_transformer.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...onfig.encoder_layerdrop          self.layers = nn.ModuleList([TableTransformerEncoderLayer(config) for _ in ra...

[View in documentation](modeling_table_transformer.py_docs.md)

### `Optional`

Occurrences: 47

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import Tensor, nn...

[View in documentation](modeling_table_transformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ... Seq2SeqModelOutput from ...modeling_utils import PreTrainedModel from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_table_transformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Table Transformer model."""  import math from dat...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformer`

Occurrences: 17

Context: ...rDecoderOutput with DETR->TABLE_TRANSFORMER,Detr->TableTransformer class TableTransformerDecoderOutput(BaseModelOutp...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerAttention`

Occurrences: 4

Context: ...R->TABLE_TRANSFORMER,Detr->TableTransformer class TableTransformerAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerConfig`

Occurrences: 10

Context: ...bone from .configuration_table_transformer import TableTransformerConfig   if is_timm_available():     from timm import cr...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerConvEncoder`

Occurrences: 3

Context: ...DetrConvEncoder with Detr->TableTransformer class TableTransformerConvEncoder(nn.Module):     """     Convolutional backbone, u...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerConvModel`

Occurrences: 2

Context: ...r.DetrConvModel with Detr->TableTransformer class TableTransformerConvModel(nn.Module):     """     This module adds 2D posit...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerDecoder`

Occurrences: 2

Context: ...R->TABLE_TRANSFORMER,Detr->TableTransformer class TableTransformerDecoder(TableTransformerPreTrainedModel):     """     Tra...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerDecoderLayer`

Occurrences: 4

Context: ...= (attn_weights,)          return outputs   class TableTransformerDecoderLayer(GradientCheckpointingLayer):     # Copied from tr...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerDecoderOutput`

Occurrences: 2

Context: ...R->TABLE_TRANSFORMER,Detr->TableTransformer class TableTransformerDecoderOutput(BaseModelOutputWithCrossAttentions):     r"""    ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerEncoder`

Occurrences: 2

Context: ...zeros_(module.weight[module.padding_idx])   class TableTransformerEncoder(TableTransformerPreTrainedModel):     """     Tra...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerEncoderLayer`

Occurrences: 4

Context: ...return attn_output, attn_weights_reshaped   class TableTransformerEncoderLayer(nn.Module):     # Copied from transformers.models...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerForObjectDetection`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`TableTransformerForObjectDetection`].     """ ) # Copied from transformers.models.de...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerFrozenBatchNorm2d`

Occurrences: 4

Context: ...ozenBatchNorm2d with Detr->TableTransformer class TableTransformerFrozenBatchNorm2d(nn.Module):     """     BatchNorm2d where the bat...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerImageProcessor`

Occurrences: 1

Context: ...garding         possible padding). You can use [`~TableTransformerImageProcessor.post_process_object_detection`] to retrieve the  ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerLearnedPositionEmbedding`

Occurrences: 3

Context: ...sitionEmbedding with Detr->TableTransformer class TableTransformerLearnedPositionEmbedding(nn.Module):     """     This module learns positi...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerMLPPredictionHead`

Occurrences: 2

Context: ...e "no object" class         self.bbox_predictor = TableTransformerMLPPredictionHead(             input_dim=config.d_model, hidden_dim...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerModel`

Occurrences: 5

Context: ...without any specific head on top.     """ ) class TableTransformerModel(TableTransformerPreTrainedModel):     # Copied fr...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerModelOutput`

Occurrences: 3

Context: ...R->TABLE_TRANSFORMER,Detr->TableTransformer class TableTransformerModelOutput(Seq2SeqModelOutput):     r"""     last_hidden_sta...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerObjectDetectionOutput`

Occurrences: 3

Context: ...rmer,DetrImageProcessor->DetrImageProcessor class TableTransformerObjectDetectionOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerPreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class TableTransformerPreTrainedModel(PreTrainedModel):     config: TableTransformerCon...

[View in documentation](modeling_table_transformer.py_docs.md)

### `TableTransformerSinePositionEmbedding`

Occurrences: 2

Context: ...sitionEmbedding with Detr->TableTransformer class TableTransformerSinePositionEmbedding(nn.Module):     """     This is a more standard v...

[View in documentation](modeling_table_transformer.py_docs.md)

### `Tensor`

Occurrences: 27

Context: ...t Optional, Union  import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...config.model_type         else:             raise ValueError("Either `backbone` or `backbone_config` should be...

[View in documentation](modeling_table_transformer.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...snet[18,34,50,101] produce nans.     """      def __init__(self, n):         super().__init__()         self...

[View in documentation](modeling_table_transformer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ecoderLayer",     ]      @torch.no_grad()     def _init_weights(self, module):         std = self.config.init_std...

[View in documentation](modeling_table_transformer.py_docs.md)

### `_load_from_state_dict`

Occurrences: 2

Context: ...ter_buffer("running_var", torch.ones(n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata...

[View in documentation](modeling_table_transformer.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 4

Context: ...rt ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_table_transformer.py_docs.md)

### `_shape`

Occurrences: 6

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_s...

[View in documentation](modeling_table_transformer.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_table_transformer.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_table_transformer.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_table_transformer.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...eturned when `output_attentions=True` and `config.add_cross_attention=True` is passed or when `config.output_attentions...

[View in documentation](modeling_table_transformer.py_docs.md)

### `adds`

Occurrences: 3

Context: ...puts of the TABLE_TRANSFORMER decoder. This class adds one attribute to BaseModelOutputWithCrossAttentio...

[View in documentation](modeling_table_transformer.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         for e...

[View in documentation](modeling_table_transformer.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_table_transformer.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ..._loss else None          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_table_transformer.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_table_transformer.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...coder_attention_heads,             dropout=config.attention_dropout,         )         self.self_attn_layer_norm = nn...

[View in documentation](modeling_table_transformer.py_docs.md)

### `attention_mask`

Occurrences: 31

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         object_qu...

[View in documentation](modeling_table_transformer.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_table_transformer.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_table_transformer.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...         source_len = key_states.size(1)          attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_table_transformer.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(batch_size, self.num_heads, t...

[View in documentation](modeling_table_transformer.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...Model from ...utils import (     ModelOutput,     auto_docstring,     is_timm_available,     logging,     requires...

[View in documentation](modeling_table_transformer.py_docs.md)

### `auxiliary_loss`

Occurrences: 8

Context: ... hidden_size)`, *optional*, returned when `config.auxiliary_loss=True`):         Intermediate decoder activations,...

[View in documentation](modeling_table_transformer.py_docs.md)

### `auxiliary_outputs`

Occurrences: 8

Context: ...ieve the         unnormalized bounding boxes.     auxiliary_outputs (`list[Dict]`, *optional*):         Optional, onl...

[View in documentation](modeling_table_transformer.py_docs.md)

### `backbone_config`

Occurrences: 3

Context: ..._model_type = config.backbone         elif config.backbone_config is not None:             backbone_model_type = co...

[View in documentation](modeling_table_transformer.py_docs.md)

### `backbone_kwargs`

Occurrences: 1

Context: ..., ["timm"])             kwargs = getattr(config, "backbone_kwargs", {})             kwargs = {} if kwargs is None e...

[View in documentation](modeling_table_transformer.py_docs.md)

### `backbone_model_type`

Occurrences: 4

Context: ...kbone else self.model.channels         )          backbone_model_type = None         if config.backbone is not None:   ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...  logging,     requires_backends, ) from ...utils.backbone_utils import load_backbone from .configuration_table_tr...

[View in documentation](modeling_table_transformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...nedModel):     config: TableTransformerConfig     base_model_prefix = "model"     main_input_name = "pixel_values"   ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `batch_size`

Occurrences: 59

Context: ...orch.FloatTensor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_len...

[View in documentation](modeling_table_transformer.py_docs.md)

### `bbox_predictor`

Occurrences: 3

Context: ...We add one for the "no object" class         self.bbox_predictor = TableTransformerMLPPredictionHead(             ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `build_position_encoding`

Occurrences: 3

Context: ...opied from transformers.models.detr.modeling_detr.build_position_encoding with Detr->TableTransformer def build_position_en...

[View in documentation](modeling_table_transformer.py_docs.md)

### `center_x`

Occurrences: 1

Context: ...oxes coordinates for all queries, represented as (center_x, center_y, width, height). These         values a...

[View in documentation](modeling_table_transformer.py_docs.md)

### `center_y`

Occurrences: 1

Context: ...inates for all queries, represented as (center_x, center_y, width, height). These         values are normali...

[View in documentation](modeling_table_transformer.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...torch.isnan(hidden_states).any():                 clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `class_labels`

Occurrences: 1

Context: ...ining at least the             following 2 keys: 'class_labels' and 'boxes' (the class labels and bounding boxes...

[View in documentation](modeling_table_transformer.py_docs.md)

### `class_labels_classifier`

Occurrences: 3

Context: ...g)          # Object detection heads         self.class_labels_classifier = nn.Linear(             config.d_model, config.n...

[View in documentation](modeling_table_transformer.py_docs.md)

### `column_embeddings`

Occurrences: 3

Context: ...gs = nn.Embedding(50, embedding_dim)         self.column_embeddings = nn.Embedding(50, embedding_dim)      def forwar...

[View in documentation](modeling_table_transformer.py_docs.md)

### `combined_attention_mask`

Occurrences: 5

Context: ... input_shape = inputs_embeds.size()[:-1]          combined_attention_mask = None          if attention_mask is not None and...

[View in documentation](modeling_table_transformer.py_docs.md)

### `configuration_table_transformer`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_table_transformer import TableTransformerConfig   if is_timm_availa...

[View in documentation](modeling_table_transformer.py_docs.md)

### `conv_encoder`

Occurrences: 6

Context: ...lutional encoder.     """      def __init__(self, conv_encoder, position_embedding):         super().__init__() ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `create_model`

Occurrences: 2

Context: ...ig   if is_timm_available():     from timm import create_model   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_table_transformer.py_docs.md)

### `cross_attentions`

Occurrences: 8

Context: ...BaseModelOutputWithCrossAttentions):     r"""     cross_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_table_transformer.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ..._states)          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_table_transformer.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of the TABLE_TRANS...

[View in documentation](modeling_table_transformer.py_docs.md)

### `d_model`

Occurrences: 11

Context: ...d_position_encoding(config):     n_steps = config.d_model // 2     if config.position_embedding_type == "si...

[View in documentation](modeling_table_transformer.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...er model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rch Table Transformer model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_table_transformer.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...er outputs consists of (dec_features, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...beddings)          # decoder outputs consists of (dec_features, dec_hidden, dec_attn)         decoder_outputs = ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_table_transformer.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `decoder_attention_mask`

Occurrences: 6

Context: ...mask: Optional[torch.FloatTensor] = None,         decoder_attention_mask: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_table_transformer.py_docs.md)

### `decoder_attentions`

Occurrences: 4

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     decoder_attentions: Optional[tuple[torch.FloatTensor]] = None     cr...

[View in documentation](modeling_table_transformer.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_table_transformer.py_docs.md)

### `decoder_hidden_states`

Occurrences: 4

Context: ...den_state: Optional[torch.FloatTensor] = None     decoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_table_transformer.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_table_transformer.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_table_transformer.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop          self.layers = nn.ModuleList([TableTransf...

[View in documentation](modeling_table_transformer.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ...den_states (`torch.FloatTensor` of shape `(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optiona...

[View in documentation](modeling_table_transformer.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...s of (dec_features, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             inputs_embeds=queries...

[View in documentation](modeling_table_transformer.py_docs.md)

### `dim_t`

Occurrences: 5

Context: ...(x_embed[:, :, -1:] + 1e-6) * self.scale          dim_t = torch.arange(self.embedding_dim, dtype=torch.in...

[View in documentation](modeling_table_transformer.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_table_transformer.py_docs.md)

### `embed_dim`

Occurrences: 37

Context: ...     """      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_table_transformer.py_docs.md)

### `embedding_dim`

Occurrences: 8

Context: ...o work on images.     """      def __init__(self, embedding_dim=64, temperature=10000, normalize=False, scale=Non...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_attention_mask`

Occurrences: 11

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_attentions`

Occurrences: 4

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     encoder_attentions: Optional[tuple[torch.FloatTensor]] = None   # Co...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = TableTransformerAttention(             self.emb...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...=config.attention_dropout,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 15

Context: ...den_state: Optional[torch.FloatTensor] = None     encoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 4

Context: ...ns: Optional[tuple[torch.FloatTensor]] = None     encoder_last_hidden_state: Optional[torch.FloatTensor] = None     encoder_h...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_layer`

Occurrences: 3

Context: ...s = () if output_attentions else None         for encoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          self.layers = nn.ModuleList([TableTransf...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Tab...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_outputs`

Occurrences: 19

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_outputs: Optional[torch.FloatTensor] = None,         inpu...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ask(attention_mask, inputs_embeds.dtype)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_table_transformer.py_docs.md)

### `error_msgs`

Occurrences: 2

Context: ..._metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix +...

[View in documentation](modeling_table_transformer.py_docs.md)

### `example_pdf`

Occurrences: 2

Context: ...elsr/example-pdf", repo_type="dataset", filename="example_pdf.png")         >>> image = Image.open(file_path).c...

[View in documentation](modeling_table_transformer.py_docs.md)

### `feature_info`

Occurrences: 1

Context: ...rmediate_channel_sizes = (             self.model.feature_info.channels() if config.use_timm_backbone else self....

[View in documentation](modeling_table_transformer.py_docs.md)

### `feature_map`

Occurrences: 10

Context: ...alues).feature_maps          out = []         for feature_map in features:             # downsample pixel_mask ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ...g.use_timm_backbone else self.model(pixel_values).feature_maps          out = []         for feature_map in feat...

[View in documentation](modeling_table_transformer.py_docs.md)

### `features_only`

Occurrences: 1

Context: ...d=config.use_pretrained_backbone,                 features_only=True,                 out_indices=out_indices,   ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `file_path`

Occurrences: 4

Context: ...ad         >>> from PIL import Image          >>> file_path = hf_hub_download(repo_id="nielsr/example-pdf", r...

[View in documentation](modeling_table_transformer.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `flattened_features`

Occurrences: 4

Context: ...batch_size, sequence_length, hidden_size)         flattened_features = projected_feature_map.flatten(2).permute(0, 2, ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `flattened_mask`

Occurrences: 5

Context: ...ngs_list[-1].flatten(2).permute(0, 2, 1)          flattened_mask = mask.flatten(1)          # Fourth, sent flatten...

[View in documentation](modeling_table_transformer.py_docs.md)

### `forward`

Occurrences: 16

Context: ...s, unexpected_keys, error_msgs         )      def forward(self, x):         # move reshapes to the beginnin...

[View in documentation](modeling_table_transformer.py_docs.md)

### `freeze_backbone`

Occurrences: 1

Context: ...coder(self):         return self.encoder      def freeze_backbone(self):         for name, param in self.backbone.c...

[View in documentation](modeling_table_transformer.py_docs.md)

### `from`

Occurrences: 43

Context: ..."PyTorch Table Transformer model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_table_transformer.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...         >>> image_processor = AutoImageProcessor.from_pretrained("microsoft/table-transformer-detection")         ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_encoder(self):         return self.encoder      def freez...

[View in documentation](modeling_table_transformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ... from timm import create_model   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_table_transformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...norm = nn.LayerNorm(config.d_model)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_table_transformer.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         if self.head_dim...

[View in documentation](modeling_table_transformer.py_docs.md)

### `height_values`

Occurrences: 2

Context: ...arange(width, device=pixel_values.device)         height_values = torch.arange(height, device=pixel_values.device...

[View in documentation](modeling_table_transformer.py_docs.md)

### `hf_hub_download`

Occurrences: 4

Context: ...rmerModel         >>> from huggingface_hub import hf_hub_download         >>> from PIL import Image          >>> fi...

[View in documentation](modeling_table_transformer.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...ictionHead(             input_dim=config.d_model, hidden_dim=config.d_model, output_dim=4, num_layers=3       ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...`(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optional*, returned when `config.auxiliary_lo...

[View in documentation](modeling_table_transformer.py_docs.md)

### `hidden_states`

Occurrences: 105

Context: ...t_queries      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_table_transformer.py_docs.md)

### `hidden_states_original`

Occurrences: 2

Context: ...       if object_queries is not None:             hidden_states_original = hidden_states             hidden_states = self....

[View in documentation](modeling_table_transformer.py_docs.md)

### `https`

Occurrences: 3

Context: ...(hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for descriptio...

[View in documentation](modeling_table_transformer.py_docs.md)

### `huggingface_hub`

Occurrences: 2

Context: ...Processor, TableTransformerModel         >>> from huggingface_hub import hf_hub_download         >>> from PIL impor...

[View in documentation](modeling_table_transformer.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...Image.open(file_path).convert("RGB")          >>> image_processor = AutoImageProcessor.from_pretrained("microsoft/t...

[View in documentation](modeling_table_transformer.py_docs.md)

### `in_chans`

Occurrences: 2

Context: ... 2, 3, 4))             num_channels = kwargs.pop("in_chans", config.num_channels)             if config.dila...

[View in documentation](modeling_table_transformer.py_docs.md)

### `init_std`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.init_std          if isinstance(module, TableTransformerLe...

[View in documentation](modeling_table_transformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_table_transformer.py_docs.md)

### `input_dim`

Occurrences: 3

Context: ... = TableTransformerMLPPredictionHead(             input_dim=config.d_model, hidden_dim=config.d_model, output...

[View in documentation](modeling_table_transformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... "model"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = [         r"Tab...

[View in documentation](modeling_table_transformer.py_docs.md)

### `input_projection`

Occurrences: 2

Context: ...)          # Create projection layer         self.input_projection = nn.Conv2d(backbone.intermediate_channel_sizes[-...

[View in documentation](modeling_table_transformer.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...        hidden_states = inputs_embeds             input_shape = inputs_embeds.size()[:-1]          combined_att...

[View in documentation](modeling_table_transformer.py_docs.md)

### `inputs_embeds`

Occurrences: 19

Context: ...st_init()      def forward(         self,         inputs_embeds=None,         attention_mask=None,         object...

[View in documentation](modeling_table_transformer.py_docs.md)

### `intermediate_channel_sizes`

Occurrences: 2

Context: ...kbone)         self.model = backbone         self.intermediate_channel_sizes = (             self.model.feature_info.channels(...

[View in documentation](modeling_table_transformer.py_docs.md)

### `intermediate_hidden_states`

Occurrences: 8

Context: ...eighted average in the cross-attention heads.     intermediate_hidden_states (`torch.FloatTensor` of shape `(config.decoder_la...

[View in documentation](modeling_table_transformer.py_docs.md)

### `is_cross_attention`

Occurrences: 2

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None         batch_size...

[View in documentation](modeling_table_transformer.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...import (     ModelOutput,     auto_docstring,     is_timm_available,     logging,     requires_backends, ) from ...ut...

[View in documentation](modeling_table_transformer.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ... self.scaling = self.head_dim**-0.5          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...e.intermediate_channel_sizes[-1], config.d_model, kernel_size=1)          self.query_position_embeddings = nn.E...

[View in documentation](modeling_table_transformer.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...ntion:             # cross_attentions             key_states = self._shape(self.k_proj(key_value_states), -1, ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `key_value_states`

Occurrences: 8

Context: ...t_queries: Optional[torch.Tensor] = None,         key_value_states: Optional[torch.Tensor] = None,         spatial_p...

[View in documentation](modeling_table_transformer.py_docs.md)

### `key_value_states_original`

Occurrences: 2

Context: ...tial_position_embeddings is not None:             key_value_states_original = key_value_states             key_value_states =...

[View in documentation](modeling_table_transformer.py_docs.md)

### `labels`

Occurrences: 9

Context: ...nsor` of shape `(1,)`, *optional*, returned when `labels` are provided)):         Total loss as a linear c...

[View in documentation](modeling_table_transformer.py_docs.md)

### `last_hidden_state`

Occurrences: 12

Context: ...rmerModelOutput(Seq2SeqModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_table_transformer.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...batch_size, num_queries, hidden_size)         >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_table_transformer.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...p = True              if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...s_backends, ) from ...utils.backbone_utils import load_backbone from .configuration_table_transformer import Tabl...

[View in documentation](modeling_table_transformer.py_docs.md)

### `local_metadata`

Occurrences: 2

Context: ...rom_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msg...

[View in documentation](modeling_table_transformer.py_docs.md)

### `logits`

Occurrences: 12

Context: ...ng the individual losses. Useful for logging.     logits (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_table_transformer.py_docs.md)

### `loss_dict`

Occurrences: 7

Context: ...generalized         scale-invariant IoU loss.     loss_dict (`Dict`, *optional*):         A dictionary contai...

[View in documentation](modeling_table_transformer.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...        loss, loss_dict, auxiliary_outputs = self.loss_function(                 logits, labels, self.device, pre...

[View in documentation](modeling_table_transformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...sformerConfig     base_model_prefix = "model"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...os_like(attention_mask, dtype=attn_weights.dtype).masked_fill_(                     attention_mask, -torch.inf  ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `math`

Occurrences: 2

Context: ...e. """PyTorch Table Transformer model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_table_transformer.py_docs.md)

### `missing_keys`

Occurrences: 2

Context: ...self, state_dict, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_b...

[View in documentation](modeling_table_transformer.py_docs.md)

### `model_type`

Occurrences: 1

Context: ...     backbone_model_type = config.backbone_config.model_type         else:             raise ValueError("Eithe...

[View in documentation](modeling_table_transformer.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_table_transformer.py_docs.md)

### `modeling_detr`

Occurrences: 17

Context: ...     """ ) # Copied from transformers.models.detr.modeling_detr.DetrDecoderOutput with DETR->TABLE_TRANSFORMER,De...

[View in documentation](modeling_table_transformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_table_transformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithCrossA...

[View in documentation](modeling_table_transformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...utWithCrossAttentions, Seq2SeqModelOutput from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `n_steps`

Occurrences: 3

Context: ...nsformer def build_position_encoding(config):     n_steps = config.d_model // 2     if config.position_embe...

[View in documentation](modeling_table_transformer.py_docs.md)

### `named_children`

Occurrences: 1

Context: ...input model     """     for name, module in model.named_children():         if isinstance(module, nn.BatchNorm2d):...

[View in documentation](modeling_table_transformer.py_docs.md)

### `named_parameters`

Occurrences: 3

Context: ...pe:             for name, parameter in self.model.named_parameters():                 if config.use_timm_backbone:  ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `new_module`

Occurrences: 6

Context: ...f isinstance(module, nn.BatchNorm2d):             new_module = TableTransformerFrozenBatchNorm2d(module.num_fe...

[View in documentation](modeling_table_transformer.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...atch norm by frozen batch norm         with torch.no_grad():             replace_batch_norm(backbone)      ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `num_batches_tracked`

Occurrences: 1

Context: ...   ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_batches_tracked_key in state_dict...

[View in documentation](modeling_table_transformer.py_docs.md)

### `num_batches_tracked_key`

Occurrences: 3

Context: ..._keys, unexpected_keys, error_msgs     ):         num_batches_tracked_key = prefix + "num_batches_tracked"         if num_b...

[View in documentation](modeling_table_transformer.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...args.pop("out_indices", (1, 2, 3, 4))             num_channels = kwargs.pop("in_chans", config.num_channels)    ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ....FloatTensor` of shape `(batch_size, num_queries, num_classes + 1)`):         Classification logits (including ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...module = TableTransformerFrozenBatchNorm2d(module.num_features)              if module.weight.device != torch.de...

[View in documentation](modeling_table_transformer.py_docs.md)

### `num_heads`

Occurrences: 22

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Atte...

[View in documentation](modeling_table_transformer.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...r = nn.Linear(             config.d_model, config.num_labels + 1         )  # We add one for the "no object" c...

[View in documentation](modeling_table_transformer.py_docs.md)

### `num_layers`

Occurrences: 6

Context: ...d_model, hidden_dim=config.d_model, output_dim=4, num_layers=3         )          # Initialize weights and app...

[View in documentation](modeling_table_transformer.py_docs.md)

### `num_queries`

Occurrences: 10

Context: ...or` of shape `(config.decoder_layers, batch_size, num_queries, hidden_size)`, *optional*, returned when `config...

[View in documentation](modeling_table_transformer.py_docs.md)

### `object_queries`

Occurrences: 32

Context: ...   def with_pos_embed(self, tensor: torch.Tensor, object_queries: Optional[Tensor]):         return tensor if obje...

[View in documentation](modeling_table_transformer.py_docs.md)

### `out_indices`

Occurrences: 4

Context: ... if kwargs is None else kwargs.copy()             out_indices = kwargs.pop("out_indices", (1, 2, 3, 4))        ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `output_attentions`

Occurrences: 49

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` and `config.add_cross_attention=True` is pa...

[View in documentation](modeling_table_transformer.py_docs.md)

### `output_dim`

Occurrences: 3

Context: ...ut_dim=config.d_model, hidden_dim=config.d_model, output_dim=4, num_layers=3         )          # Initialize w...

[View in documentation](modeling_table_transformer.py_docs.md)

### `output_hidden_states`

Occurrences: 30

Context: ...ies=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,     ):         r"...

[View in documentation](modeling_table_transformer.py_docs.md)

### `output_stride`

Occurrences: 2

Context: ...      if config.dilation:                 kwargs["output_stride"] = kwargs.get("output_stride", 16)             b...

[View in documentation](modeling_table_transformer.py_docs.md)

### `outputs_class`

Occurrences: 3

Context: ..., None         if labels is not None:             outputs_class, outputs_coord = None, None             if self.c...

[View in documentation](modeling_table_transformer.py_docs.md)

### `outputs_coord`

Occurrences: 3

Context: ...if labels is not None:             outputs_class, outputs_coord = None, None             if self.config.auxiliary...

[View in documentation](modeling_table_transformer.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_table_transformer.py_docs.md)

### `pixel_mask`

Occurrences: 21

Context: ...    def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):         # send pixel_values throu...

[View in documentation](modeling_table_transformer.py_docs.md)

### `pixel_values`

Occurrences: 24

Context: ...eter.requires_grad_(False)      def forward(self, pixel_values: torch.Tensor, pixel_mask: torch.Tensor):        ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `pos_x`

Occurrences: 5

Context: ...ding_mode="floor") / self.embedding_dim)          pos_x = x_embed[:, :, :, None] / dim_t         pos_y = ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `pos_y`

Occurrences: 5

Context: ...   pos_x = x_embed[:, :, :, None] / dim_t         pos_y = y_embed[:, :, :, None] / dim_t         pos_x = ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `position_embedding`

Occurrences: 7

Context: ...er.     """      def __init__(self, conv_encoder, position_embedding):         super().__init__()         self.conv_en...

[View in documentation](modeling_table_transformer.py_docs.md)

### `position_embedding_type`

Occurrences: 3

Context: ...:     n_steps = config.d_model // 2     if config.position_embedding_type == "sine":         # TODO find a better way of ex...

[View in documentation](modeling_table_transformer.py_docs.md)

### `position_embeddings_list`

Occurrences: 2

Context: ...ape (batch_size, height, width)         features, position_embeddings_list = self.backbone(pixel_values, pixel_mask)        ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         inputs_...

[View in documentation](modeling_table_transformer.py_docs.md)

### `post_process_object_detection`

Occurrences: 2

Context: ...g). You can use [`~TableTransformerImageProcessor.post_process_object_detection`] to retrieve the         unnormalized bounding b...

[View in documentation](modeling_table_transformer.py_docs.md)

### `pred_boxes`

Occurrences: 9

Context: ...logits (including no-object) for all queries.     pred_boxes (`torch.FloatTensor` of shape `(batch_size, num_q...

[View in documentation](modeling_table_transformer.py_docs.md)

### `prediction`

Occurrences: 1

Context: ...a negative log-likehood (cross-entropy) for class prediction and a         bounding box loss. The latter is de...

[View in documentation](modeling_table_transformer.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...hidden_states_original), -1, batch_size)          proj_shape = (batch_size * self.num_heads, -1, self.head_dim...

[View in documentation](modeling_table_transformer.py_docs.md)

### `projected_feature_map`

Occurrences: 2

Context: ...nel dimension to d_model (256 by default)         projected_feature_map = self.input_projection(feature_map)          # T...

[View in documentation](modeling_table_transformer.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `query_position_embeddings`

Occurrences: 14

Context: ...t_queries: Optional[torch.Tensor] = None,         query_position_embeddings: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_table_transformer.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...ion_embeddings)          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...self, n):         super().__init__()         self.register_buffer("weight", torch.ones(n))         self.register_bu...

[View in documentation](modeling_table_transformer.py_docs.md)

### `replace_batch_norm`

Occurrences: 4

Context: ...opied from transformers.models.detr.modeling_detr.replace_batch_norm with Detr->TableTransformer def replace_batch_nor...

[View in documentation](modeling_table_transformer.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...rt Image          >>> file_path = hf_hub_download(repo_id="nielsr/example-pdf", repo_type="dataset", filena...

[View in documentation](modeling_table_transformer.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...h = hf_hub_download(repo_id="nielsr/example-pdf", repo_type="dataset", filename="example_pdf.png")         >>...

[View in documentation](modeling_table_transformer.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ocstring,     is_timm_available,     logging,     requires_backends, ) from ...utils.backbone_utils import load_backb...

[View in documentation](modeling_table_transformer.py_docs.md)

### `requires_grad_`

Occurrences: 4

Context: ...4" not in name:                         parameter.requires_grad_(False)                 else:                     ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `return_dict`

Occurrences: 31

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...       >>> inputs = image_processor(images=image, return_tensors="pt")          >>> # forward pass         >>> out...

[View in documentation](modeling_table_transformer.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ..._t = self.temperature ** (2 * torch.div(dim_t, 2, rounding_mode="floor") / self.embedding_dim)          pos_x = x...

[View in documentation](modeling_table_transformer.py_docs.md)

### `row_embeddings`

Occurrences: 3

Context: ...dim=256):         super().__init__()         self.row_embeddings = nn.Embedding(50, embedding_dim)         self.co...

[View in documentation](modeling_table_transformer.py_docs.md)

### `running_mean`

Occurrences: 6

Context: ...s", torch.zeros(n))         self.register_buffer("running_mean", torch.zeros(n))         self.register_buffer("r...

[View in documentation](modeling_table_transformer.py_docs.md)

### `running_var`

Occurrences: 6

Context: ...n", torch.zeros(n))         self.register_buffer("running_var", torch.ones(n))      def _load_from_state_dict( ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...nal), -1, batch_size)         else:             # self_attention             key_states = self._shape(self.k_proj(...

[View in documentation](modeling_table_transformer.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...     self.embed_dim = config.d_model         self.self_attn = TableTransformerAttention(             embed_di...

[View in documentation](modeling_table_transformer.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...=config.attention_dropout,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_table_transformer.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_table_transformer.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ...bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, batch_size: int):         return tensor.vie...

[View in documentation](modeling_table_transformer.py_docs.md)

### `sequence_length`

Occurrences: 14

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Attentions weights of...

[View in documentation](modeling_table_transformer.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          # class logits + predicted ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `source_len`

Occurrences: 12

Context: ..._states = value_states.view(*proj_shape)          source_len = key_states.size(1)          attn_weights = torc...

[View in documentation](modeling_table_transformer.py_docs.md)

### `source_seq_len`

Occurrences: 3

Context: ...size, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_table_transformer.py_docs.md)

### `spatial_position_embeddings`

Occurrences: 4

Context: ...ue_states: Optional[torch.Tensor] = None,         spatial_position_embeddings: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_table_transformer.py_docs.md)

### `state_dict`

Occurrences: 4

Context: ...n))      def _load_from_state_dict(         self, state_dict, prefix, local_metadata, strict, missing_keys, un...

[View in documentation](modeling_table_transformer.py_docs.md)

### `table_transformer`

Occurrences: 3

Context: ...PPredictionHead with Detr->TableTransformer,detr->table_transformer class TableTransformerMLPPredictionHead(nn.Module...

[View in documentation](modeling_table_transformer.py_docs.md)

### `target_len`

Occurrences: 17

Context: ... key_value_states is not None         batch_size, target_len, embed_dim = hidden_states.size()          # add ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `target_seq_len`

Occurrences: 3

Context: ...       # [batch_size, seq_len] -> [batch_size, 1, target_seq_len, source_seq_len]             attention_mask = _pr...

[View in documentation](modeling_table_transformer.py_docs.md)

### `target_sizes`

Occurrences: 3

Context: ...l VOC format (xmin, ymin, xmax, ymax)         >>> target_sizes = torch.tensor([image.size[::-1]])         >>> re...

[View in documentation](modeling_table_transformer.py_docs.md)

### `tgt_len`

Occurrences: 2

Context: ...             attention_mask, inputs_embeds.dtype, tgt_len=input_shape[-1]             )          # expand e...

[View in documentation](modeling_table_transformer.py_docs.md)

### `timm`

Occurrences: 4

Context: ...nsformerConfig   if is_timm_available():     from timm import create_model   logger = logging.get_logger...

[View in documentation](modeling_table_transformer.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `torch`

Occurrences: 121

Context: ...aclass from typing import Optional, Union  import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_table_transformer.py_docs.md)

### `torchvision.misc.ops`

Occurrences: 1

Context: ...affine parameters are fixed.      Copy-paste from torchvision.misc.ops with added eps before rqsrt, without which any ot...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers`

Occurrences: 19

Context: ...uxiliary decoding losses.     """ ) # Copied from transformers.models.detr.modeling_detr.DetrDecoderOutput with ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrAttention`

Occurrences: 1

Context: ...")      return position_embedding   # Copied from transformers.models.detr.modeling_detr.DetrAttention with DETR->TABLE_TRANSFORMER,Detr->TableTransform...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrConvEncoder`

Occurrences: 1

Context: ...       replace_batch_norm(module)   # Copied from transformers.models.detr.modeling_detr.DetrConvEncoder with Detr->TableTransformer class TableTransforme...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrConvModel`

Occurrences: 1

Context: ...re_map, mask))         return out   # Copied from transformers.models.detr.modeling_detr.DetrConvModel with Detr->TableTransformer class TableTransforme...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrDecoder`

Occurrences: 1

Context: ...tentions=all_attentions         )   # Copied from transformers.models.detr.modeling_detr.DetrDecoder with DETR->TABLE_TRANSFORMER,Detr->TableTransform...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrDecoderLayer.__init__`

Occurrences: 1

Context: ...er(GradientCheckpointingLayer):     # Copied from transformers.models.detr.modeling_detr.DetrDecoderLayer.__init__ with Detr->TableTransformer     def __init__(self...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrDecoderOutput`

Occurrences: 1

Context: ...uxiliary decoding losses.     """ ) # Copied from transformers.models.detr.modeling_detr.DetrDecoderOutput with DETR->TABLE_TRANSFORMER,Detr->TableTransform...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrEncoderLayer.__init__`

Occurrences: 1

Context: ...sformerEncoderLayer(nn.Module):     # Copied from transformers.models.detr.modeling_detr.DetrEncoderLayer.__init__ with Detr->TableTransformer     def __init__(self...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrForObjectDetection.__init__`

Occurrences: 1

Context: ...bleTransformerPreTrainedModel):     # Copied from transformers.models.detr.modeling_detr.DetrForObjectDetection.__init__ with Detr->TableTransformer     def __init__(self...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrFrozenBatchNorm2d`

Occurrences: 1

Context: ...[tuple[torch.FloatTensor]] = None   # Copied from transformers.models.detr.modeling_detr.DetrFrozenBatchNorm2d with Detr->TableTransformer class TableTransforme...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrLearnedPositionEmbedding`

Occurrences: 1

Context: ...te(0, 3, 1, 2)         return pos   # Copied from transformers.models.detr.modeling_detr.DetrLearnedPositionEmbedding with Detr->TableTransformer class TableTransforme...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrMLPPredictionHead`

Occurrences: 1

Context: ...uts.encoder_attentions,         )   # Copied from transformers.models.detr.modeling_detr.DetrMLPPredictionHead with Detr->TableTransformer,detr->table_transform...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrModel.__init__`

Occurrences: 1

Context: ...bleTransformerPreTrainedModel):     # Copied from transformers.models.detr.modeling_detr.DetrModel.__init__ with Detr->TableTransformer     def __init__(self...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrModelOutput`

Occurrences: 1

Context: ...uxiliary decoding losses.     """ ) # Copied from transformers.models.detr.modeling_detr.DetrModelOutput with DETR->TABLE_TRANSFORMER,Detr->TableTransform...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrObjectDetectionOutput`

Occurrences: 1

Context: ...rmerForObjectDetection`].     """ ) # Copied from transformers.models.detr.modeling_detr.DetrObjectDetectionOutput with Detr->TableTransformer,DetrImageProcessor->D...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.DetrSinePositionEmbedding`

Occurrences: 1

Context: ....dtype))          return out, pos   # Copied from transformers.models.detr.modeling_detr.DetrSinePositionEmbedding with Detr->TableTransformer class TableTransforme...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.build_position_encoding`

Occurrences: 1

Context: ...e[0], 1, 1, 1)         return pos   # Copied from transformers.models.detr.modeling_detr.build_position_encoding with Detr->TableTransformer def build_position_en...

[View in documentation](modeling_table_transformer.py_docs.md)

### `transformers.models.detr.modeling_detr.replace_batch_norm`

Occurrences: 1

Context: ...e         return x * scale + bias   # Copied from transformers.models.detr.modeling_detr.replace_batch_norm with Detr->TableTransformer def replace_batch_nor...

[View in documentation](modeling_table_transformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_table_transformer.py_docs.md)

### `unexpected_keys`

Occurrences: 2

Context: ...ct, prefix, local_metadata, strict, missing_keys, unexpected_keys, error_msgs     ):         num_batches_tracked_ke...

[View in documentation](modeling_table_transformer.py_docs.md)

### `unfreeze_backbone`

Occurrences: 1

Context: ...             param.requires_grad_(False)      def unfreeze_backbone(self):         for name, param in self.backbone.c...

[View in documentation](modeling_table_transformer.py_docs.md)

### `use_pretrained_backbone`

Occurrences: 1

Context: ...onfig.backbone,                 pretrained=config.use_pretrained_backbone,                 features_only=True,             ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states = inputs_embeds         hi...

[View in documentation](modeling_table_transformer.py_docs.md)

### `use_timm_backbone`

Occurrences: 4

Context: ...instead of the AutoBackbone API         if config.use_timm_backbone:             # We default to values which were pr...

[View in documentation](modeling_table_transformer.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `value_states`

Occurrences: 5

Context: ...oj(key_value_states), -1, batch_size)             value_states = self._shape(self.v_proj(key_value_states_origin...

[View in documentation](modeling_table_transformer.py_docs.md)

### `width_values`

Occurrences: 2

Context: ...  height, width = pixel_values.shape[-2:]         width_values = torch.arange(width, device=pixel_values.device)...

[View in documentation](modeling_table_transformer.py_docs.md)

### `with_pos_embed`

Occurrences: 3

Context: ...f.head_dim).transpose(1, 2).contiguous()      def with_pos_embed(self, tensor: torch.Tensor, object_queries: Optio...

[View in documentation](modeling_table_transformer.py_docs.md)

### `x_emb`

Occurrences: 2

Context: ...range(height, device=pixel_values.device)         x_emb = self.column_embeddings(width_values)         y_...

[View in documentation](modeling_table_transformer.py_docs.md)

### `x_embed`

Occurrences: 5

Context: ...pixel_mask.cumsum(1, dtype=torch.float32)         x_embed = pixel_mask.cumsum(2, dtype=torch.float32)      ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `y_emb`

Occurrences: 2

Context: ...mb = self.column_embeddings(width_values)         y_emb = self.row_embeddings(height_values)         pos ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `y_embed`

Occurrences: 5

Context: ...aise ValueError("No pixel mask provided")         y_embed = pixel_mask.cumsum(1, dtype=torch.float32)      ...

[View in documentation](modeling_table_transformer.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...orch.bool:                 attention_mask = torch.zeros_like(attention_mask, dtype=attn_weights.dtype).masked_...

[View in documentation](modeling_table_transformer.py_docs.md)

