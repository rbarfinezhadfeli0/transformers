# Keywords: modeling_lxmert.py

**File**: `src/transformers/models/lxmert/modeling_lxmert.py`
**Keywords extracted**: 252

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN, gelu from ...modeling_utils import PreTrainedMod...

[View in documentation](modeling_lxmert.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in BertModel forward() function)         if attention_mask is ...

[View in documentation](modeling_lxmert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss, SmoothL1Loss  from ... import initialization as ...

[View in documentation](modeling_lxmert.py_docs.md)

### `FloatTensor`

Occurrences: 94

Context: ...odelOutput):     r"""     language_output (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_lxmert.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...ls`"                 " instead.",                 FutureWarning,             )             labels = kwargs.pop("m...

[View in documentation](modeling_lxmert.py_docs.md)

### `GeLU`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class GeLU(nn.Module):     def __init__(self):         super...

[View in documentation](modeling_lxmert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...8 # Copyright 2018 Hao Tan, Mohit Bansal, and the HuggingFace team # # Licensed under the Apache License, Versi...

[View in documentation](modeling_lxmert.py_docs.md)

### `LayerNorm`

Occurrences: 15

Context: ... config.hidden_size, padding_idx=0)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=1e-12)    ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         visual_feats: Optional[torch.Flo...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertAttention`

Occurrences: 3

Context: ...out(embeddings)         return embeddings   class LxmertAttention(nn.Module):     def __init__(self, config, ctx_di...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertAttentionOutput`

Occurrences: 3

Context: ...e (context_layer,)         return outputs   class LxmertAttentionOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertConfig`

Occurrences: 2

Context: ...string, logging from .configuration_lxmert import LxmertConfig   logger = logging.get_logger(__name__)   class G...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertCrossAttentionLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class LxmertCrossAttentionLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertEmbeddings`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class LxmertEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertEncoder`

Occurrences: 3

Context: ...elf.dropout(output)         return output   class LxmertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertForPreTraining`

Occurrences: 3

Context: ...string(     custom_intro="""     Output type of [`LxmertForPreTraining`].     """ ) class LxmertForPreTrainingOutput(Mod...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertForPreTrainingOutput`

Occurrences: 3

Context: ...type of [`LxmertForPreTraining`].     """ ) class LxmertForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertForQuestionAnswering`

Occurrences: 3

Context: ...string(     custom_intro="""     Output type of [`LxmertForQuestionAnswering`].     """ ) class LxmertForQuestionAnsweringOutp...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertForQuestionAnsweringOutput`

Occurrences: 3

Context: ...f [`LxmertForQuestionAnswering`].     """ ) class LxmertForQuestionAnsweringOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertIntermediate`

Occurrences: 4

Context: ...attention_output,)         return outputs   class LxmertIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertLMPredictionHead`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class LxmertLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertLayer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class LxmertLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertModel`

Occurrences: 4

Context: ... init.zeros_(module.bias)   @auto_docstring class LxmertModel(LxmertPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertModelOutput`

Occurrences: 3

Context: ...the "relation-ship"     encoder")     """ ) class LxmertModelOutput(ModelOutput):     r"""     language_output (`torc...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertOutput`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class LxmertOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertPooler`

Occurrences: 2

Context: ...if output_attentions else None,         )   class LxmertPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertPreTrainedModel`

Occurrences: 5

Context: ...s, seq_relationship_score   @auto_docstring class LxmertPreTrainedModel(PreTrainedModel):     config: LxmertConfig     ba...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertPreTrainingHeads`

Occurrences: 2

Context: ...key](hidden_states)         return output   class LxmertPreTrainingHeads(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertPredictionHeadTransform`

Occurrences: 3

Context: ...oled_output)         return pooled_output   class LxmertPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertSelfAttentionLayer`

Occurrences: 4

Context: ...attention_output,)         return outputs   class LxmertSelfAttentionLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertVisualAnswerHead`

Occurrences: 3

Context: ... + self.bias         return hidden_states   class LxmertVisualAnswerHead(nn.Module):     def __init__(self, config, num_la...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertVisualFeatureEncoder`

Occurrences: 3

Context: ...se (lang_output, visual_output)         )   class LxmertVisualFeatureEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertVisualObjHead`

Occurrences: 2

Context: ...      return self.logit_fc(hidden_states)   class LxmertVisualObjHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `LxmertXLayer`

Occurrences: 3

Context: ... if we output them         return outputs   class LxmertXLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_lxme...

[View in documentation](modeling_lxmert.py_docs.md)

### `ModuleDict`

Occurrences: 1

Context: ...as for each token.         self.decoder_dict = nn.ModuleDict(             {key: nn.Linear(config.hidden_size, ...

[View in documentation](modeling_lxmert.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...ort loading BERT weights.         self.layer = nn.ModuleList([LxmertLayer(config) for _ in range(self.num_l_la...

[View in documentation](modeling_lxmert.py_docs.md)

### `NoneType`

Occurrences: 1

Context: ...ion answering prediction hidden states. `None`: A NoneType             object if Lxmert does not have the vi...

[View in documentation](modeling_lxmert.py_docs.md)

### `Optional`

Occurrences: 61

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_lxmert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...import ACT2FN, gelu from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_lxmert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch LXMERT model."""  import math import warnings fro...

