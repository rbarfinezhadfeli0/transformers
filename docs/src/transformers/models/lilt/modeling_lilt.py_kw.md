# Keywords: modeling_lilt.py

**File**: `src/transformers/models/lilt/modeling_lilt.py`
**Keywords extracted**: 239

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_lilt.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...      >>> from transformers import AutoTokenizer, AutoModel         >>> from datasets import load_dataset    ...

[View in documentation](modeling_lilt.py_docs.md)

### `AutoModelForQuestionAnswering`

Occurrences: 2

Context: ...      >>> from transformers import AutoTokenizer, AutoModelForQuestionAnswering         >>> from datasets import load_dataset    ...

[View in documentation](modeling_lilt.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...      >>> from transformers import AutoTokenizer, AutoModelForSequenceClassification         >>> from datasets import load_dataset    ...

[View in documentation](modeling_lilt.py_docs.md)

### `AutoModelForTokenClassification`

Occurrences: 2

Context: ...      >>> from transformers import AutoTokenizer, AutoModelForTokenClassification         >>> from datasets import load_dataset    ...

[View in documentation](modeling_lilt.py_docs.md)

### `AutoTokenizer`

Occurrences: 8

Context: ...   ```python         >>> from transformers import AutoTokenizer, AutoModel         >>> from datasets import load_...

[View in documentation](modeling_lilt.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_lilt.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     QuestionAnsw...

[View in documentation](modeling_lilt.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_lilt.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class LiltIntermediate(nn.Module):     def __init...

[View in documentation](modeling_lilt.py_docs.md)

### `BertLayer`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertLayer.feed_forward_chunk     def feed_forward_chunk(sel...

[View in documentation](modeling_lilt.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in BertModel forward() function)             layout_attention_...

[View in documentation](modeling_lilt.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput class LiltOutput(nn.Module):     def __init__(sel...

[View in documentation](modeling_lilt.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler class LiltPooler(nn.Module):     def __init__(sel...

[View in documentation](modeling_lilt.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput class LiltSelfOutput(nn.Module):     def __init__...

[View in documentation](modeling_lilt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modeling_lilt.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...ch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_lilt.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_lilt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_lilt.py_docs.md)

### `IndexError`

Occurrences: 2

Context: ...position_embeddings(bbox[:, :, 3])         except IndexError as e:             raise IndexError("The `bbox` co...

[View in documentation](modeling_lilt.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltAttention`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class LiltAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltClassificationHead`

Occurrences: 2

Context: ...dd_pooling_layer=False)         self.classifier = LiltClassificationHead(config)          # Initialize weights and apply f...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltConfig`

Occurrences: 2

Context: ...ocstring, logging from .configuration_lilt import LiltConfig   logger = logging.get_logger(__name__)   class L...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class LiltEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltForQuestionAnswering`

Occurrences: 2

Context: ..._proj(x)         return x   @auto_docstring class LiltForQuestionAnswering(LiltPreTrainedModel):     # Copied from transform...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltForSequenceClassification`

Occurrences: 2

Context: ...     output) e.g. for GLUE tasks.     """ ) class LiltForSequenceClassification(LiltPreTrainedModel):     # Copied from transform...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class LiltForTokenClassification(LiltPreTrainedModel):     # Copied from transform...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltIntermediate`

Occurrences: 3

Context: ....models.bert.modeling_bert.BertIntermediate class LiltIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class LiltLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltLayoutEmbeddings`

Occurrences: 2

Context: ...tion_ids.unsqueeze(0).expand(input_shape)   class LiltLayoutEmbeddings(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltModel`

Occurrences: 5

Context: ...   _no_split_modules = []   @auto_docstring class LiltModel(LiltPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltOutput`

Occurrences: 3

Context: ...ormers.models.bert.modeling_bert.BertOutput class LiltOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltPooler`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertPooler class LiltPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltPreTrainedModel`

Occurrences: 6

Context: ...     return pooled_output   @auto_docstring class LiltPreTrainedModel(PreTrainedModel):     config: LiltConfig     base...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltSelfAttention`

Occurrences: 2

Context: ...       return spatial_position_embeddings   class LiltSelfAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltSelfOutput`

Occurrences: 3

Context: ...rs.models.bert.modeling_bert.BertSelfOutput class LiltSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lilt.py_docs.md)

### `LiltTextEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class LiltTextEmbeddings(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lilt.py_docs.md)

### `LongTensor`

Occurrences: 21

Context: ...utWithPooling]:         r"""         bbox (`torch.LongTensor` of shape `(batch_size, sequence_length, 4)`, *op...

[View in documentation](modeling_lilt.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([LiltLayer(config) for _ in range(config.num_hidd...

[View in documentation](modeling_lilt.py_docs.md)

### `Optional`

Occurrences: 49

Context: ...ch LiLT model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_lilt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_lilt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch LiLT model."""  import math from typing import Op...

[View in documentation](modeling_lilt.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...eModelOutput,     BaseModelOutputWithPooling,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_lilt.py_docs.md)

### `RobertaClassificationHead`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaClassificationHead with Roberta->Lilt class LiltClassificationHead(n...

[View in documentation](modeling_lilt.py_docs.md)

### `RobertaForQuestionAnswering`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaForQuestionAnswering.__init__ with Roberta->Lilt, roberta->lilt     de...

[View in documentation](modeling_lilt.py_docs.md)

### `RobertaForSequenceClassification`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaForSequenceClassification.__init__ with Roberta->Lilt, roberta->lilt     de...

[View in documentation](modeling_lilt.py_docs.md)

### `RobertaForTokenClassification`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaForTokenClassification.__init__ with Roberta->Lilt, roberta->lilt     de...

[View in documentation](modeling_lilt.py_docs.md)

### `RobertaModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in RobertaModel forward() function)             attention_scores ...

[View in documentation](modeling_lilt.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...ithPooling,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_lilt.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_lilt.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_lilt.py_docs.md)

### `__init__`

Occurrences: 33

Context: ..._)   class LiltTextEmbeddings(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_lilt.py_docs.md)

### `add_pooling_layer`

Occurrences: 6

Context: ...tPreTrainedModel):     def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_lilt.py_docs.md)

### `all_head_size`

Occurrences: 9

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_lilt.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...on[tuple[torch.Tensor], BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_lilt.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_lilt.py_docs.md)

### `answer_end_index`

Occurrences: 2

Context: ...index = outputs.start_logits.argmax()         >>> answer_end_index = outputs.end_logits.argmax()          >>> predic...

[View in documentation](modeling_lilt.py_docs.md)

### `answer_start_index`

Occurrences: 2

Context: ...     >>> outputs = model(**encoding)          >>> answer_start_index = outputs.start_logits.argmax()         >>> answe...

[View in documentation](modeling_lilt.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 3

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import auto_docstring, logging from...

[View in documentation](modeling_lilt.py_docs.md)

### `attention_head_size`

Occurrences: 5

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_lilt.py_docs.md)

### `attention_mask`

Occurrences: 26

Context: ...    hidden_states,         layout_inputs,         attention_mask=None,         output_attentions=False,     ):    ...

[View in documentation](modeling_lilt.py_docs.md)

### `attention_output`

Occurrences: 10

Context: ...             output_attentions,         )         attention_output = self.output(self_outputs[0][0], hidden_states) ...

[View in documentation](modeling_lilt.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.Softmax(dim=-1)(attention_scores)          #...

[View in documentation](modeling_lilt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...      )          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.channel_shrink_ratio = config.chan...

[View in documentation](modeling_lilt.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ....transpose_for_scores(mixed_query_layer)          attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_lilt.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...rt apply_chunking_to_forward from ...utils import auto_docstring, logging from .configuration_lilt import LiltConf...

[View in documentation](modeling_lilt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: LiltConfig     base_model_prefix = "lilt"     supports_gradient_checkpointing = Tr...

[View in documentation](modeling_lilt.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ... r"""         bbox (`torch.LongTensor` of shape `(batch_size, sequence_length, 4)`, *optional*):             B...

[View in documentation](modeling_lilt.py_docs.md)

### `box_linear_embeddings`

Occurrences: 2

Context: ...ding_idx=self.padding_idx,         )         self.box_linear_embeddings = nn.Linear(             in_features=config.hidde...

[View in documentation](modeling_lilt.py_docs.md)

### `box_position_embeddings`

Occurrences: 4

Context: ...lf.padding_idx = config.pad_token_id         self.box_position_embeddings = nn.Embedding(             config.max_position_e...

[View in documentation](modeling_lilt.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 2

Context: ...lf.embeddings, "token_type_ids"):                 buffered_token_type_ids = self.embeddings.token_type_ids[:, :seq_length] ...

[View in documentation](modeling_lilt.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 2

Context: ...gs.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(batch_size, seq_...

[View in documentation](modeling_lilt.py_docs.md)

### `channel_shrink_ratio`

Occurrences: 19

Context: ...eddings,             config.hidden_size // config.channel_shrink_ratio,             padding_idx=self.padding_idx,       ...

[View in documentation](modeling_lilt.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 4

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_lilt.py_docs.md)

### `classifier_dropout`

Occurrences: 8

Context: ...iltModel(config, add_pooling_layer=False)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_lilt.py_docs.md)

### `configuration_lilt`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_lilt import LiltConfig   logger = logging.get_logger(_...

[View in documentation](modeling_lilt.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_lilt.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...emain padded.                 position_ids = self.create_position_ids_from_input_ids(input_ids, self.padding_idx).to(                 ...

[View in documentation](modeling_lilt.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds)          if input_ids is not None:...

[View in documentation](modeling_lilt.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     LiLT Model transformer with a sequence cl...

[View in documentation](modeling_lilt.py_docs.md)

### `datasets`

Occurrences: 4

Context: ... import AutoTokenizer, AutoModel         >>> from datasets import load_dataset          >>> tokenizer = Auto...

[View in documentation](modeling_lilt.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ention_mask(attention_mask, input_shape)          embedding_output, position_ids = self.embeddings(             inpu...

[View in documentation](modeling_lilt.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_lilt.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...gs(bbox=bbox, position_ids=position_ids)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_lilt.py_docs.md)

### `end_logits`

Occurrences: 8

Context: ...s.argmax()         >>> answer_end_index = outputs.end_logits.argmax()          >>> predict_answer_tokens = enc...

[View in documentation](modeling_lilt.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_lilt.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_lilt.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_lilt.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...       symbols are ignored. This is modified from fairseq's `utils.make_positions`.             x: torch.Te...

[View in documentation](modeling_lilt.py_docs.md)

### `feed_forward_chunk`

Occurrences: 3

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_lilt.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_lilt.py_docs.md)

### `forward`

Occurrences: 17

Context: ..., padding_idx=self.padding_idx         )      def forward(         self,         input_ids=None,         to...

[View in documentation](modeling_lilt.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...ad_dataset          >>> tokenizer = AutoTokenizer.from_pretrained("SCUT-DLVCLab/lilt-roberta-en-base")         >>> ...

[View in documentation](modeling_lilt.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_lilt.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          embedding_o...

[View in documentation](modeling_lilt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_lilt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_lilt import LiltConfig   logger = logging.get_logger(__name__)   class LiltTextEmbeddings(nn.Module): ...

[View in documentation](modeling_lilt.py_docs.md)

### `h_position_embeddings`

Occurrences: 4

Context: ...embeddings, config.hidden_size // 6)         self.h_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_lilt.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_lilt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_lilt.py_docs.md)

### `hidden_size`

Occurrences: 44

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_lilt.py_docs.md)

### `hidden_states`

Occurrences: 49

Context: ... 2, 1, 3)      def forward(         self,         hidden_states,         layout_inputs,         attention_mask=No...

[View in documentation](modeling_lilt.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_lilt.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_lilt.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...lf.box_linear_embeddings = nn.Linear(             in_features=config.hidden_size, out_features=config.hidden_si...

[View in documentation](modeling_lilt.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask)) * mas...

[View in documentation](modeling_lilt.py_docs.md)

### `input_ids`

Occurrences: 27

Context: ...        )      def forward(         self,         input_ids=None,         token_type_ids=None,         positi...

[View in documentation](modeling_lilt.py_docs.md)

### `input_shape`

Occurrences: 12

Context: ...s)          if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_lilt.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_lilt.py_docs.md)

### `inputs_embeds`

Occurrences: 28

Context: ...type_ids=None,         position_ids=None,         inputs_embeds=None,     ):         if position_ids is None:    ...

[View in documentation](modeling_lilt.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_lilt.py_docs.md)

### `intermediate_output`

Occurrences: 4

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_lilt.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_lilt.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ..._query_layer = self.query(hidden_states)          key_layer = self.transpose_for_scores(self.key(hidden_state...

[View in documentation](modeling_lilt.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...    )         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_lilt.py_docs.md)

### `last_hidden_states`

Occurrences: 1

Context: ...      >>> outputs = model(**encoding)         >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_lilt.py_docs.md)

### `layer_idx`

Occurrences: 9

Context: ...ention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_lilt.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_lilt.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_lilt.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_lilt.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_attention_output`

Occurrences: 4

Context: ...output(self_outputs[0][0], hidden_states)         layout_attention_output = self.layout_output(self_outputs[0][1], layout_i...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_attention_probs`

Occurrences: 4

Context: ...ze the attention scores to probabilities.         layout_attention_probs = nn.Softmax(dim=-1)(layout_attention_scores)    ...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_attention_scores`

Occurrences: 6

Context: ...query_layer, key_layer.transpose(-1, -2))         layout_attention_scores = torch.matmul(layout_query_layer, layout_key_lay...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_context_layer`

Occurrences: 8

Context: ...s = self.dropout(layout_attention_probs)          layout_context_layer = torch.matmul(layout_attention_probs, layout_val...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_embedding_output`

Occurrences: 2

Context: ...  inputs_embeds=inputs_embeds,         )          layout_embedding_output = self.layout_embeddings(bbox=bbox, position_ids=...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_embeddings`

Occurrences: 2

Context: ...eddings = LiltTextEmbeddings(config)         self.layout_embeddings = LiltLayoutEmbeddings(config)         self.encod...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.layout_feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_inputs`

Occurrences: 12

Context: ...ard(         self,         hidden_states,         layout_inputs,         attention_mask=None,         output_atte...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_intermediate`

Occurrences: 2

Context: ..._size // config.channel_shrink_ratio         self.layout_intermediate = LiltIntermediate(config)         self.layout_ou...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_key`

Occurrences: 2

Context: ...onfig.channel_shrink_ratio         )         self.layout_key = nn.Linear(             config.hidden_size // co...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_key_layer`

Occurrences: 2

Context: ...out_inputs), r=self.channel_shrink_ratio)         layout_key_layer = self.transpose_for_scores(self.layout_key(layou...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_layer_output`

Occurrences: 2

Context: ...f.seq_len_dim, attention_output         )         layout_layer_output = apply_chunking_to_forward(             self.lay...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_output`

Occurrences: 4

Context: ..._size // config.channel_shrink_ratio         self.layout_output = LiltSelfOutput(config)         config.hidden_si...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_query`

Occurrences: 2

Context: ...ig.hidden_size, self.all_head_size)          self.layout_query = nn.Linear(             config.hidden_size // co...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_query_layer`

Occurrences: 2

Context: ...out_inputs), r=self.channel_shrink_ratio)         layout_query_layer = self.transpose_for_scores(self.layout_query(lay...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_value`

Occurrences: 2

Context: ...onfig.channel_shrink_ratio         )         self.layout_value = nn.Linear(             config.hidden_size // co...

[View in documentation](modeling_lilt.py_docs.md)

### `layout_value_layer`

Occurrences: 2

Context: ...,         output_attentions=False,     ):         layout_value_layer = self.transpose_for_scores(self.layout_value(lay...

[View in documentation](modeling_lilt.py_docs.md)

### `left_position`

Occurrences: 1

Context: ...e 6 different layout embeddings,         # namely left_position, upper_position, right_position, lower_position, ...

[View in documentation](modeling_lilt.py_docs.md)

### `left_position_embeddings`

Occurrences: 2

Context: ...one, position_ids=None):         try:             left_position_embeddings = self.x_position_embeddings(bbox[:, :, 0])      ...

[View in documentation](modeling_lilt.py_docs.md)

### `load_dataset`

Occurrences: 8

Context: ...nizer, AutoModel         >>> from datasets import load_dataset          >>> tokenizer = AutoTokenizer.from_pretr...

[View in documentation](modeling_lilt.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_lilt.py_docs.md)

### `lower_position`

Occurrences: 1

Context: ...ly left_position, upper_position, right_position, lower_position, height, width         self.x_position_embeddings...

[View in documentation](modeling_lilt.py_docs.md)

### `lower_position_embeddings`

Occurrences: 2

Context: ....x_position_embeddings(bbox[:, :, 2])             lower_position_embeddings = self.y_position_embeddings(bbox[:, :, 3])      ...

[View in documentation](modeling_lilt.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.             x: torch.Tensor x:         Returns:...

[View in documentation](modeling_lilt.py_docs.md)

### `math`

Occurrences: 3

Context: ...er the License. """PyTorch LiLT model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_lilt.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_lilt.py_docs.md)

### `mixed_query_layer`

Occurrences: 2

Context: ...ut_inputs), r=self.channel_shrink_ratio)          mixed_query_layer = self.query(hidden_states)          key_layer = ...

[View in documentation](modeling_lilt.py_docs.md)

### `modeling_bert`

Occurrences: 5

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class LiltSelfOutput(nn.Module):  ...

[View in documentation](modeling_lilt.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...SELoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_lilt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_lilt.py_docs.md)

### `modeling_roberta`

Occurrences: 4

Context: ...l):     # Copied from transformers.models.roberta.modeling_roberta.RobertaForSequenceClassification.__init__ with Ro...

[View in documentation](modeling_lilt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_lilt.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_lilt.py_docs.md)

### `new_context_layer_shape`

Occurrences: 4

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = layout_context_layer.size()[:-2] + (self.all_he...

[View in documentation](modeling_lilt.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...  def transpose_for_scores(self, x, r=1):         new_x_shape = x.size()[:-1] + (self.num_attention_heads, self...

[View in documentation](modeling_lilt.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_lilt.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...duleList([LiltLayer(config) for _ in range(config.num_hidden_layers)])      def forward(         self,         hidden...

[View in documentation](modeling_lilt.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_lilt.py_docs.md)

### `ori_hidden_size`

Occurrences: 4

Context: ...    self.output = LiltSelfOutput(config)          ori_hidden_size = config.hidden_size         config.hidden_size =...

[View in documentation](modeling_lilt.py_docs.md)

### `ori_intermediate_size`

Occurrences: 2

Context: ...     ori_hidden_size = config.hidden_size         ori_intermediate_size = config.intermediate_size         config.hidden_...

[View in documentation](modeling_lilt.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...near(             in_features=config.hidden_size, out_features=config.hidden_size // config.channel_shrink_ratio...

[View in documentation](modeling_lilt.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...out = nn.Dropout(classifier_dropout)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_lilt.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ...yout_inputs,         attention_mask=None,         output_attentions=False,     ):         layout_value_layer = self.t...

[View in documentation](modeling_lilt.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_lilt.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_lilt.py_docs.md)

### `padding_idx`

Occurrences: 14

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_lilt.py_docs.md)

### `pooled_output`

Occurrences: 7

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_lilt.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_lilt.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_lilt.py_docs.md)

### `position_ids`

Occurrences: 28

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_lilt.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_lilt.py_docs.md)

### `predict_answer_tokens`

Occurrences: 2

Context: ..._index = outputs.end_logits.argmax()          >>> predict_answer_tokens = encoding.input_ids[0, answer_start_index : answ...

[View in documentation](modeling_lilt.py_docs.md)

### `predicted_answer`

Occurrences: 1

Context: ...r_start_index : answer_end_index + 1]         >>> predicted_answer = tokenizer.decode(predict_answer_tokens)        ...

[View in documentation](modeling_lilt.py_docs.md)

### `predicted_class`

Occurrences: 1

Context: ...dx = outputs.logits.argmax(-1).item()         >>> predicted_class = model.config.id2label[predicted_class_idx]     ...

[View in documentation](modeling_lilt.py_docs.md)

### `predicted_class_idx`

Occurrences: 2

Context: ...      >>> outputs = model(**encoding)         >>> predicted_class_idx = outputs.logits.argmax(-1).item()         >>> pr...

[View in documentation](modeling_lilt.py_docs.md)

### `predicted_class_indices`

Occurrences: 1

Context: ...      >>> outputs = model(**encoding)         >>> predicted_class_indices = outputs.logits.argmax(-1)         ```"""       ...

[View in documentation](modeling_lilt.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_lilt.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_lilt.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_lilt.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...ose_for_scores(self.value(hidden_states))         query_layer = self.transpose_for_scores(mixed_query_layer)   ...

[View in documentation](modeling_lilt.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_lilt.py_docs.md)

### `return_dict`

Occurrences: 30

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple[torc...

[View in documentation](modeling_lilt.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...     >>> encoding = tokenizer(words, boxes=boxes, return_tensors="pt")          >>> outputs = model(**encoding)   ...

[View in documentation](modeling_lilt.py_docs.md)

### `right_position`

Occurrences: 1

Context: ...,         # namely left_position, upper_position, right_position, lower_position, height, width         self.x_pos...

[View in documentation](modeling_lilt.py_docs.md)

### `right_position_embeddings`

Occurrences: 2

Context: ....y_position_embeddings(bbox[:, :, 1])             right_position_embeddings = self.x_position_embeddings(bbox[:, :, 2])      ...

[View in documentation](modeling_lilt.py_docs.md)

### `self_attention_outputs`

Occurrences: 4

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_lilt.py_docs.md)

### `self_outputs`

Occurrences: 4

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_lilt.py_docs.md)

### `seq_len_dim`

Occurrences: 3

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = LiltAttention(config...

[View in documentation](modeling_lilt.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...input_ids or inputs_embeds")          batch_size, seq_length = input_shape         device = input_ids.device i...

[View in documentation](modeling_lilt.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_lilt.py_docs.md)

### `sequence_output`

Occurrences: 12

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_lilt.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_lilt.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_lilt.py_docs.md)

### `spatial_position_embeddings`

Occurrences: 10

Context: ...mbeddings(bbox[:, :, 2] - bbox[:, :, 0])          spatial_position_embeddings = torch.cat(             [                 left_p...

[View in documentation](modeling_lilt.py_docs.md)

### `start_logits`

Occurrences: 9

Context: ...coding)          >>> answer_start_index = outputs.start_logits.argmax()         >>> answer_end_index = outputs.e...

[View in documentation](modeling_lilt.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_lilt.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_lilt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ig: LiltConfig     base_model_prefix = "lilt"     supports_gradient_checkpointing = True     _no_split_modules = []   @auto_docstri...

[View in documentation](modeling_lilt.py_docs.md)

### `tmp_attention_scores`

Occurrences: 3

Context: ...yer, layout_key_layer.transpose(-1, -2))          tmp_attention_scores = attention_scores / math.sqrt(self.attention_hea...

[View in documentation](modeling_lilt.py_docs.md)

### `tmp_layout_attention_scores`

Occurrences: 3

Context: ...res / math.sqrt(self.attention_head_size)         tmp_layout_attention_scores = layout_attention_scores / math.sqrt(           ...

[View in documentation](modeling_lilt.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_lilt.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_lilt.py_docs.md)

### `token_type_ids`

Occurrences: 21

Context: ...rd(         self,         input_ids=None,         token_type_ids=None,         position_ids=None,         inputs_e...

[View in documentation](modeling_lilt.py_docs.md)

### `torch`

Occurrences: 87

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_lilt.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_lilt.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_lilt.py_docs.md)

### `transformers`

Occurrences: 13

Context: ...        )          return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class Li...

[View in documentation](modeling_lilt.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class LiltIntermediate(nn.Module):     def __init...

[View in documentation](modeling_lilt.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLayer.feed_forward_chunk`

Occurrences: 1

Context: ...utputs          return outputs      # Copied from transformers.models.bert.modeling_bert.BertLayer.feed_forward_chunk     def feed_forward_chunk(self, attention_output...

[View in documentation](modeling_lilt.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput class LiltOutput(nn.Module):     def __init__(sel...

[View in documentation](modeling_lilt.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...ns=all_self_attentions,         )   # Copied from transformers.models.bert.modeling_bert.BertPooler class LiltPooler(nn.Module):     def __init__(sel...

[View in documentation](modeling_lilt.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...        )          return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class LiltSelfOutput(nn.Module):     def __init__...

[View in documentation](modeling_lilt.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaClassificationHead`

Occurrences: 1

Context: ...ons=outputs.attentions,         )   # Copied from transformers.models.roberta.modeling_roberta.RobertaClassificationHead with Roberta->Lilt class LiltClassificationHead(n...

[View in documentation](modeling_lilt.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForQuestionAnswering.__init__`

Occurrences: 1

Context: ...Answering(LiltPreTrainedModel):     # Copied from transformers.models.roberta.modeling_roberta.RobertaForQuestionAnswering.__init__ with Roberta->Lilt, roberta->lilt     def __init_...

[View in documentation](modeling_lilt.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForSequenceClassification.__init__`

Occurrences: 1

Context: ...ification(LiltPreTrainedModel):     # Copied from transformers.models.roberta.modeling_roberta.RobertaForSequenceClassification.__init__ with Roberta->Lilt, roberta->lilt     def __init_...

[View in documentation](modeling_lilt.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaForTokenClassification.__init__`

Occurrences: 1

Context: ...ification(LiltPreTrainedModel):     # Copied from transformers.models.roberta.modeling_roberta.RobertaForTokenClassification.__init__ with Roberta->Lilt, roberta->lilt     def __init_...

[View in documentation](modeling_lilt.py_docs.md)

### `transpose_for_scores`

Occurrences: 7

Context: ...ratio         self.layer_idx = layer_idx      def transpose_for_scores(self, x, r=1):         new_x_shape = x.size()[:-1...

[View in documentation](modeling_lilt.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask)) * mask         return incremental_indices....

[View in documentation](modeling_lilt.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_lilt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """PyTorch LiLT model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_lilt.py_docs.md)

### `upper_position`

Occurrences: 1

Context: ...ayout embeddings,         # namely left_position, upper_position, right_position, lower_position, height, width   ...

[View in documentation](modeling_lilt.py_docs.md)

### `upper_position_embeddings`

Occurrences: 2

Context: ....x_position_embeddings(bbox[:, :, 0])             upper_position_embeddings = self.y_position_embeddings(bbox[:, :, 1])      ...

[View in documentation](modeling_lilt.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_lilt.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...spose_for_scores(self.key(hidden_states))         value_layer = self.transpose_for_scores(self.value(hidden_sta...

[View in documentation](modeling_lilt.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_lilt.py_docs.md)

### `w_position_embeddings`

Occurrences: 4

Context: ...embeddings, config.hidden_size // 6)         self.w_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_lilt.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_lilt.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_lilt.py_docs.md)

### `x_position_embeddings`

Occurrences: 3

Context: ...ition, lower_position, height, width         self.x_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_lilt.py_docs.md)

### `y_position_embeddings`

Occurrences: 3

Context: ...embeddings, config.hidden_size // 6)         self.y_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_lilt.py_docs.md)

