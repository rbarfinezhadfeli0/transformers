# Keywords: modeling_bros.py

**File**: `src/transformers/models/bros/modeling_bros.py`
**Keywords extracted**: 221

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_bros.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_bros.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 3

Context: ...ort (     BaseModelOutputWithCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_bros.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Bros class BrosIntermediate(nn.Module)...

[View in documentation](modeling_bros.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler with Bert->Bros class BrosPooler(nn.Module):     ...

[View in documentation](modeling_bros.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->Bros class BrosSelfOutput(nn.Module): ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosAttention`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class BrosAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosBboxEmbeddings`

Occurrences: 2

Context: ...tack, dim=-1)         return bbox_pos_emb   class BrosBboxEmbeddings(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosConfig`

Occurrences: 2

Context: ...rn_tuple, logging from .configuration_bros import BrosConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_bros.py_docs.md)

### `BrosEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class BrosEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosForTokenClassification`

Occurrences: 5

Context: ...oss_attentions,         )   @auto_docstring class BrosForTokenClassification(BrosPreTrainedModel):     _keys_to_ignore_on_load...

[View in documentation](modeling_bros.py_docs.md)

### `BrosIntermediate`

Occurrences: 2

Context: ...eling_bert.BertIntermediate with Bert->Bros class BrosIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class BrosLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_bros.py_docs.md)

### `BrosModel`

Occurrences: 8

Context: ... attention mask is (precomputed for all layers in BrosModel forward() function)             attention_scores ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class BrosOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosPooler`

Occurrences: 2

Context: ...rt.modeling_bert.BertPooler with Bert->Bros class BrosPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosPositionalEmbedding1D`

Occurrences: 3

Context: ...Optional[tuple[torch.FloatTensor]] = None   class BrosPositionalEmbedding1D(nn.Module):     # Reference: https://github.com/k...

[View in documentation](modeling_bros.py_docs.md)

### `BrosPositionalEmbedding2D`

Occurrences: 2

Context: ...np.cos()], dim=-1)         return pos_emb   class BrosPositionalEmbedding2D(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosPreTrainedModel`

Occurrences: 6

Context: ...    return relation_score   @auto_docstring class BrosPreTrainedModel(PreTrainedModel):     config: BrosConfig     base...

[View in documentation](modeling_bros.py_docs.md)

### `BrosProcessor`

Occurrences: 8

Context: ...import torch         >>> from transformers import BrosProcessor, BrosModel          >>> processor = BrosProcessor...

[View in documentation](modeling_bros.py_docs.md)

### `BrosRelationExtractor`

Occurrences: 4

Context: ...oled_output)         return pooled_output   class BrosRelationExtractor(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class BrosSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosSelfOutput`

Occurrences: 2

Context: ...odeling_bert.BertSelfOutput with Bert->Bros class BrosSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_bros.py_docs.md)

### `BrosSpadeEEForTokenClassification`

Occurrences: 4

Context: ...edicts next token from one token.     """ ) class BrosSpadeEEForTokenClassification(BrosPreTrainedModel):     _keys_to_ignore_on_load...

[View in documentation](modeling_bros.py_docs.md)

### `BrosSpadeELForTokenClassification`

Occurrences: 4

Context: ...s (one entity to another entity).     """ ) class BrosSpadeELForTokenClassification(BrosPreTrainedModel):     _keys_to_ignore_on_load...

[View in documentation](modeling_bros.py_docs.md)

### `BrosSpadeOutput`

Occurrences: 3

Context: ...s of token classification models.     """ ) class BrosSpadeOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_bros.py_docs.md)

### `BrosTextEmbeddings`

Occurrences: 2

Context: ...box_pos_emb)          return bbox_pos_emb   class BrosTextEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_bros.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_bros.py_docs.md)

### `FloatTensor`

Occurrences: 21

Context: ...adeOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_bros.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_bros.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...osoft Research Asia LayoutLM Team Authors and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_bros.py_docs.md)

### `LayerNorm`

Occurrences: 9

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_bros.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ... **masked**.         initial_token_labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_bros.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_bros.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([BrosLayer(config) for _ in range(config.num_hidd...

[View in documentation](modeling_bros.py_docs.md)

### `Optional`

Occurrences: 73

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_bros.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_bros.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Bros model."""  import math from dataclasses impo...

[View in documentation](modeling_bros.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...fication scores for entity initial tokens (before SoftMax).     subsequent_token_logits (`torch.FloatTensor...

[View in documentation](modeling_bros.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 5

Context: ...BaseModelOutputWithPoolingAndCrossAttentions,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_bros.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_bros.py_docs.md)

### `__init__`

Occurrences: 34

Context: ...ob/master/pytorch/mem_transformer.py#L15      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_bros.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...del_prefix = "bros"      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_bros.py_docs.md)

### `add_cross_attention`

Occurrences: 6

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_bros.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...sPreTrainedModel):     def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_bros.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ...>>> encoding = processor("Hello, my dog is cute", add_special_tokens=False, return_tensors="pt")         >>> bbox = to...

[View in documentation](modeling_bros.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_bros.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_bros.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...or], BaseModelOutputWithCrossAttentions]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_bros.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_bros.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_bros.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_bros.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...nsor,         bbox_pos_emb: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_bros.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ...t_attentions=output_attentions,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_bros.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.Softmax(dim=-1)(attention_scores)          #...

[View in documentation](modeling_bros.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_bros.py_docs.md)

### `attention_scores`

Occurrences: 8

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_bros.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...king_to_forward from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from .configuration_br...

[View in documentation](modeling_bros.py_docs.md)

### `backbone_hidden_size`

Occurrences: 6

Context: ...elf.n_relations = config.n_relations         self.backbone_hidden_size = config.hidden_size         self.head_hidden_siz...

[View in documentation](modeling_bros.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: BrosConfig     base_model_prefix = "bros"      @torch.no_grad()     def _init_weig...

[View in documentation](modeling_bros.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...tial_token_logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.num_labels)`):         C...

[View in documentation](modeling_bros.py_docs.md)

### `bbox_embeddings`

Occurrences: 2

Context: ...eddings = BrosTextEmbeddings(config)         self.bbox_embeddings = BrosBboxEmbeddings(config)         self.encoder...

[View in documentation](modeling_bros.py_docs.md)

### `bbox_first_token_mask`

Occurrences: 20

Context: ...tion_mask: Optional[torch.Tensor] = None,         bbox_first_token_mask: Optional[torch.Tensor] = None,         token_typ...

[View in documentation](modeling_bros.py_docs.md)

### `bbox_pos`

Occurrences: 2

Context: ...r):         bbox_t = bbox.transpose(0, 1)         bbox_pos = bbox_t[None, :, :, :] - bbox_t[:, None, :, :]  ...

[View in documentation](modeling_bros.py_docs.md)

### `bbox_pos_emb`

Occurrences: 22

Context: ...tack.append(self.y_pos_emb(bbox[..., i]))         bbox_pos_emb = torch.cat(stack, dim=-1)         return bbox_po...

[View in documentation](modeling_bros.py_docs.md)

### `bbox_pos_scores`

Occurrences: 2

Context: ..._emb = bbox_pos_emb.permute([2, 0, 1, 3])         bbox_pos_scores = torch.einsum("bnid,bijd->bnij", (query_layer, b...

[View in documentation](modeling_bros.py_docs.md)

### `bbox_position_embeddings`

Occurrences: 2

Context: ...aled_bbox = bbox * self.config.bbox_scale         bbox_position_embeddings = self.bbox_embeddings(scaled_bbox)          enco...

[View in documentation](modeling_bros.py_docs.md)

### `bbox_projection`

Occurrences: 2

Context: ... = BrosPositionalEmbedding2D(config)         self.bbox_projection = nn.Linear(config.dim_bbox_sinusoid_emb_2d, conf...

[View in documentation](modeling_bros.py_docs.md)

### `bbox_scale`

Occurrences: 1

Context: ..., 0, 3]]         scaled_bbox = bbox * self.config.bbox_scale         bbox_position_embeddings = self.bbox_embe...

[View in documentation](modeling_bros.py_docs.md)

### `bbox_sinusoid_emb`

Occurrences: 2

Context: ... config):         super().__init__()         self.bbox_sinusoid_emb = BrosPositionalEmbedding2D(config)         self....

[View in documentation](modeling_bros.py_docs.md)

### `bbox_t`

Occurrences: 3

Context: ...   def forward(self, bbox: torch.Tensor):         bbox_t = bbox.transpose(0, 1)         bbox_pos = bbox_t[...

[View in documentation](modeling_bros.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_bros.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_bros.py_docs.md)

### `can_return_tuple`

Occurrences: 6

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple, logging from .configuration_bros import BrosConf...

[View in documentation](modeling_bros.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_bros.py_docs.md)

### `classifier_dropout`

Occurrences: 11

Context: ...ls          self.bros = BrosModel(config)         classifier_dropout = (             config.classifier_dropout if hasa...

[View in documentation](modeling_bros.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 3

Context: ...ead_hidden_size = config.hidden_size         self.classifier_dropout_prob = config.classifier_dropout_prob          self.dr...

[View in documentation](modeling_bros.py_docs.md)

### `configuration_bros`

Occurrences: 1

Context: ..., auto_docstring, can_return_tuple, logging from .configuration_bros import BrosConfig   logger = logging.get_logger(_...

[View in documentation](modeling_bros.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_bros.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...s_attention=True`"                 )              cross_attention_outputs = self.crossattention(                 attention_...

[View in documentation](modeling_bros.py_docs.md)

### `cross_attentions`

Occurrences: 3

Context: ...      attentions=all_self_attentions,             cross_attentions=all_cross_attentions,         )   # Copied from t...

[View in documentation](modeling_bros.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of token classific...

[View in documentation](modeling_bros.py_docs.md)

### `d_head`

Occurrences: 2

Context: ... encoding         batch_size, n_head, seq_length, d_head = query_layer.shape         bbox_pos_emb = bbox_p...

[View in documentation](modeling_bros.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...os model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_bros.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ense. """PyTorch Bros model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_bros.py_docs.md)

### `dim_bbox`

Occurrences: 3

Context: ...config):         super().__init__()          self.dim_bbox = config.dim_bbox         self.x_pos_emb = BrosPo...

[View in documentation](modeling_bros.py_docs.md)

### `dim_bbox_projection`

Occurrences: 1

Context: ...nn.Linear(config.dim_bbox_sinusoid_emb_2d, config.dim_bbox_projection, bias=False)      def forward(self, bbox: torch.T...

[View in documentation](modeling_bros.py_docs.md)

### `dummy_node`

Occurrences: 3

Context: ..._relations * self.head_hidden_size)          self.dummy_node = nn.Parameter(torch.zeros(1, self.backbone_hidde...

[View in documentation](modeling_bros.py_docs.md)

### `dummy_vec`

Occurrences: 2

Context: ...yer = self.query(self.drop(query_layer))          dummy_vec = self.dummy_node.unsqueeze(0).repeat(1, key_laye...

[View in documentation](modeling_bros.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...  encoder_extended_attention_mask = None          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_bros.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_bros.py_docs.md)

### `encoder_attention_mask`

Occurrences: 16

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_bros.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_bros.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...(encoder_hidden_shape, device=device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_bros.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_bros.py_docs.md)

### `encoder_hidden_states`

Occurrences: 20

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_bros.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...ings = self.bbox_embeddings(scaled_bbox)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_bros.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_bros.py_docs.md)

### `entity_linker`

Occurrences: 4

Context: ... Model with a token classification head on top (a entity_linker layer on top of the hidden-states output) e.g.   ...

[View in documentation](modeling_bros.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_bros.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk,             self.chunk_size_feed_forward,       ...

[View in documentation](modeling_bros.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_bros.py_docs.md)

### `forward`

Occurrences: 18

Context: ...lf.register_buffer("inv_freq", inv_freq)      def forward(self, pos_seq: torch.Tensor) -> torch.Tensor:    ...

[View in documentation](modeling_bros.py_docs.md)

### `from`

Occurrences: 23

Context: ...e License. """PyTorch Bros model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_bros.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ... BrosModel          >>> processor = BrosProcessor.from_pretrained("jinho8345/bros-base-uncased")          >>> model...

[View in documentation](modeling_bros.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_bros.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape, device)          # I...

[View in documentation](modeling_bros.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ayer else None          self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_bros.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_bros import BrosConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_bros.py_docs.md)

### `head_hidden_size`

Occurrences: 5

Context: ...one_hidden_size = config.hidden_size         self.head_hidden_size = config.hidden_size         self.classifier_drop...

[View in documentation](modeling_bros.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_bros.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_bros.py_docs.md)

### `hidden_shape`

Occurrences: 6

Context: ...r] = False,     ) -> tuple[torch.Tensor]:         hidden_shape = (hidden_states.shape[0], -1, self.num_attention...

[View in documentation](modeling_bros.py_docs.md)

### `hidden_size`

Occurrences: 26

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_bros.py_docs.md)

### `hidden_states`

Occurrences: 52

Context: ...en_logits: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_bros.py_docs.md)

