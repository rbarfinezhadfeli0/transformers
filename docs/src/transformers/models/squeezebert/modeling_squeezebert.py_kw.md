# Keywords: modeling_squeezebert.py

**File**: `src/transformers/models/squeezebert/modeling_squeezebert.py`
**Keywords extracted**: 174

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_squeezebert.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_squeezebert.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...port ACT2FN from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutp...

[View in documentation](modeling_squeezebert.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_squeezebert.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in BertModel forward() function)         attention_score = att...

[View in documentation](modeling_squeezebert.py_docs.md)

### `BertModule`

Occurrences: 1

Context: ...- groups = number of groups for all layers in the BertModule. (eventually we could change the interface to    ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `ConvActivation`

Occurrences: 3

Context: ...   x = self.layernorm(x)         return x   class ConvActivation(nn.Module):     """     ConvActivation: Conv, Act...

[View in documentation](modeling_squeezebert.py_docs.md)

### `ConvDropoutLayerNorm`

Occurrences: 4

Context: ...elf, x)         return x.permute(0, 2, 1)   class ConvDropoutLayerNorm(nn.Module):     """     ConvDropoutLayerNorm: Con...

[View in documentation](modeling_squeezebert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_squeezebert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2020 The SqueezeBert authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_squeezebert.py_docs.md)

### `LayerNorm`

Occurrences: 11

Context: ..._vocab_size, config.embedding_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_squeezebert.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...kedLMOutput]:         r"""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_squeezebert.py_docs.md)

### `MatMulWrapper`

Occurrences: 3

Context: ...out(embeddings)         return embeddings   class MatMulWrapper(nn.Module):     """     Wrapper for torch.matmul(...

[View in documentation](modeling_squeezebert.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...eBertModule."         )          self.layers = nn.ModuleList(SqueezeBertModule(config) for _ in range(config.n...

[View in documentation](modeling_squeezebert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...seModelOutputWithPooling,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_squeezebert.py_docs.md)

### `Optional`

Occurrences: 55

Context: ...ezeBert model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_squeezebert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (     auto_docstring,     lo...

[View in documentation](modeling_squeezebert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_squeezebert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SqueezeBert model."""  import math from typing im...

[View in documentation](modeling_squeezebert.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBert`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2020 The SqueezeBert authors and The HuggingFace Inc. team. # # Licens...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertConfig`

Occurrences: 2

Context: ...logging, ) from .configuration_squeezebert import SqueezeBertConfig   logger = logging.get_logger(__name__)   class S...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class SqueezeBertEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertEncoder`

Occurrences: 2

Context: ...ntion_score"]          return output_dict   class SqueezeBertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertForMaskedLM`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class SqueezeBertForMaskedLM(SqueezeBertPreTrainedModel):     _tied_weights_ke...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class SqueezeBertForMultipleChoice(SqueezeBertPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class SqueezeBertForQuestionAnswering(SqueezeBertPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class SqueezeBertForSequenceClassification(SqueezeBertPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class SqueezeBertForTokenClassification(SqueezeBertPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertLMPredictionHead`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class SqueezeBertLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertLayerNorm`

Occurrences: 2

Context: ..."         return torch.matmul(mat1, mat2)   class SqueezeBertLayerNorm(nn.LayerNorm):     """     This is a nn.LayerNorm...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertModel`

Occurrences: 7

Context: ... init.zeros_(module.bias)   @auto_docstring class SqueezeBertModel(SqueezeBertPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertModule`

Occurrences: 4

Context: ...] = attention_score         return result   class SqueezeBertModule(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertOnlyMLMHead`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class SqueezeBertOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertPooler`

Occurrences: 2

Context: ...ates, attentions=all_attentions         )   class SqueezeBertPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertPreTrainedModel`

Occurrences: 8

Context: ... return prediction_scores   @auto_docstring class SqueezeBertPreTrainedModel(PreTrainedModel):     config: SqueezeBertConfig  ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertPredictionHeadTransform`

Occurrences: 2

Context: ...oled_output)         return pooled_output   class SqueezeBertPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `SqueezeBertSelfAttention`

Occurrences: 2

Context: ...conv1d(x)         return self.act(output)   class SqueezeBertSelfAttention(nn.Module):     def __init__(self, config, cin, q...

[View in documentation](modeling_squeezebert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...onfig.num_attention_heads != 0:             raise ValueError(                 f"cin ({cin}) is not a multiple ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `__init__`

Occurrences: 36

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...fix = "transformer"      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_squeezebert.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `all_head_size`

Occurrences: 2

Context: ...nt(cin / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_squeezebert.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ..._states = hidden_states.permute(0, 2, 1)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_squeezebert.py_docs.md)

### `attention_head_size`

Occurrences: 5

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(cin / config.num_attention_heads)         s...

[View in documentation](modeling_squeezebert.py_docs.md)

### `attention_mask`

Occurrences: 32

Context: ...   return x      def forward(self, hidden_states, attention_mask, output_attentions):         """         expects ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...tates, attention_mask, output_attentions)         attention_output = att["context_layer"]          post_attention_ou...

[View in documentation](modeling_squeezebert.py_docs.md)

### `attention_probs`

Occurrences: 4

Context: ...ze the attention scores to probabilities.         attention_probs = self.softmax(attention_score)          # This i...

[View in documentation](modeling_squeezebert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...groups)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.softmax = nn.Softmax(dim=-1)       ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `attention_score`

Occurrences: 11

Context: ...nd "key" to get the raw attention scores.         attention_score = self.matmul_qk(query_layer, key_layer)         ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...import PreTrainedModel from ...utils import (     auto_docstring,     logging, ) from .configuration_squeezebert i...

[View in documentation](modeling_squeezebert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: SqueezeBertConfig     base_model_prefix = "transformer"      @torch.no_grad()     def _in...

[View in documentation](modeling_squeezebert.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...alse,         return_dict=True,     ):         # [batch_size, sequence_length, hidden_size] --> [batch_size, h...

[View in documentation](modeling_squeezebert.py_docs.md)

### `configuration_squeezebert`

Occurrences: 1

Context: ...import (     auto_docstring,     logging, ) from .configuration_squeezebert import SqueezeBertConfig   logger = logging.get_l...

[View in documentation](modeling_squeezebert.py_docs.md)

### `context_layer`

Occurrences: 6

Context: ...on_probs = self.dropout(attention_probs)          context_layer = self.matmul_qkv(attention_probs, value_layer)  ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     SqueezeBERT Model transformer with a sequ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `dropout_prob`

Occurrences: 4

Context: ...   """      def __init__(self, cin, cout, groups, dropout_prob):         super().__init__()          self.conv1d...

[View in documentation](modeling_squeezebert.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ention_mask(attention_mask, input_shape)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_squeezebert.py_docs.md)

### `embedding_size`

Occurrences: 5

Context: ...beddings = nn.Embedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_squeezebert.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...ds, inputs_embeds=inputs_embeds         )         encoder_outputs = self.encoder(             hidden_states=embeddi...

[View in documentation](modeling_squeezebert.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_squeezebert.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ..._shape, dtype=torch.long, device=device)          extended_attention_mask = self.get_extended_attention_mask(attention_mask...

[View in documentation](modeling_squeezebert.py_docs.md)

### `feature_map`

Occurrences: 2

Context: ..., post_attention_output)          output_dict = {"feature_map": layer_output}         if output_attentions:    ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_squeezebert.py_docs.md)

### `forward`

Occurrences: 21

Context: ...and((1, -1)), persistent=False         )      def forward(self, input_ids=None, token_type_ids=None, positi...

[View in documentation](modeling_squeezebert.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...e=device)          extended_attention_mask = self.get_extended_attention_mask(attention_mask, input_shape)          embedding_o...

[View in documentation](modeling_squeezebert.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_squeezebert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ebert import SqueezeBertConfig   logger = logging.get_logger(__name__)   class SqueezeBertEmbeddings(nn.Module...

[View in documentation](modeling_squeezebert.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_squeezebert.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...c2, groups=config.intermediate_groups, act=config.hidden_act)         self.output = ConvDropoutLayerNorm(     ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_squeezebert.py_docs.md)

### `hidden_size`

Occurrences: 24

Context: ...ze)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `hidden_states`

Occurrences: 55

Context: ...= nn.Dropout(dropout_prob)      def forward(self, hidden_states, input_tensor):         x = self.conv1d(hidden_st...

[View in documentation](modeling_squeezebert.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_squeezebert.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_squeezebert.py_docs.md)

### `in_channels`

Occurrences: 5

Context: ...per().__init__()          self.conv1d = nn.Conv1d(in_channels=cin, out_channels=cout, kernel_size=1, groups=gro...

[View in documentation](modeling_squeezebert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_squeezebert.py_docs.md)

### `input_ids`

Occurrences: 36

Context: ...persistent=False         )      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, inp...

[View in documentation](modeling_squeezebert.py_docs.md)

### `input_shape`

Occurrences: 9

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_squeezebert.py_docs.md)

### `input_tensor`

Occurrences: 2

Context: ...opout_prob)      def forward(self, hidden_states, input_tensor):         x = self.conv1d(hidden_states)         ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `inputs_embeds`

Occurrences: 36

Context: ...ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `intermediate_groups`

Occurrences: 1

Context: ...e = ConvActivation(cin=c1, cout=c2, groups=config.intermediate_groups, act=config.hidden_act)         self.output = Con...

[View in documentation](modeling_squeezebert.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ttention(attention_output, hidden_states)         intermediate_output = self.intermediate(post_attention_output)       ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...= output chans for           the module         - intermediate_size = output chans for intermediate layer         - g...

[View in documentation](modeling_squeezebert.py_docs.md)

### `k_groups`

Occurrences: 4

Context: ...:     def __init__(self, config, cin, q_groups=1, k_groups=1, v_groups=1):         """         config = used...

[View in documentation](modeling_squeezebert.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...d = nn.Conv1d(in_channels=cin, out_channels=cout, kernel_size=1, groups=groups)         self.layernorm = Squeez...

[View in documentation](modeling_squeezebert.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...f.transpose_for_scores(mixed_query_layer)         key_layer = self.transpose_key_for_scores(mixed_key_layer) ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=all_hidden_states, a...

[View in documentation](modeling_squeezebert.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_squeezebert.py_docs.md)

### `layer_output`

Occurrences: 5

Context: ... self.intermediate(post_attention_output)         layer_output = self.output(intermediate_output, post_attention...

[View in documentation](modeling_squeezebert.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_squeezebert.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...ction_scores = self.cls(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `math`

Occurrences: 2

Context: ...License. """PyTorch SqueezeBert model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `matmul_qk`

Occurrences: 2

Context: ...  self.softmax = nn.Softmax(dim=-1)          self.matmul_qk = MatMulWrapper()         self.matmul_qkv = MatMu...

[View in documentation](modeling_squeezebert.py_docs.md)

### `matmul_qkv`

Occurrences: 2

Context: ...    self.matmul_qk = MatMulWrapper()         self.matmul_qkv = MatMulWrapper()      def transpose_for_scores(s...

[View in documentation](modeling_squeezebert.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.embedding_size)         self.token_type_e...

[View in documentation](modeling_squeezebert.py_docs.md)

### `mixed_key_layer`

Occurrences: 2

Context: ...d_query_layer = self.query(hidden_states)         mixed_key_layer = self.key(hidden_states)         mixed_value_lay...

[View in documentation](modeling_squeezebert.py_docs.md)

### `mixed_query_layer`

Occurrences: 2

Context: ...es not need to be transposed.         """         mixed_query_layer = self.query(hidden_states)         mixed_key_lay...

[View in documentation](modeling_squeezebert.py_docs.md)

### `mixed_value_layer`

Occurrences: 2

Context: ...mixed_key_layer = self.key(hidden_states)         mixed_value_layer = self.value(hidden_states)          query_layer ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_squeezebert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_squeezebert.py_docs.md)

### `new_embeddings`

Occurrences: 5

Context: ...rd_embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings.word_embeddings = new_e...

[View in documentation](modeling_squeezebert.py_docs.md)

### `new_x_shape`

Occurrences: 6

Context: ...and C2 is one head's contents         """         new_x_shape = (x.size()[0], self.num_attention_heads, self.at...

[View in documentation](modeling_squeezebert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    base_model_prefix = "transformer"      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_squeezebert.py_docs.md)

### `normalized_shape`

Occurrences: 1

Context: ..., eps=1e-12):         nn.LayerNorm.__init__(self, normalized_shape=hidden_size, eps=eps)  # instantiates self.{weigh...

[View in documentation](modeling_squeezebert.py_docs.md)

### `num_attention_heads`

Occurrences: 8

Context: ...       super().__init__()         if cin % config.num_attention_heads != 0:             raise ValueError(              ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_squeezebert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...t(SqueezeBertModule(config) for _ in range(config.num_hidden_layers))      def forward(         self,         hidden_...

[View in documentation](modeling_squeezebert.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `out_channels`

Occurrences: 5

Context: ...         self.conv1d = nn.Conv1d(in_channels=cin, out_channels=cout, kernel_size=1, groups=groups)         self....

[View in documentation](modeling_squeezebert.py_docs.md)

### `output_attentions`

Occurrences: 31

Context: ... def forward(self, hidden_states, attention_mask, output_attentions):         """         expects hidden_states in [N...

[View in documentation](modeling_squeezebert.py_docs.md)

### `output_dict`

Occurrences: 3

Context: ...ermediate_output, post_attention_output)          output_dict = {"feature_map": layer_output}         if output...

[View in documentation](modeling_squeezebert.py_docs.md)

### `output_groups`

Occurrences: 1

Context: ...rNorm(             cin=c2, cout=c3, groups=config.output_groups, dropout_prob=config.hidden_dropout_prob         ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         #...

[View in documentation](modeling_squeezebert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...b_size, config.embedding_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_squeezebert.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...bedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_squeezebert.py_docs.md)

### `pooled_output`

Occurrences: 15

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_squeezebert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_squeezebert.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_squeezebert.py_docs.md)

### `position_ids`

Occurrences: 31

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_squeezebert.py_docs.md)

### `post_attention`

Occurrences: 2

Context: ..., v_groups=config.v_groups         )         self.post_attention = ConvDropoutLayerNorm(             cin=c0, cout=...

[View in documentation](modeling_squeezebert.py_docs.md)

### `post_attention_groups`

Occurrences: 1

Context: ...rNorm(             cin=c0, cout=c1, groups=config.post_attention_groups, dropout_prob=config.hidden_dropout_prob         ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `post_attention_output`

Occurrences: 3

Context: ... attention_output = att["context_layer"]          post_attention_output = self.post_attention(attention_output, hidden_st...

[View in documentation](modeling_squeezebert.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_squeezebert.py_docs.md)

### `prediction_scores`

Occurrences: 6

Context: ...      def forward(self, sequence_output):         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_squeezebert.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_squeezebert.py_docs.md)

### `q_groups`

Occurrences: 4

Context: ...n(nn.Module):     def __init__(self, config, cin, q_groups=1, k_groups=1, v_groups=1):         """         c...

[View in documentation](modeling_squeezebert.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...ansformer = SqueezeBertModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_squeezebert.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._value_layer = self.value(hidden_states)          query_layer = self.transpose_for_scores(mixed_query_layer)   ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_squeezebert.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_squeezebert.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...ables so that the bias is correctly resized with `resize_token_embeddings`      def forward(self, hidden_states):         h...

[View in documentation](modeling_squeezebert.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         # [batch_size, sequence_leng...

[View in documentation](modeling_squeezebert.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_squeezebert.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...  return_dict=True,     ):         # [batch_size, sequence_length, hidden_size] --> [batch_size, hidden_size, seque...

[View in documentation](modeling_squeezebert.py_docs.md)

### `sequence_output`

Occurrences: 14

Context: ...rtLMPredictionHead(config)      def forward(self, sequence_output):         prediction_scores = self.predictions(se...

[View in documentation](modeling_squeezebert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings.wo...

[View in documentation](modeling_squeezebert.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_squeezebert.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_squeezebert.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_squeezebert.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_squeezebert.py_docs.md)

### `that`

Occurrences: 3

Context: ...his makes flop-counting easier to implement. Note that if you directly call     torch.matmul() in your c...

[View in documentation](modeling_squeezebert.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...n_embeddings, config.embedding_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.emb...

[View in documentation](modeling_squeezebert.py_docs.md)

### `token_type_ids`

Occurrences: 29

Context: ...         )      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):    ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `torch`

Occurrences: 61

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_squeezebert.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_squeezebert.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_squeezebert.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `transpose_for_scores`

Occurrences: 3

Context: ...       self.matmul_qkv = MatMulWrapper()      def transpose_for_scores(self, x):         """         - input: [N, C, W] ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `transpose_key_for_scores`

Occurrences: 2

Context: ... 2)  # [N, C1, C2, W] --> [N, C1, W, C2]      def transpose_key_for_scores(self, x):         """         - input: [N, C, W] ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `transpose_output`

Occurrences: 2

Context: ...  # no `permute` needed         return x      def transpose_output(self, x):         """         - input: [N, C1, W,...

[View in documentation](modeling_squeezebert.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.embedding_size)          self.LayerNorm =...

[View in documentation](modeling_squeezebert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...""PyTorch SqueezeBert model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_squeezebert.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_squeezebert.py_docs.md)

### `v_groups`

Occurrences: 4

Context: ...init__(self, config, cin, q_groups=1, k_groups=1, v_groups=1):         """         config = used for some th...

[View in documentation](modeling_squeezebert.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...transpose_key_for_scores(mixed_key_layer)         value_layer = self.transpose_for_scores(mixed_value_layer)   ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_to...

[View in documentation](modeling_squeezebert.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_squeezebert.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_squeezebert.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.embeddin...

[View in documentation](modeling_squeezebert.py_docs.md)