[View in documentation](modeling_lxmert.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     cross_relationship_score (`torch.FloatTenso...

[View in documentation](modeling_lxmert.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...onfig.num_attention_heads != 0:             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_lxmert.py_docs.md)

### `__init__`

Occurrences: 42

Context: ...logger(__name__)   class GeLU(nn.Module):     def __init__(self):         super().__init__()      def forwar...

[View in documentation](modeling_lxmert.py_docs.md)

### `_get_resized_qa_labels`

Occurrences: 4

Context: ...a_logit_layer()         new_qa_logit_layer = self._get_resized_qa_labels(cur_qa_logit_layer, num_labels)         self._set...

[View in documentation](modeling_lxmert.py_docs.md)

### `_init_weights`

Occurrences: 4

Context: ..._assignment = False      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_lxmert.py_docs.md)

### `_resize_bias`

Occurrences: 2

Context: ...esizing)         self.cls.predictions.bias = self._resize_bias(self.cls.predictions.bias, new_num_tokens)       ...

[View in documentation](modeling_lxmert.py_docs.md)

### `_resize_qa_labels`

Occurrences: 4

Context: ...         return         new_qa_logit_layer = self._resize_qa_labels(num_labels)         self.config.num_qa_labels = n...

[View in documentation](modeling_lxmert.py_docs.md)

### `_set_qa_logit_layer`

Occurrences: 4

Context: ...bels(cur_qa_logit_layer, num_labels)         self._set_qa_logit_layer(new_qa_logit_layer)         return self.get_qa_lo...

[View in documentation](modeling_lxmert.py_docs.md)

### `all_attentions`

Occurrences: 3

Context: ..._hidden_states = lang_encoder_outputs[0]          all_attentions = ()         if output_attentions:             la...

[View in documentation](modeling_lxmert.py_docs.md)

### `answer_head`

Occurrences: 10

Context: ...config)         if self.task_qa:             self.answer_head = LxmertVisualAnswerHead(config, self.num_qa_labe...

[View in documentation](modeling_lxmert.py_docs.md)

### `answer_loss`

Occurrences: 2

Context: ... if ans is not None and self.task_qa:             answer_loss = self.loss_fcts["ce"](answer_score.view(-1, self...

[View in documentation](modeling_lxmert.py_docs.md)

### `answer_score`

Occurrences: 9

Context: ...oled_output)         if self.task_qa:             answer_score = self.answer_head(pooled_output)         else:  ...

[View in documentation](modeling_lxmert.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_lxmert.py_docs.md)

### `attention_mask`

Occurrences: 19

Context: ...b)      def forward(self, hidden_states, context, attention_mask=None, output_attentions=False):         batch_siz...

[View in documentation](modeling_lxmert.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ...:             attention_probs = output[1]         attention_output = self.output(output[0], input_tensor)         ou...

[View in documentation](modeling_lxmert.py_docs.md)

### `attention_probs`

Occurrences: 11

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_lxmert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(self, hidden_states, context, a...

[View in documentation](modeling_lxmert.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_lxmert.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_lxmert import Lxmert...

[View in documentation](modeling_lxmert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: LxmertConfig     base_model_prefix = "lxmert"     input_modalities = ["image", "text...

[View in documentation](modeling_lxmert.py_docs.md)

### `batch_size`

Occurrences: 43

Context: ...  language_output (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_lxmert.py_docs.md)

### `bounding`

Occurrences: 6

Context: ...al features. They ROI pooled object features from bounding boxes using a             faster-RCNN model)     ...

[View in documentation](modeling_lxmert.py_docs.md)

### `box_fc`

Occurrences: 2

Context: ...12)          # Box position encoding         self.box_fc = nn.Linear(pos_dim, config.hidden_size)         ...

[View in documentation](modeling_lxmert.py_docs.md)

### `box_layer_norm`

Occurrences: 2

Context: ....Linear(pos_dim, config.hidden_size)         self.box_layer_norm = nn.LayerNorm(config.hidden_size, eps=1e-12)    ...

[View in documentation](modeling_lxmert.py_docs.md)

### `configuration_lxmert`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_lxmert import LxmertConfig   logger = logging.get_logger...

[View in documentation](modeling_lxmert.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_lxmert.py_docs.md)

### `cross_att`

Occurrences: 2

Context: ... self.visn_output = LxmertOutput(config)      def cross_att(         self,         lang_input,         lang_a...

[View in documentation](modeling_lxmert.py_docs.md)

### `cross_encoder_attentions`

Occurrences: 19

Context: ... average in         the self-attention heads.     cross_encoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_lxmert.py_docs.md)

### `cross_relationship_score`

Occurrences: 7

Context: ...es for each vocabulary token before SoftMax).     cross_relationship_score (`torch.FloatTensor` of shape `(batch_size, 2)`):...

[View in documentation](modeling_lxmert.py_docs.md)

### `ctx_att_mask`

Occurrences: 4

Context: ...      def forward(self, input_tensor, ctx_tensor, ctx_att_mask=None, output_attentions=False):         output = ...

[View in documentation](modeling_lxmert.py_docs.md)

### `ctx_dim`

Occurrences: 5

Context: ...ention(nn.Module):     def __init__(self, config, ctx_dim=None):         super().__init__()         if conf...

[View in documentation](modeling_lxmert.py_docs.md)

### `ctx_tensor`

Occurrences: 2

Context: ...tput(config)      def forward(self, input_tensor, ctx_tensor, ctx_att_mask=None, output_attentions=False):    ...

[View in documentation](modeling_lxmert.py_docs.md)

### `cur_qa_labels`

Occurrences: 6

Context: ...e:             return cur_qa_logit_layer          cur_qa_labels, hidden_dim = cur_qa_logit_layer.weight.size()   ...

[View in documentation](modeling_lxmert.py_docs.md)

### `cur_qa_logit_layer`

Occurrences: 26

Context: ...ayer or the old Linear layer         """          cur_qa_logit_layer = self.get_qa_logit_layer()         if num_labels...

[View in documentation](modeling_lxmert.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ... return gelu(x)   @dataclass @auto_docstring(     custom_intro="""     Lxmert's outputs that contain the last hi...

[View in documentation](modeling_lxmert.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_lxmert.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...XMERT model."""  import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_lxmert.py_docs.md)

### `decoder_dict`

Occurrences: 2

Context: ... an output-only bias for each token.         self.decoder_dict = nn.ModuleDict(             {key: nn.Linear(conf...

[View in documentation](modeling_lxmert.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...one          # Positional Word Embeddings         embedding_output = self.embeddings(input_ids, token_type_ids, inpu...

[View in documentation](modeling_lxmert.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...uts_embeds)          # Run Lxmert encoder         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_lxmert.py_docs.md)

### `extended_attention_mask`

Occurrences: 6

Context: ... to prepare the broadcast dimension here.         extended_attention_mask = attention_mask.unsqueeze(1).unsqueeze(2)       ...

[View in documentation](modeling_lxmert.py_docs.md)

### `extended_visual_attention_mask`

Occurrences: 7

Context: ...if visual_attention_mask is not None:             extended_visual_attention_mask = visual_attention_mask.unsqueeze(1).unsqueeze(2)...

[View in documentation](modeling_lxmert.py_docs.md)

### `extra_bias`

Occurrences: 2

Context: ...= bias[:new_num_tokens]         else:             extra_bias = torch.zeros(new_num_tokens - old_num_tokens, de...

[View in documentation](modeling_lxmert.py_docs.md)

### `feat_dim`

Occurrences: 2

Context: ...self, config):         super().__init__()         feat_dim = config.visual_feat_dim         pos_dim = config...

[View in documentation](modeling_lxmert.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_lxmert.py_docs.md)

### `forward`

Occurrences: 22

Context: ...init__(self):         super().__init__()      def forward(self, x):         return gelu(x)   @dataclass @au...

[View in documentation](modeling_lxmert.py_docs.md)

### `from`

Occurrences: 23

Context: ...rch LXMERT model."""  import math import warnings from dataclasses import dataclass from typing import O...

[View in documentation](modeling_lxmert.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... # So we can broadcast to [batch_size, num_heads, from_seq_length, to_seq_length]         # this attention mask is ...

[View in documentation](modeling_lxmert.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_lxmert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_lxmert import LxmertConfig   logger = logging.get_logger(__name__)   class GeLU(nn.Module):     def __init...

[View in documentation](modeling_lxmert.py_docs.md)

### `get_qa_logit_layer`

Occurrences: 8

Context: ...er         """          cur_qa_logit_layer = self.get_qa_logit_layer()         if num_labels is None or cur_qa_logit_l...

[View in documentation](modeling_lxmert.py_docs.md)

### `head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_lxmert.py_docs.md)

### `hid_dim`

Occurrences: 5

Context: ..., num_labels):         super().__init__()         hid_dim = config.hidden_size         self.logit_fc = nn.S...