### `initial_token_classifier`

Occurrences: 3

Context: ....g. for Named-Entity-Recognition (NER) tasks. The initial_token_classifier is used to     predict the first token of each en...

[View in documentation](modeling_bros.py_docs.md)

### `initial_token_labels`

Occurrences: 7

Context: ...ts_embeds: Optional[torch.Tensor] = None,         initial_token_labels: Optional[torch.Tensor] = None,         subsequen...

[View in documentation](modeling_bros.py_docs.md)

### `initial_token_layers`

Occurrences: 1

Context: ...os Model with a token classification head on top (initial_token_layers and subsequent_token_layer on top of the     hidd...

[View in documentation](modeling_bros.py_docs.md)

### `initial_token_logits`

Occurrences: 7

Context: ...s` is provided):         Classification loss.     initial_token_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_bros.py_docs.md)

### `initial_token_loss`

Occurrences: 3

Context: ... = bbox_first_token_mask.view(-1)                 initial_token_loss = loss_fct(                     initial_token_log...

[View in documentation](modeling_bros.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_bros.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...)._init_weights(module)         std = self.config.initializer_range         if isinstance(module, BrosRelationExtract...

[View in documentation](modeling_bros.py_docs.md)

### `input_ids`

Occurrences: 26

Context: ...        )      def forward(         self,         input_ids: Optional[torch.Tensor] = None,         token_typ...

[View in documentation](modeling_bros.py_docs.md)

### `input_shape`

Occurrences: 11

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_bros.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_bros.py_docs.md)

### `inputs_embeds`

Occurrences: 23

Context: ...ition_ids: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,     ) -> torch.Te...

[View in documentation](modeling_bros.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_bros.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_bros.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_bros.py_docs.md)

### `inv_attention_mask`

Occurrences: 4

Context: ...oken (sequence token classification) mask         inv_attention_mask = 1 - attention_mask         batch_size, max_seq_...

[View in documentation](modeling_bros.py_docs.md)

### `inv_freq`

Occurrences: 4

Context: ...emb_1d = config.dim_bbox_sinusoid_emb_1d          inv_freq = 1 / (             10000 ** (torch.arange(0.0, s...

[View in documentation](modeling_bros.py_docs.md)

### `invalid_token_mask`

Occurrences: 2

Context: ...       device = inv_attention_mask.device         invalid_token_mask = torch.cat([inv_attention_mask, torch.zeros([bat...

[View in documentation](modeling_bros.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_bros.py_docs.md)

### `is_cross_attention`

Occurrences: 2

Context: ...der's padding tokens are not attended to.         is_cross_attention = encoder_hidden_states is not None          if i...

[View in documentation](modeling_bros.py_docs.md)

### `is_decoder`

Occurrences: 10

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder      def forward(         sel...

[View in documentation](modeling_bros.py_docs.md)

### `key_layer`

Occurrences: 15

Context: ... None          if is_cross_attention:             key_layer = self.key(encoder_hidden_states).view(hidden_sha...

[View in documentation](modeling_bros.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...n BaseModelOutputWithCrossAttentions(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_bros.py_docs.md)

### `last_hidden_states`

Occurrences: 12

Context: ...      >>> outputs = model(**encoding)         >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_bros.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...fig.add_cross_attention else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_bros.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_bros.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_bros.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states=hid...

[View in documentation](modeling_bros.py_docs.md)

### `loss_fct`

Occurrences: 9

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             if bbox_first_to...

[View in documentation](modeling_bros.py_docs.md)

### `masked_fill`

Occurrences: 4

Context: ...subsequent_token_logits = subsequent_token_logits.masked_fill(             invalid_token_mask[:, None, :], torc...

[View in documentation](modeling_bros.py_docs.md)

### `math`

Occurrences: 2

Context: ...er the License. """PyTorch Bros model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_bros.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_bros.py_docs.md)

### `max_seq_length`

Occurrences: 8

Context: ...ion_mask = 1 - attention_mask         batch_size, max_seq_length = inv_attention_mask.shape         device = inv_a...

[View in documentation](modeling_bros.py_docs.md)

### `mem_transformer`

Occurrences: 1

Context: ....com/kimiyoung/transformer-xl/blob/master/pytorch/mem_transformer.py#L15      def __init__(self, config):         s...

[View in documentation](modeling_bros.py_docs.md)

### `modeling_bert`

Occurrences: 3

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->Bros class BrosSelfOutp...

[View in documentation](modeling_bros.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_bros.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions, ...

[View in documentation](modeling_bros.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...sAttentions,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_bros.py_docs.md)

### `n_head`

Occurrences: 1

Context: ...   # bbox positional encoding         batch_size, n_head, seq_length, d_head = query_layer.shape         b...

[View in documentation](modeling_bros.py_docs.md)

### `n_relations`

Occurrences: 10

Context: ... config):         super().__init__()         self.n_relations = config.n_relations         self.backbone_hidden...

[View in documentation](modeling_bros.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_bros.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...Config     base_model_prefix = "bros"      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_bros.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_bros.py_docs.md)

### `num_boxes`

Occurrences: 4

Context: ... bbox ('torch.FloatTensor' of shape '(batch_size, num_boxes, 4)'):             Bounding box coordinates for e...

[View in documentation](modeling_bros.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...  # we need to make broadcastable to [batch_size, num_heads, seq_length, seq_length]         if self.config.i...

[View in documentation](modeling_bros.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...duleList([BrosLayer(config) for _ in range(config.num_hidden_layers)])      @can_return_tuple     def forward(       ...

[View in documentation](modeling_bros.py_docs.md)

### `num_labels`

Occurrences: 13

Context: ...r` of shape `(batch_size, sequence_length, config.num_labels)`):         Classification scores for entity init...

