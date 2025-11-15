# Keywords: modeling_nystromformer.py

**File**: `src/transformers/models/nystromformer/modeling_nystromformer.py`
**Keywords extracted**: 192

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_nystromformer.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_nystromformer.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_nystromformer.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Nystromformer class NystromformerInter...

[View in documentation](modeling_nystromformer.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->Nystromformer class NystromformerOutpu...

[View in documentation](modeling_nystromformer.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->Nystromformer class NystromformerPredi...

[View in documentation](modeling_nystromformer.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput class NystromformerSelfOutput(nn.Module):     def...

[View in documentation](modeling_nystromformer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_nystromformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_nystromformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 UW-Madison The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_nystromformer.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_nystromformer.py_docs.md)

### `LongTensor`

Occurrences: 31

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_nystromformer.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([NystromformerLayer(config) for _ in range(config...

[View in documentation](modeling_nystromformer.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...thPastAndCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerAttention`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class NystromformerAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerClassificationHead`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class NystromformerClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerConfig`

Occurrences: 2

Context: ...gging, ) from .configuration_nystromformer import NystromformerConfig   logger = logging.get_logger(__name__)   class N...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class NystromformerEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class NystromformerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerForMaskedLM`

Occurrences: 2

Context: ...oss_attentions,         )   @auto_docstring class NystromformerForMaskedLM(NystromformerPreTrainedModel):     _tied_weights_...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class NystromformerForMultipleChoice(NystromformerPreTrainedModel):     def __init__(s...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class NystromformerForQuestionAnswering(NystromformerPreTrainedModel):     def __init__(s...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class NystromformerForSequenceClassification(NystromformerPreTrainedModel):     def __init__(s...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class NystromformerForTokenClassification(NystromformerPreTrainedModel):     def __init__(s...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerIntermediate`

Occurrences: 2

Context: ...t.BertIntermediate with Bert->Nystromformer class NystromformerIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerLMPredictionHead`

Occurrences: 2

Context: ...rtLMPredictionHead with Bert->Nystromformer class NystromformerLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerLayer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class NystromformerLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerModel`

Occurrences: 9

Context: ... attention mask is (precomputed for all layers in NystromformerModel forward() function)                 attention_sco...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerOnlyMLMHead`

Occurrences: 2

Context: ...rt.BertOnlyMLMHead with Bert->Nystromformer class NystromformerOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerOutput`

Occurrences: 2

Context: ...ng_bert.BertOutput with Bert->Nystromformer class NystromformerOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerPreTrainedModel`

Occurrences: 8

Context: ... return prediction_scores   @auto_docstring class NystromformerPreTrainedModel(PreTrainedModel):     config: NystromformerConfig...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerPredictionHeadTransform`

Occurrences: 2

Context: ...ctionHeadTransform with Bert->Nystromformer class NystromformerPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class NystromformerSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `NystromformerSelfOutput`

Occurrences: 2

Context: ...rs.models.bert.modeling_bert.BertSelfOutput class NystromformerSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `Optional`

Occurrences: 56

Context: ...mformer model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_nystromformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_nystromformer.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_nystromformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Nystromformer model."""  import math from typing ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_nystromformer.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_nystromformer.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_nystromformer.py_docs.md)

### `__init__`

Occurrences: 36

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...ion = NystromformerAttention(config)         self.add_cross_attention = config.add_cross_attention         self.interme...

[View in documentation](modeling_nystromformer.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_nystromformer.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...         return_dict: bool = True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_nystromformer.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import (     auto_docstring,     lo...

[View in documentation](modeling_nystromformer.py_docs.md)

### `attention_head_size`

Occurrences: 9

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_nystromformer.py_docs.md)

### `attention_mask`

Occurrences: 36

Context: ...eturn value      def forward(self, hidden_states, attention_mask=None, output_attentions=False):         batch_siz...

[View in documentation](modeling_nystromformer.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...tates, attention_mask, output_attentions)         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ... = attention_scores + attention_mask              attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_nystromformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          if self.conv_kernel_size is not None:  ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `attention_scores`

Occurrences: 8

Context: ...f self.num_landmarks == self.seq_len:             attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_nystromformer.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...ly_chunking_to_forward from ...utils import (     auto_docstring,     logging, ) from .configuration_nystromformer...

[View in documentation](modeling_nystromformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...rainedModel):     config: NystromformerConfig     base_model_prefix = "nystromformer"     supports_gradient_checkpoin...

[View in documentation](modeling_nystromformer.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...tion_mask=None, output_attentions=False):         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_nystromformer.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_nystromformer.py_docs.md)

### `configuration_nystromformer`

Occurrences: 1

Context: ...import (     auto_docstring,     logging, ) from .configuration_nystromformer import NystromformerConfig   logger = logging.get...

[View in documentation](modeling_nystromformer.py_docs.md)

### `context_layer`

Occurrences: 10

Context: ...nal.softmax(attention_scores, dim=-1)             context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `conv_kernel_size`

Occurrences: 6

Context: ...q_len = config.segment_means_seq_len         self.conv_kernel_size = config.conv_kernel_size          if config.inv_...

[View in documentation](modeling_nystromformer.py_docs.md)

### `cross_attentions`

Occurrences: 2

Context: ...ttentions=encoder_outputs.attentions,             cross_attentions=encoder_outputs.cross_attentions,         )   @au...

[View in documentation](modeling_nystromformer.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...t_proj(x)         return x   @auto_docstring(     custom_intro="""     Nyströmformer Model transformer with a se...

[View in documentation](modeling_nystromformer.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ention_mask(attention_mask, input_shape)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_nystromformer.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...   inputs_embeds=inputs_embeds,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_nystromformer.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_nystromformer.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `forward`

Occurrences: 20

Context: ...             persistent=False,         )      def forward(self, input_ids=None, token_type_ids=None, positi...

[View in documentation](modeling_nystromformer.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_nystromformer.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          embedding_o...

[View in documentation](modeling_nystromformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_nystromformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...mer import NystromformerConfig   logger = logging.get_logger(__name__)   class NystromformerEmbeddings(nn.Modu...

[View in documentation](modeling_nystromformer.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_nystromformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_nystromformer.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_nystromformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_nystromformer.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_nystromformer.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          hidden_state = outputs[0]  # (bs * num_choices, seq_len, dim) ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `hidden_states`

Occurrences: 66

Context: ...    )         return value      def forward(self, hidden_states, attention_mask=None, output_attentions=False):  ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_nystromformer.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_nystromformer.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...           self.conv = nn.Conv2d(                 in_channels=self.num_attention_heads,                 out_cha...

[View in documentation](modeling_nystromformer.py_docs.md)

### `init_option`

Occurrences: 3

Context: ...if config.inv_coeff_init_option:             self.init_option = config["inv_init_coeff_option"]         else:  ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `input_ids`

Occurrences: 36

Context: ...ersistent=False,         )      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, inp...

[View in documentation](modeling_nystromformer.py_docs.md)

### `input_shape`

Occurrences: 10

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_nystromformer.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_nystromformer.py_docs.md)

### `inputs_embeds`

Occurrences: 36

Context: ...ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_nystromformer.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `inv_coeff_init_option`

Occurrences: 1

Context: ...size = config.conv_kernel_size          if config.inv_coeff_init_option:             self.init_option = config["inv_init_...

[View in documentation](modeling_nystromformer.py_docs.md)

### `inv_init_coeff_option`

Occurrences: 1

Context: ...it_option:             self.init_option = config["inv_init_coeff_option"]         else:             self.init_option = "o...

[View in documentation](modeling_nystromformer.py_docs.md)

### `iterative_inv`

Occurrences: 2

Context: ...-Penrose inverse via the iterative method     def iterative_inv(self, mat, n_iter=6):         identity = torch.ey...

[View in documentation](modeling_nystromformer.py_docs.md)

### `k_landmarks`

Occurrences: 3

Context: ...head_size,             ).mean(dim=-2)             k_landmarks = key_layer.reshape(                 -1,         ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...hannels=self.num_attention_heads,                 kernel_size=(self.conv_kernel_size, 1),                 paddi...

[View in documentation](modeling_nystromformer.py_docs.md)

### `key_layer`

Occurrences: 6

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `key_value`

Occurrences: 4

Context: ... -2)          for _ in range(n_iter):             key_value = torch.matmul(key, value)             value = to...

[View in documentation](modeling_nystromformer.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_nystromformer.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_nystromformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_nystromformer.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_nystromformer.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, attention_mask, out...

[View in documentation](modeling_nystromformer.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_nystromformer.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...ction_scores = self.cls(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `math`

Occurrences: 5

Context: ...cense. """PyTorch Nystromformer model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings + 2, config.hidden_size)         self.token_type_...

[View in documentation](modeling_nystromformer.py_docs.md)

### `modeling_bert`

Occurrences: 6

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class NystromformerSelfOutput(nn.M...

[View in documentation](modeling_nystromformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...SELoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_nystromformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_nystromformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_nystromformer.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_nystromformer.py_docs.md)

### `n_iter`

Occurrences: 2

Context: ...iterative method     def iterative_inv(self, mat, n_iter=6):         identity = torch.eye(mat.size(-1), de...

[View in documentation](modeling_nystromformer.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_nystromformer.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_nystromformer.py_docs.md)

### `new_value_layer`

Occurrences: 2

Context: ...rnel_1, self.iterative_inv(kernel_2))             new_value_layer = torch.matmul(kernel_3, value_layer)            ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `num_attention_heads`

Occurrences: 14

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `num_choices`

Occurrences: 12

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_nystromformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...[NystromformerLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `num_labels`

Occurrences: 19

Context: ...f.out_proj = nn.Linear(config.hidden_size, config.num_labels)          self.config = config      def forward(s...

[View in documentation](modeling_nystromformer.py_docs.md)

### `num_landmarks`

Occurrences: 7

Context: ...on_heads * self.attention_head_size          self.num_landmarks = config.num_landmarks         self.seq_len = con...

[View in documentation](modeling_nystromformer.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...hannels=self.num_attention_heads,                 out_channels=self.num_attention_heads,                 kernel_...

[View in documentation](modeling_nystromformer.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ....Dropout(config.hidden_dropout_prob)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_nystromformer.py_docs.md)

### `output_attentions`

Occurrences: 33

Context: ...forward(self, hidden_states, attention_mask=None, output_attentions=False):         batch_size, seq_length, _ = hidde...

[View in documentation](modeling_nystromformer.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_nystromformer.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_nystromformer.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ...ts[0]  # (bs * num_choices, seq_len, dim)         pooled_output = hidden_state[:, 0]  # (bs * num_choices, dim)  ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings + 2...

[View in documentation](modeling_nystromformer.py_docs.md)

### `position_ids`

Occurrences: 33

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_nystromformer.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_nystromformer.py_docs.md)

### `pre_classifier`

Occurrences: 2

Context: ...mformer = NystromformerModel(config)         self.pre_classifier = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_nystromformer.py_docs.md)

### `prediction_scores`

Occurrences: 6

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_nystromformer.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_nystromformer.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_nystromformer.py_docs.md)

### `q_landmarks`

Occurrences: 3

Context: ...on_probs, value_layer)          else:             q_landmarks = query_layer.reshape(                 -1,       ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...mformer = NystromformerModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_nystromformer.py_docs.md)

### `query_layer`

Occurrences: 6

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_nystromformer.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ... logits = self.classifier(pooled_output)          reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_nystromformer.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ):         all_hidden_states = ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `segment_means_seq_len`

Occurrences: 1

Context: ...onfig.num_landmarks         self.seq_len = config.segment_means_seq_len         self.conv_kernel_size = config.conv_kerne...

[View in documentation](modeling_nystromformer.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...tion_mask=None, output_attentions=False):         self_attention_outputs = self.attention(hidden_states, attention_mask, o...

[View in documentation](modeling_nystromformer.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...tion_mask=None, output_attentions=False):         self_outputs = self.self(hidden_states, attention_mask, output...

[View in documentation](modeling_nystromformer.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...num_landmarks = config.num_landmarks         self.seq_len = config.segment_means_seq_len         self.conv_...

[View in documentation](modeling_nystromformer.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = NystromformerAttenti...

[View in documentation](modeling_nystromformer.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_nystromformer.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `sequence_output`

Occurrences: 15

Context: ...erLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_nystromformer.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_nystromformer.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_nystromformer.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_nystromformer.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_nystromformer.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_nystromformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...onfig     base_model_prefix = "nystromformer"     supports_gradient_checkpointing = True   @auto_docstring class NystromformerModel...

[View in documentation](modeling_nystromformer.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_nystromformer.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ..._embeddings + 2, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_nystromformer.py_docs.md)

### `token_type_ids`

Occurrences: 38

Context: ...     )         self.register_buffer(             "token_type_ids",             torch.zeros(self.position_ids.size(...

[View in documentation](modeling_nystromformer.py_docs.md)

### `torch`

Occurrences: 98

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_nystromformer.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_nystromformer.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...     end_logits = end_logits.squeeze(-1)          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_nystromformer.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Nystromformer class NystromformerInter...

[View in documentation](modeling_nystromformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMPredictionHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLMPredictionHead with Bert->Nystromformer class NystromformerLMPre...

[View in documentation](modeling_nystromformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->Nystromformer class NystromformerOnlyM...

[View in documentation](modeling_nystromformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->Nystromformer class NystromformerOutpu...

[View in documentation](modeling_nystromformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...ns=all_self_attentions,         )   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->Nystromformer class NystromformerPredi...

[View in documentation](modeling_nystromformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class NystromformerSelfOutput(nn.Module):     def...

[View in documentation](modeling_nystromformer.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_nystromformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...PyTorch Nystromformer model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_nystromformer.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_nystromformer.py_docs.md)

### `value_layer`

Occurrences: 4

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_nystromformer.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_nystromformer.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_nystromformer.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_nystromformer.py_docs.md)