[View in documentation](modeling_lxmert.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...         self.intermediate_act_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_states):         h...

[View in documentation](modeling_lxmert.py_docs.md)

### `hidden_dim`

Occurrences: 6

Context: ...return cur_qa_logit_layer          cur_qa_labels, hidden_dim = cur_qa_logit_layer.weight.size()         if cur...

[View in documentation](modeling_lxmert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...s=1e-12)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, input_ids, token_type_ids...

[View in documentation](modeling_lxmert.py_docs.md)

### `hidden_size`

Occurrences: 37

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_lxmert.py_docs.md)

### `hidden_states`

Occurrences: 51

Context: ...ention_probs_dropout_prob)      def forward(self, hidden_states, context, attention_mask=None, output_attentions=...

[View in documentation](modeling_lxmert.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...t CrossEntropyLoss, SmoothL1Loss  from ... import initialization as init from ...activations import ACT2FN, gelu f...

[View in documentation](modeling_lxmert.py_docs.md)

### `input_ids`

Occurrences: 26

Context: ...onfig.hidden_dropout_prob)      def forward(self, input_ids, token_type_ids=None, inputs_embeds=None):       ...

[View in documentation](modeling_lxmert.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...LxmertConfig     base_model_prefix = "lxmert"     input_modalities = ["image", "text"]     _supports_param_buffer_as...

[View in documentation](modeling_lxmert.py_docs.md)

### `input_shape`

Occurrences: 9

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()             device = input_ids...

[View in documentation](modeling_lxmert.py_docs.md)

### `input_tensor`

Occurrences: 12

Context: ...opout_prob)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dense(hidden_state...

[View in documentation](modeling_lxmert.py_docs.md)

### `inputs_embeds`

Occurrences: 21

Context: ...def forward(self, input_ids, token_type_ids=None, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_lxmert.py_docs.md)

### `intermediate_act_fn`

Occurrences: 2

Context: ...dden_size, config.intermediate_size)         self.intermediate_act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_lxmert.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ns)         attention_output = outputs[0]         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_lxmert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         self.intermediate_act_fn = ACT2FN[config...

[View in documentation](modeling_lxmert.py_docs.md)

### `key_info`

Occurrences: 4

Context: ..._predict_head(visual_output)             for key, key_info in self.visual_losses.items():                 la...

[View in documentation](modeling_lxmert.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(context).view(batch_size...

[View in documentation](modeling_lxmert.py_docs.md)

### `l_layer`

Occurrences: 1

Context: ...Layers         # Using self.layer instead of self.l_layer to support loading BERT weights.         self.lay...

[View in documentation](modeling_lxmert.py_docs.md)

### `l_layers`

Occurrences: 1

Context: ...mber of layers         self.num_l_layers = config.l_layers         self.num_x_layers = config.x_layers      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `l_outputs`

Occurrences: 3

Context: ...      for layer_module in self.layer:             l_outputs = layer_module(lang_feats, lang_attention_mask, o...

[View in documentation](modeling_lxmert.py_docs.md)

### `label_shape`

Occurrences: 2

Context: ... loss_fct_name = key_info["loss"]                 label_shape = key_info["shape"]                 weight = self...

[View in documentation](modeling_lxmert.py_docs.md)

### `lang_att_output`

Occurrences: 9

Context: ...s=False,     ):         # Cross Attention         lang_att_output = self.visual_attention(             lang_input, ...

[View in documentation](modeling_lxmert.py_docs.md)

### `lang_attention_mask`

Occurrences: 11

Context: ...ss_att(         self,         lang_input,         lang_attention_mask,         visual_input,         visual_attention_m...

[View in documentation](modeling_lxmert.py_docs.md)

### `lang_encoder_outputs`

Occurrences: 5

Context: ...if output_attentions else None,         )         lang_encoder_outputs = (             language_hidden_states,          ...

[View in documentation](modeling_lxmert.py_docs.md)

### `lang_feats`

Occurrences: 9

Context: ...al_output      def forward(         self,         lang_feats,         lang_attention_mask,         visual_feat...

[View in documentation](modeling_lxmert.py_docs.md)

### `lang_input`

Occurrences: 9

Context: ...config)      def cross_att(         self,         lang_input,         lang_attention_mask,         visual_inpu...

[View in documentation](modeling_lxmert.py_docs.md)

### `lang_inter`

Occurrences: 2

Context: ...ntermediate and Output Layers (FFNs)         self.lang_inter = LxmertIntermediate(config)         self.lang_ou...

[View in documentation](modeling_lxmert.py_docs.md)

### `lang_inter_output`

Occurrences: 2

Context: ...input, visual_input):         # FC layers         lang_inter_output = self.lang_inter(lang_input)         visual_inte...

[View in documentation](modeling_lxmert.py_docs.md)

### `lang_output`

Occurrences: 13

Context: ...g_inter = LxmertIntermediate(config)         self.lang_output = LxmertOutput(config)         self.visn_inter = ...

[View in documentation](modeling_lxmert.py_docs.md)

### `lang_prediction_scores`

Occurrences: 4

Context: ...,             lxmert_output[2],         )         lang_prediction_scores, cross_relationship_score = self.cls(lang_output,...

[View in documentation](modeling_lxmert.py_docs.md)

### `lang_self_att`

Occurrences: 2

Context: ...ig)          # Self-attention Layers         self.lang_self_att = LxmertSelfAttentionLayer(config)         self.v...

[View in documentation](modeling_lxmert.py_docs.md)

### `language_attentions`

Occurrences: 19

Context: ...`(batch_size, sequence_length, hidden_size)`.     language_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_lxmert.py_docs.md)

### `language_hidden_states`

Occurrences: 21

Context: ...er and a Tanh activation function. The Linear     language_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_lxmert.py_docs.md)

### `language_output`

Occurrences: 3

Context: ...lass LxmertModelOutput(ModelOutput):     r"""     language_output (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_lxmert.py_docs.md)

### `layer_module`

Occurrences: 6

Context: ...l_pos)          # Run language layers         for layer_module in self.layer:             l_outputs = layer_modu...

[View in documentation](modeling_lxmert.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ...put = self.intermediate(attention_output)         layer_output = self.output(intermediate_output, attention_outp...

[View in documentation](modeling_lxmert.py_docs.md)

### `logit_fc`

Occurrences: 6

Context: ...        hid_dim = config.hidden_size         self.logit_fc = nn.Sequential(             nn.Linear(hid_dim, h...

[View in documentation](modeling_lxmert.py_docs.md)

### `loss_fct_name`

Occurrences: 2

Context: ...     output_dim = key_info["num"]                 loss_fct_name = key_info["loss"]                 label_shape = ...

[View in documentation](modeling_lxmert.py_docs.md)

### `loss_fcts`

Occurrences: 5

Context: ...ost_init()          # Loss functions         self.loss_fcts = {             "l2": SmoothL1Loss(reduction="non...

[View in documentation](modeling_lxmert.py_docs.md)

### `lxmert_output`

Occurrences: 18

Context: ...ids is not None else inputs_embeds.device         lxmert_output = self.lxmert(             input_ids=input_ids,  ...

[View in documentation](modeling_lxmert.py_docs.md)

### `mask_conf`

Occurrences: 2

Context: ...elf.visual_losses.items():                 label, mask_conf = obj_labels[key]                 output_dim = ke...

[View in documentation](modeling_lxmert.py_docs.md)

### `masked_lm_labels`

Occurrences: 3

Context: ...orrect answer *optional*         """          if "masked_lm_labels" in kwargs:             warnings.warn(           ...

[View in documentation](modeling_lxmert.py_docs.md)

### `masked_lm_loss`

Occurrences: 2

Context: ...ls is not None and self.task_mask_lm:             masked_lm_loss = self.loss_fcts["ce"](                 lang_pred...

[View in documentation](modeling_lxmert.py_docs.md)

### `matched_label`

Occurrences: 5

Context: ...FloatTensor, torch.FloatTensor]]] = None,         matched_label: Optional[torch.LongTensor] = None,         ans: ...