[View in documentation](modeling_bros.py_docs.md)

### `output_attentions`

Occurrences: 32

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[torch.Tensor] = False,     ) -> tuple[t...

[View in documentation](modeling_bros.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_bros.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_bros.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_bros.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_bros.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_bros.py_docs.md)

### `pos_emb`

Occurrences: 2

Context: ...1, 1, self.dim_bbox_sinusoid_emb_1d // 2)         pos_emb = torch.cat([sinusoid_inp.sin(), sinusoid_inp.cos...

[View in documentation](modeling_bros.py_docs.md)

### `pos_seq`

Occurrences: 3

Context: ...ffer("inv_freq", inv_freq)      def forward(self, pos_seq: torch.Tensor) -> torch.Tensor:         seq_size ...

[View in documentation](modeling_bros.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_bros.py_docs.md)

### `position_ids`

Occurrences: 22

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_bros.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...fig) if add_pooling_layer else None          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_bros.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_bros.py_docs.md)

### `query_layer`

Occurrences: 13

Context: ...ttention_heads, self.attention_head_size)         query_layer = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_bros.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ....dim_bbox_sinusoid_emb_1d)         )         self.register_buffer("inv_freq", inv_freq)      def forward(self, pos_...

[View in documentation](modeling_bros.py_docs.md)

### `relation_score`

Occurrences: 2

Context: ...self.n_relations, self.head_hidden_size)          relation_score = torch.matmul(             query_layer.permute(2...

[View in documentation](modeling_bros.py_docs.md)

### `return_dict`

Occurrences: 21

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple[torc...

[View in documentation](modeling_bros.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...Hello, my dog is cute", add_special_tokens=False, return_tensors="pt")         >>> bbox = torch.tensor([[[0, 0, 1,...

[View in documentation](modeling_bros.py_docs.md)

### `scaled_bbox`

Occurrences: 2

Context: ...ox = bbox[:, :, [0, 1, 2, 1, 2, 3, 0, 3]]         scaled_bbox = bbox * self.config.bbox_scale         bbox_posi...

[View in documentation](modeling_bros.py_docs.md)

### `self_attention_outputs`

Occurrences: 4

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_bros.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states=hidden_sta...

[View in documentation](modeling_bros.py_docs.md)

### `self_token_mask`

Occurrences: 4

Context: ...sequent_token_logits.dtype).min         )         self_token_mask = torch.eye(max_seq_length, max_seq_length + 1).t...

[View in documentation](modeling_bros.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = BrosAttention(config...

[View in documentation](modeling_bros.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_bros.py_docs.md)

### `seq_size`

Occurrences: 2

Context: ..., pos_seq: torch.Tensor) -> torch.Tensor:         seq_size = pos_seq.size()         b1, b2, b3 = seq_size   ...

[View in documentation](modeling_bros.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.num_labels)`):         Classification sco...

[View in documentation](modeling_bros.py_docs.md)

### `sequence_output`

Occurrences: 7

Context: ...,             return_dict=True,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_bros.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_bros.py_docs.md)

### `sinusoid_inp`

Occurrences: 3

Context: ..._seq.size()         b1, b2, b3 = seq_size         sinusoid_inp = pos_seq.view(b1, b2, b3, 1) * self.inv_freq.vie...

[View in documentation](modeling_bros.py_docs.md)

### `subsequent_token_classifier`

Occurrences: 3

Context: ...  predict the first token of each entity, and the subsequent_token_classifier is used to predict the subsequent     tokens with...

[View in documentation](modeling_bros.py_docs.md)

### `subsequent_token_labels`

Occurrences: 6

Context: ...en_labels: Optional[torch.Tensor] = None,         subsequent_token_labels: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_bros.py_docs.md)

### `subsequent_token_layer`

Occurrences: 1

Context: ...ssification head on top (initial_token_layers and subsequent_token_layer on top of the     hidden-states output) e.g. for ...

[View in documentation](modeling_bros.py_docs.md)

### `subsequent_token_logits`

Occurrences: 12

Context: ...s for entity initial tokens (before SoftMax).     subsequent_token_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_bros.py_docs.md)

### `subsequent_token_loss`

Occurrences: 2

Context: ...ls = subsequent_token_labels.view(-1)             subsequent_token_loss = loss_fct(                 subsequent_token_logi...

[View in documentation](modeling_bros.py_docs.md)

### `subsequent_token_mask`

Occurrences: 3

Context: ...sequent_token_logits.dtype).min         )         subsequent_token_mask = attention_mask.view(-1).bool()          loss = ...

[View in documentation](modeling_bros.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_bros.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_bros.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_bros.py_docs.md)

### `token_type_ids`

Occurrences: 25

Context: ... -1)))         self.register_buffer(             "token_type_ids",             torch.zeros(                 self.p...

[View in documentation](modeling_bros.py_docs.md)

### `torch`

Occurrences: 146

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_bros.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_bros.py_docs.md)

### `transformers`

Occurrences: 7

Context: ... + (None,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Ber...

[View in documentation](modeling_bros.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Bros class BrosIntermediate(nn.Module)...

[View in documentation](modeling_bros.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...s=all_cross_attentions,         )   # Copied from transformers.models.bert.modeling_bert.BertPooler with Bert->Bros class BrosPooler(nn.Module):     ...

[View in documentation](modeling_bros.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ... + (None,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->Bros class BrosSelfOutput(nn.Module): ...

[View in documentation](modeling_bros.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_bros.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_bros.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_bros.py_docs.md)

### `value_layer`

Occurrences: 3

Context: ...s).view(hidden_shape).transpose(1, 2)             value_layer = self.value(encoder_hidden_states).view(hidden_s...

[View in documentation](modeling_bros.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_bros.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_bros.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ...config):         super().__init__()          self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_bros.py_docs.md)

### `x_pos_emb`

Occurrences: 2

Context: ...     self.dim_bbox = config.dim_bbox         self.x_pos_emb = BrosPositionalEmbedding1D(config)         self....

[View in documentation](modeling_bros.py_docs.md)

### `y_pos_emb`

Occurrences: 2

Context: ... = BrosPositionalEmbedding1D(config)         self.y_pos_emb = BrosPositionalEmbedding1D(config)      def forw...

[View in documentation](modeling_bros.py_docs.md)