[View in documentation](modeling_lxmert.py_docs.md)

### `matched_loss`

Occurrences: 2

Context: ...el is not None and self.task_matched:             matched_loss = self.loss_fcts["ce"](cross_relationship_score.v...

[View in documentation](modeling_lxmert.py_docs.md)

### `math`

Occurrences: 2

Context: ... the License. """PyTorch LXMERT model."""  import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_lxmert.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size, padding_idx=0)         self....

[View in documentation](modeling_lxmert.py_docs.md)

### `mean_resizing`

Occurrences: 2

Context: ...s: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True     ) -> nn.Embedding:         # Add...

[View in documentation](modeling_lxmert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...t from ...activations import ACT2FN, gelu from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_lxmert.py_docs.md)

### `n_qa_answers`

Occurrences: 2

Context: ...score (`torch.FloatTensor` of shape `(batch_size, n_qa_answers)`, *optional*):         Prediction scores of ques...

[View in documentation](modeling_lxmert.py_docs.md)

### `new_bias`

Occurrences: 5

Context: ... if new_num_tokens <= old_num_tokens:             new_bias = bias[:new_num_tokens]         else:            ...

[View in documentation](modeling_lxmert.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.head_size,)  ...

[View in documentation](modeling_lxmert.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...rd_embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings.word_embeddings = new_e...

[View in documentation](modeling_lxmert.py_docs.md)

### `new_num_tokens`

Occurrences: 7

Context: ...s      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, m...

[View in documentation](modeling_lxmert.py_docs.md)

### `new_qa_logit_layer`

Occurrences: 22

Context: ...a_logit_layer is None:             return         new_qa_logit_layer = self._resize_qa_labels(num_labels)         self...

[View in documentation](modeling_lxmert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ports_param_buffer_assignment = False      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0:             raise ValueError(              ...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_attr_labels`

Occurrences: 2

Context: ...l_losses["attr"] = {"shape": (-1,), "num": config.num_attr_labels}         if config.visual_feat_loss:             ...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_features`

Occurrences: 2

Context: ...e tuple is of the shape             `(batch_size, num_features)` and `(batch_size, num_features, visual_feature_...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`. Atte...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_l_layers`

Occurrences: 2

Context: ...= config          # Number of layers         self.num_l_layers = config.l_layers         self.num_x_layers = con...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_labels`

Occurrences: 30

Context: ...erHead(nn.Module):     def __init__(self, config, num_labels):         super().__init__()         hid_dim = co...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_labels_to_copy`

Occurrences: 10

Context: ...  # Copy labels from the previous weights         num_labels_to_copy = min(cur_qa_labels, num_labels)         new_qa_l...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_object_labels`

Occurrences: 2

Context: ...al_losses["obj"] = {"shape": (-1,), "num": config.num_object_labels}         if config.visual_attr_loss:             ...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_qa_labels`

Occurrences: 12

Context: ...uration         self.config = config         self.num_qa_labels = config.num_qa_labels         self.visual_loss_n...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_r_layers`

Occurrences: 2

Context: ... self.num_x_layers = config.x_layers         self.num_r_layers = config.r_layers          # Layers         # Usi...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_visual_features`

Occurrences: 6

Context: ...feats (`torch.FloatTensor` of shape `(batch_size, num_visual_features, visual_feat_dim)`):             This input repre...

[View in documentation](modeling_lxmert.py_docs.md)

### `num_x_layers`

Occurrences: 2

Context: ... self.num_l_layers = config.l_layers         self.num_x_layers = config.x_layers         self.num_r_layers = con...

[View in documentation](modeling_lxmert.py_docs.md)

### `obj_labels`

Occurrences: 5

Context: ...abels: Optional[torch.LongTensor] = None,         obj_labels: Optional[dict[str, tuple[torch.FloatTensor, torc...

[View in documentation](modeling_lxmert.py_docs.md)

### `obj_predict_head`

Occurrences: 2

Context: ...       if self.task_obj_predict:             self.obj_predict_head = LxmertVisualObjHead(config)         if self.tas...

[View in documentation](modeling_lxmert.py_docs.md)

### `old_num_tokens`

Occurrences: 3

Context: ...ze_bias(self, bias, new_num_tokens: int):         old_num_tokens = bias.shape[0]         if new_num_tokens <= old_...

[View in documentation](modeling_lxmert.py_docs.md)

### `output_attentions`

Occurrences: 73

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_lxmert.py_docs.md)

### `output_dim`

Occurrences: 2

Context: ...abel, mask_conf = obj_labels[key]                 output_dim = key_info["num"]                 loss_fct_name =...

[View in documentation](modeling_lxmert.py_docs.md)

### `output_fc`

Occurrences: 2

Context: ...lang_att_output[0], visual_att_output[0]      def output_fc(self, lang_input, visual_input):         # FC lay...

[View in documentation](modeling_lxmert.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_lxmert.py_docs.md)

### `output_x_attentions`

Occurrences: 3

Context: ...ual_input,         visual_attention_mask,         output_x_attentions=False,     ):         # Cross Attention         l...

[View in documentation](modeling_lxmert.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...en_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True...

[View in documentation](modeling_lxmert.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=0)         self.position_embeddings = nn.Embeddin...

[View in documentation](modeling_lxmert.py_docs.md)

### `pooled_output`

Occurrences: 18

Context: ...tput of the last layer of the visual encoder.     pooled_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_lxmert.py_docs.md)

### `pos_dim`

Occurrences: 2

Context: ...        feat_dim = config.visual_feat_dim         pos_dim = config.visual_pos_dim          # Object feature...

[View in documentation](modeling_lxmert.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ..., config.hidden_size, padding_idx=0)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_lxmert.py_docs.md)

### `position_ids`

Occurrences: 5

Context: ...vice         seq_length = input_shape[1]          position_ids = torch.arange(seq_length, dtype=torch.long, devi...

[View in documentation](modeling_lxmert.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_lxmert.py_docs.md)

### `prediction_logits`

Occurrences: 3

Context: ...nce prediction         (classification) loss.     prediction_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_lxmert.py_docs.md)

### `prediction_scores`

Occurrences: 2

Context: ...rd(self, sequence_output, pooled_output):         prediction_scores = self.predictions(sequence_output)         seq_r...

[View in documentation](modeling_lxmert.py_docs.md)

### `qa_logit_layer`

Occurrences: 4

Context: ...d.logit_fc[-1]      def _set_qa_logit_layer(self, qa_logit_layer):         self.answer_head.logit_fc[-1] = qa_logi...

[View in documentation](modeling_lxmert.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_lxmert.py_docs.md)

### `question_answering_score`

Occurrences: 6

Context: ...e prediction         (classification) loss.k.     question_answering_score (`torch.FloatTensor` of shape `(batch_size, n_qa_...

[View in documentation](modeling_lxmert.py_docs.md)

### `r_layers`

Occurrences: 3

Context: ...onfig.x_layers         self.num_r_layers = config.r_layers          # Layers         # Using self.layer inst...

[View in documentation](modeling_lxmert.py_docs.md)

### `resize_num_qa_labels`

Occurrences: 2

Context: ...ameter(new_bias)         return new_bias      def resize_num_qa_labels(self, num_labels):         """         Build a re...

[View in documentation](modeling_lxmert.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...      self.visual_losses = visual_losses      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multip...

[View in documentation](modeling_lxmert.py_docs.md)

### `return_dict`

Occurrences: 19

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[LxmertMode...

[View in documentation](modeling_lxmert.py_docs.md)

### `self_att`

Occurrences: 2

Context: ...eturn lang_att_output, visual_att_output      def self_att(self, lang_input, lang_attention_mask, visual_inp...

[View in documentation](modeling_lxmert.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...            device = inputs_embeds.device         seq_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_lxmert.py_docs.md)

### `seq_relationship`

Occurrences: 2

Context: ...ons = LxmertLMPredictionHead(config)         self.seq_relationship = nn.Linear(config.hidden_size, 2)      def forwa...

[View in documentation](modeling_lxmert.py_docs.md)

### `seq_relationship_score`

Occurrences: 2

Context: ...cores = self.predictions(sequence_output)         seq_relationship_score = self.seq_relationship(pooled_output)         re...

[View in documentation](modeling_lxmert.py_docs.md)

### `sequence_length`

Occurrences: 31

Context: ...utput (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_lxmert.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...ear(config.hidden_size, 2)      def forward(self, sequence_output, pooled_output):         prediction_scores = self...

[View in documentation](modeling_lxmert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings.wo...

[View in documentation](modeling_lxmert.py_docs.md)

### `task_mask_lm`

Occurrences: 3

Context: ...          # Use of pretraining tasks         self.task_mask_lm = config.task_mask_lm         self.task_obj_predi...

[View in documentation](modeling_lxmert.py_docs.md)

### `task_matched`

Occurrences: 3

Context: ...bj_predict = config.task_obj_predict         self.task_matched = config.task_matched         self.task_qa = conf...

[View in documentation](modeling_lxmert.py_docs.md)

### `task_obj_predict`

Occurrences: 4

Context: ...f.task_mask_lm = config.task_mask_lm         self.task_obj_predict = config.task_obj_predict         self.task_match...

[View in documentation](modeling_lxmert.py_docs.md)

### `task_qa`

Occurrences: 5

Context: ...f.task_matched = config.task_matched         self.task_qa = config.task_qa          # Lxmert backbone      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `to_seq_length`

Occurrences: 2

Context: ...nsor mask.         # Sizes are [batch_size, 1, 1, to_seq_length]         # So we can broadcast to [batch_size, nu...

[View in documentation](modeling_lxmert.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_lxmert.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ..., config.hidden_size, padding_idx=0)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_lxmert.py_docs.md)

### `token_type_ids`

Occurrences: 14

Context: ...n_dropout_prob)      def forward(self, input_ids, token_type_ids=None, inputs_embeds=None):         if input_ids i...

[View in documentation](modeling_lxmert.py_docs.md)

### `torch`

Occurrences: 130

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_lxmert.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss, SmoothL1Loss  from ... i...

[View in documentation](modeling_lxmert.py_docs.md)

### `total_loss`

Occurrences: 8

Context: ...      answer_score = pooled_output[0][0]          total_loss = (             None             if (labels is No...

[View in documentation](modeling_lxmert.py_docs.md)

### `total_visual_loss`

Occurrences: 3

Context: ...s not None and self.task_obj_predict:             total_visual_loss = torch.tensor(0.0, device=input_ids.device)     ...

[View in documentation](modeling_lxmert.py_docs.md)

### `transform_act_fn`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.transform_act_fn = ACT2FN[config.hidden_act]         self.LayerNor...

[View in documentation](modeling_lxmert.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size, padding_idx=0)          self...

[View in documentation](modeling_lxmert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_lxmert.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_lxmert.py_docs.md)

### `v_outputs`

Occurrences: 3

Context: ...   for layer_module in self.r_layers:             v_outputs = layer_module(visual_feats, visual_attention_mas...

[View in documentation](modeling_lxmert.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...tion_head_size).transpose(1, 2)         )         value_layer = (             self.value(context)             ....

[View in documentation](modeling_lxmert.py_docs.md)

### `vision_attentions`

Occurrences: 19

Context: ... average in         the self-attention heads.     vision_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_lxmert.py_docs.md)

### `vision_hidden_states`

Occurrences: 21

Context: ...`(batch_size, sequence_length, hidden_size)`.     vision_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_lxmert.py_docs.md)

### `vision_output`

Occurrences: 3

Context: ...ut of the last layer of the language encoder.     vision_output (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_lxmert.py_docs.md)

### `visn_fc`

Occurrences: 4

Context: ...m          # Object feature encoding         self.visn_fc = nn.Linear(feat_dim, config.hidden_size)        ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visn_inter`

Occurrences: 2

Context: ...f.lang_output = LxmertOutput(config)         self.visn_inter = LxmertIntermediate(config)         self.visn_ou...

[View in documentation](modeling_lxmert.py_docs.md)

### `visn_layer_norm`

Occurrences: 2

Context: ...Linear(feat_dim, config.hidden_size)         self.visn_layer_norm = nn.LayerNorm(config.hidden_size, eps=1e-12)    ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visn_output`

Occurrences: 2

Context: ...n_inter = LxmertIntermediate(config)         self.visn_output = LxmertOutput(config)      def cross_att(       ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visn_self_att`

Occurrences: 2

Context: ...t = LxmertSelfAttentionLayer(config)         self.visn_self_att = LxmertSelfAttentionLayer(config)          # Int...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_att_output`

Occurrences: 8

Context: ...attentions=output_x_attentions,         )         visual_att_output = self.visual_attention(             visual_input...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_attention`

Occurrences: 3

Context: ...         # The cross-attention Layer         self.visual_attention = LxmertCrossAttentionLayer(config)          # Se...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_attention_mask`

Occurrences: 24

Context: ...ang_attention_mask,         visual_input,         visual_attention_mask,         output_x_attentions=False,     ):       ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_attr_loss`

Occurrences: 2

Context: ...num": config.num_object_labels}         if config.visual_attr_loss:             visual_losses["attr"] = {"shape": (-...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_ce`

Occurrences: 3

Context: ...l2": SmoothL1Loss(reduction="none"),             "visual_ce": CrossEntropyLoss(reduction="none"),            ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_dim`

Occurrences: 1

Context: ...ntion_heads * self.attention_head_size          # visual_dim = 2048         if ctx_dim is None:             ct...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_encoder_outputs`

Occurrences: 5

Context: ...ross_encoder_attentions + (x_outputs[2],)         visual_encoder_outputs = (             vision_hidden_states,            ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_feat_dim`

Occurrences: 8

Context: ...     super().__init__()         feat_dim = config.visual_feat_dim         pos_dim = config.visual_pos_dim          ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_feat_loss`

Occurrences: 2

Context: ... "num": config.num_attr_labels}         if config.visual_feat_loss:             visual_losses["feat"] = {           ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_feats`

Occurrences: 27

Context: ... lang_feats,         lang_attention_mask,         visual_feats,         visual_attention_mask,         output_at...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_feature_dim`

Occurrences: 1

Context: ...e, num_features)` and `(batch_size, num_features, visual_feature_dim)` for each the label id and             the label...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_input`

Occurrences: 9

Context: ... lang_input,         lang_attention_mask,         visual_input,         visual_attention_mask,         output_x_...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_inter_output`

Occurrences: 2

Context: ...nter_output = self.lang_inter(lang_input)         visual_inter_output = self.visn_inter(visual_input)          # Layer ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_loss`

Occurrences: 7

Context: ...isual_prediction_scores_dict[key]                 visual_loss = visual_loss_fct(                     visual_pre...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_loss_fct`

Occurrences: 2

Context: ...ght = self.visual_loss_normalizer                 visual_loss_fct = self.loss_fcts[loss_fct_name]                 v...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_loss_normalizer`

Occurrences: 5

Context: ...num_qa_labels = config.num_qa_labels         self.visual_loss_normalizer = config.visual_loss_normalizer          # Use of...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_losses`

Occurrences: 16

Context: ...        # Decide the use of visual losses         visual_losses = {}         if config.visual_obj_loss:          ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_obj_loss`

Occurrences: 2

Context: ...sses         visual_losses = {}         if config.visual_obj_loss:             visual_losses["obj"] = {"shape": (-1...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_output`

Occurrences: 10

Context: ...ang_output(lang_inter_output, lang_input)         visual_output = self.visn_output(visual_inter_output, visual_in...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_pos`

Occurrences: 18

Context: ...ropout_prob)      def forward(self, visual_feats, visual_pos):         x = self.visn_fc(visual_feats)         ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_pos_dim`

Occurrences: 4

Context: ...= config.visual_feat_dim         pos_dim = config.visual_pos_dim          # Object feature encoding         self.v...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_prediction_scores`

Occurrences: 2

Context: ...t = self.loss_fcts[loss_fct_name]                 visual_prediction_scores = visual_prediction_scores_dict[key]             ...

[View in documentation](modeling_lxmert.py_docs.md)

### `visual_prediction_scores_dict`

Occurrences: 2

Context: ....tensor(0.0, device=input_ids.device)             visual_prediction_scores_dict = self.obj_predict_head(visual_output)           ...

[View in documentation](modeling_lxmert.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_lxmert.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_lxmert.py_docs.md)

### `warnings`

Occurrences: 2

Context: .... """PyTorch LXMERT model."""  import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_lxmert.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_lxmert.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_lxmert.py_docs.md)

### `x_layers`

Occurrences: 3

Context: ...onfig.l_layers         self.num_x_layers = config.x_layers         self.num_r_layers = config.r_layers      ...

[View in documentation](modeling_lxmert.py_docs.md)

### `x_outputs`

Occurrences: 3

Context: ...   for layer_module in self.x_layers:             x_outputs = layer_module(                 lang_feats,      ...

[View in documentation](modeling_lxmert.py_docs.md)

