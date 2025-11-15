# Keywords: modeling_ernie_m.py

**File**: `src/transformers/models/deprecated/ernie_m/modeling_ernie_m.py`
**Keywords extracted**: 186

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...EntropyLoss, MSELoss  from ....activations import ACT2FN from ....cache_utils import Cache from ....modeli...

[View in documentation](modeling_ernie_m.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 3

Context: ...from torch import nn, tensor from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ....activations ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 4

Context: ...port Cache from ....modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_ernie_m.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 3

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     MultipleChoiceModelOutput,     QuestionAnswe...

[View in documentation](modeling_ernie_m.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...vations import ACT2FN from ....cache_utils import Cache from ....modeling_outputs import (     BaseModelO...

[View in documentation](modeling_ernie_m.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 5

Context: ...n, tensor from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ....activations import ACT2FN from...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieEmbeddings`

Occurrences: 1

Context: ...pted from paddlenlp.transformers.ernie_m.modeling.ErnieEmbeddings class ErnieMEmbeddings(nn.Module):     """Constru...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMAttention`

Occurrences: 2

Context: ...(past_key_values,)         return outputs   class ErnieMAttention(nn.Module):     def __init__(self, config, positi...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMConfig`

Occurrences: 4

Context: ...rward, logging from .configuration_ernie_m import ErnieMConfig   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMEmbeddings`

Occurrences: 2

Context: ...ansformers.ernie_m.modeling.ErnieEmbeddings class ErnieMEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMEncoder`

Occurrences: 2

Context: ...   else:             return hidden_states   class ErnieMEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMEncoderLayer`

Occurrences: 2

Context: ... if we output them         return outputs   class ErnieMEncoderLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMForInformationExtraction`

Occurrences: 3

Context: ...ntions,         )   @add_start_docstrings(     """ErnieMForInformationExtraction is a Ernie-M Model with two linear layer on top o...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMForMultipleChoice`

Occurrences: 2

Context: ...G tasks.""",     ERNIE_M_START_DOCSTRING, ) class ErnieMForMultipleChoice(ErnieMPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMForQuestionAnswering`

Occurrences: 2

Context: ...ogits`).""",     ERNIE_M_START_DOCSTRING, ) class ErnieMForQuestionAnswering(ErnieMPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMForSequenceClassification`

Occurrences: 2

Context: ...E tasks.""",     ERNIE_M_START_DOCSTRING, ) class ErnieMForSequenceClassification(ErnieMPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMForTokenClassification`

Occurrences: 2

Context: ...) tasks.""",     ERNIE_M_START_DOCSTRING, ) class ErnieMForTokenClassification(ErnieMPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMModel`

Occurrences: 9

Context: ... attention mask is (precomputed for all layers in ErnieMModel forward() function)             attention_scores ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMPooler`

Occurrences: 2

Context: ...n_states, attentions=attentions         )   class ErnieMPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMPreTrainedModel`

Occurrences: 8

Context: ...oled_output)         return pooled_output   class ErnieMPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ErnieMSelfAttention`

Occurrences: 2

Context: ...ut(embeddings)          return embeddings   class ErnieMSelfAttention(nn.Module):     def __init__(self, config, positi...

[View in documentation](modeling_ernie_m.py_docs.md)

### `FloatTensor`

Occurrences: 16

Context: ...ch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[...

[View in documentation](modeling_ernie_m.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... Pang, Yu Sun, Hao Tian, Hua Wu, Haifeng Wang The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_ernie_m.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...d_token_id         )         self.layer_norm = nn.LayerNorm(normalized_shape=config.hidden_size, eps=config.l...

[View in documentation](modeling_ernie_m.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...:             Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple. """   @add_start_docs...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    self.config = config         self.layers = nn.ModuleList([ErnieMEncoderLayer(config) for _ in range(config...

[View in documentation](modeling_ernie_m.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 4

Context: ...BaseModelOutputWithPoolingAndCrossAttentions,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_ernie_m.py_docs.md)

### `Optional`

Occurrences: 76

Context: ... ErnieM model."""  import math from typing import Optional, Union  import torch from torch import nn, tensor...

[View in documentation](modeling_ernie_m.py_docs.md)

### `PreTrainedModel`

Occurrences: 5

Context: ...lassifierOutput, ) from ....modeling_utils import PreTrainedModel from ....utils import add_code_sample_docstrings,...

[View in documentation](modeling_ernie_m.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ... can be obtained using [`ErnieMTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_ernie_m.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch ErnieM model."""  import math from typing import ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 6

Context: ...ossAttentions,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_ernie_m.py_docs.md)

### `RocStories`

Occurrences: 1

Context: ... of     the pooled output and a softmax) e.g. for RocStories/SWAG tasks.""",     ERNIE_M_START_DOCSTRING, ) cl...

[View in documentation](modeling_ernie_m.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 4

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ....modeling_u...

[View in documentation](modeling_ernie_m.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 4

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ....modeling_utils import PreTrainedModel...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_ernie_m.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...gs from word and position embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `_prune_heads`

Occurrences: 1

Context: ... self.embeddings.word_embeddings = value      def _prune_heads(self, heads_to_prune):         """         Prunes...

[View in documentation](modeling_ernie_m.py_docs.md)

### `act_dropout`

Occurrences: 4

Context: ...b is None else config.hidden_dropout_prob         act_dropout = config.hidden_dropout_prob if config.act_dropou...

[View in documentation](modeling_ernie_m.py_docs.md)

### `add_code_sample_docstrings`

Occurrences: 6

Context: ...tils import PreTrainedModel from ....utils import add_code_sample_docstrings, add_start_docstrings, add_start_docstrings_to_mo...

[View in documentation](modeling_ernie_m.py_docs.md)

### `add_pooling_layer`

Occurrences: 4

Context: ...MPreTrainedModel):     def __init__(self, config, add_pooling_layer=True):         super().__init__(config)         s...

[View in documentation](modeling_ernie_m.py_docs.md)

### `add_start_docstrings`

Occurrences: 7

Context: ...from ....utils import add_code_sample_docstrings, add_start_docstrings, add_start_docstrings_to_model_forward, logging f...

[View in documentation](modeling_ernie_m.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 7

Context: ...add_code_sample_docstrings, add_start_docstrings, add_start_docstrings_to_model_forward, logging from .configuration_ernie_m import Ernie...

[View in documentation](modeling_ernie_m.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_ernie_m.py_docs.md)

### `attention_head_size`

Occurrences: 5

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_ernie_m.py_docs.md)

### `attention_mask`

Occurrences: 53

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_ernie_m.py_docs.md)

### `attention_opt_weights`

Occurrences: 2

Context: ... if output_attentions:             hidden_states, attention_opt_weights = self.self_attn(                 hidden_states=h...

[View in documentation](modeling_ernie_m.py_docs.md)

### `attention_output`

Occurrences: 2

Context: ...             output_attentions,         )         attention_output = self.out_proj(self_outputs[0])         outputs ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_ernie_m.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.position_embedding_type = position_...

[View in documentation](modeling_ernie_m.py_docs.md)

### `attention_scores`

Occurrences: 10

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_ernie_m.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...    models.     """      config: ErnieMConfig     base_model_prefix = "ernie_m"   ERNIE_M_START_DOCSTRING = r"""     ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `base_pytorch`

Occurrences: 1

Context: ...__name__)  _CHECKPOINT_FOR_DOC = "susnato/ernie-m-base_pytorch" _CONFIG_FOR_DOC = "ErnieMConfig" _TOKENIZER_FOR_...

[View in documentation](modeling_ernie_m.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...to_model_forward(ERNIE_M_INPUTS_DOCSTRING.format("batch_size, sequence_length"))     @add_code_sample_docstrin...

[View in documentation](modeling_ernie_m.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...Loss  from ....activations import ACT2FN from ....cache_utils import Cache from ....modeling_outputs import (  ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `classifier_dropout`

Occurrences: 12

Context: ...       self.ernie_m = ErnieMModel(config)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_ernie_m.py_docs.md)

### `config_class`

Occurrences: 5

Context: ...aseModelOutputWithPastAndCrossAttentions,         config_class=_CONFIG_FOR_DOC,     )     def forward(         s...

[View in documentation](modeling_ernie_m.py_docs.md)

### `configuration_ernie_m`

Occurrences: 1

Context: ..._start_docstrings_to_model_forward, logging from .configuration_ernie_m import ErnieMConfig   logger = logging.get_logger...

[View in documentation](modeling_ernie_m.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...None         if self.is_decoder:             # if cross_attention save Tuple(torch.Tensor, torch.Tensor) of all cro...

[View in documentation](modeling_ernie_m.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ..._key_values is not None:             # reuse k,v, cross_attentions             key_layer = past_key_values[0]       ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `distance_embedding`

Occurrences: 2

Context: ...= config.max_position_embeddings             self.distance_embedding = nn.Embedding(2 * config.max_position_embeddings...

[View in documentation](modeling_ernie_m.py_docs.md)

### `documentation`

Occurrences: 2

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_ernie_m.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...attention_mask.unsqueeze(1).unsqueeze(1)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_ernie_m.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `encoder_attention_mask`

Occurrences: 5

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_ernie_m.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_ernie_m.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ..._length=past_key_values_length,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `end_logits`

Occurrences: 14

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `end_loss`

Occurrences: 4

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `end_positions`

Occurrences: 19

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_ernie_m.py_docs.md)

### `end_prob`

Occurrences: 1

Context: ...en-states output to     compute `start_prob` and `end_prob`, designed for Universal Information Extraction."...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ernie_m`

Occurrences: 13

Context: ...okenizer"   # Adapted from paddlenlp.transformers.ernie_m.modeling.ErnieEmbeddings class ErnieMEmbeddings(n...

[View in documentation](modeling_ernie_m.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...*= torch.finfo(attention_mask.dtype).min          extended_attention_mask = attention_mask.unsqueeze(1).unsqueeze(1)       ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_ernie_m.py_docs.md)

### `forward`

Occurrences: 13

Context: ...  self.padding_idx = config.pad_token_id      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_ernie_m.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  ERNIE_M_...

[View in documentation](modeling_ernie_m.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...layer else None         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_ernie_m.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...on_ernie_m import ErnieMConfig   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "susnato/ernie-m...

[View in documentation](modeling_ernie_m.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length()          # Adapted from paddlenlp.transformers....

[View in documentation](modeling_ernie_m.py_docs.md)

### `heads_to_prune`

Occurrences: 3

Context: ...rd_embeddings = value      def _prune_heads(self, heads_to_prune):         """         Prunes heads of the model. ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ... nn.Dropout(dropout)         if isinstance(config.hidden_act, str):             self.activation = ACT2FN[confi...

[View in documentation](modeling_ernie_m.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 7

Context: ...m_eps)         self.dropout = nn.Dropout(p=config.hidden_dropout_prob)         self.padding_idx = config.pad_token_id  ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `hidden_size`

Occurrences: 26

Context: ... config):         super().__init__()         self.hidden_size = config.hidden_size         self.word_embeddings...

[View in documentation](modeling_ernie_m.py_docs.md)

### `hidden_states`

Occurrences: 65

Context: ... 2, 1, 3)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_ernie_m.py_docs.md)

### `ignored_index`

Occurrences: 7

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_ernie_m.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...e):         super().__init__(config)         self.initializer_range = config.initializer_range         self.embedding...

[View in documentation](modeling_ernie_m.py_docs.md)

### `input_embeds`

Occurrences: 2

Context: ...layers)])      def forward(         self,         input_embeds: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_ernie_m.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ..._token_id      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_ernie_m.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...ids)         if position_ids is None:             input_shape = inputs_embeds.size()[:-1]             ones = to...

[View in documentation](modeling_ernie_m.py_docs.md)

### `inputs_embeds`

Occurrences: 33

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_ernie_m.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...lf.linear1 = nn.Linear(config.hidden_size, config.intermediate_size)         self.dropout = nn.Dropout(act_dropout)  ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...der's padding tokens are not attended to.         is_cross_attention = encoder_hidden_states is not None          if i...

[View in documentation](modeling_ernie_m.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...ings - 1, self.attention_head_size)          self.is_decoder = config.is_decoder      def transpose_for_scores...

[View in documentation](modeling_ernie_m.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...fig.hidden_size, self.all_head_size)         self.k_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_ernie_m.py_docs.md)

### `key_layer`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_layer = past_key_values[0]             value_layer = pa...

[View in documentation](modeling_ernie_m.py_docs.md)

### `key_length`

Occurrences: 3

Context: ...= "relative_key_query":             query_length, key_length = query_layer.shape[2], key_layer.shape[2]       ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `last_hidden_state`

Occurrences: 7

Context: ...tions = attentions + (opt_attn_weights,)          last_hidden_state = output         if not return_dict:             ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...ng_idx=config.pad_token_id         )         self.layer_norm = nn.LayerNorm(normalized_shape=config.hidden_siz...

[View in documentation](modeling_ernie_m.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...m(normalized_shape=config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(p=config.hidde...

[View in documentation](modeling_ernie_m.py_docs.md)

### `layer_num`

Occurrences: 1

Context: ...unes heads of the model. heads_to_prune: dict of {layer_num: list of heads to prune in this layer} See base  ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `linear_end`

Occurrences: 2

Context: ...t = nn.Linear(config.hidden_size, 1)         self.linear_end = nn.Linear(config.hidden_size, 1)         self.s...

[View in documentation](modeling_ernie_m.py_docs.md)

### `linear_start`

Occurrences: 2

Context: ...  self.ernie_m = ErnieMModel(config)         self.linear_start = nn.Linear(config.hidden_size, 1)         self.l...

[View in documentation](modeling_ernie_m.py_docs.md)

### `loss_fct`

Occurrences: 17

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_ernie_m.py_docs.md)

### `math`

Occurrences: 2

Context: ... the License. """PyTorch ErnieM model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `max_position_embeddings`

Occurrences: 6

Context: ...ion_embeddings = nn.Embedding(             config.max_position_embeddings, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_ernie_m.py_docs.md)

### `mixed_query_layer`

Occurrences: 2

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         mixed_query_layer = self.q_proj(hidden_states)          # If this i...

[View in documentation](modeling_ernie_m.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ACT2FN from ....cache_utils import Cache from ....modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_ernie_m.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...fierOutput,     TokenClassifierOutput, ) from ....modeling_utils import PreTrainedModel from ....utils import add_...

[View in documentation](modeling_ernie_m.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_ernie_m.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_ernie_m.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...s(self, x: torch.Tensor) -> torch.Tensor:         new_x_shape = x.size()[:-1] + (self.num_attention_heads, self...

[View in documentation](modeling_ernie_m.py_docs.md)

### `normalized_shape`

Occurrences: 1

Context: ...         )         self.layer_norm = nn.LayerNorm(normalized_shape=config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `num_choices`

Occurrences: 6

Context: ...ward(ERNIE_M_INPUTS_DOCSTRING.format("batch_size, num_choices, sequence_length"))     @add_code_sample_docstrin...

[View in documentation](modeling_ernie_m.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...[ErnieMEncoderLayer(config) for _ in range(config.num_hidden_layers)])      def forward(         self,         input_...

[View in documentation](modeling_ernie_m.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `opt_attn_weights`

Occurrences: 2

Context: ...er in enumerate(self.layers):             output, opt_attn_weights = layer(                 hidden_states=output,   ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...edding_type=position_embedding_type)         self.out_proj = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_ernie_m.py_docs.md)

### `output_attentions`

Occurrences: 38

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_ernie_m.py_docs.md)

### `output_hidden_states`

Occurrences: 28

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_ernie_m.py_docs.md)

### `output_type`

Occurrences: 5

Context: ...,         checkpoint=_CHECKPOINT_FOR_DOC,         output_type=BaseModelOutputWithPastAndCrossAttentions,       ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `pad_token_id`

Occurrences: 4

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_ernie_m.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_ernie_m.py_docs.md)

### `paddlenlp.transformers.ernie_m.ErnieMModel`

Occurrences: 1

Context: ...y_values.get_seq_length()          # Adapted from paddlenlp.transformers.ernie_m.ErnieMModel         if attention_mask is None:             at...

[View in documentation](modeling_ernie_m.py_docs.md)

### `paddlenlp.transformers.ernie_m.modeling.ErnieEmbeddings`

Occurrences: 1

Context: ...IZER_FOR_DOC = "ErnieMTokenizer"   # Adapted from paddlenlp.transformers.ernie_m.modeling.ErnieEmbeddings class ErnieMEmbeddings(nn.Module):     """Constru...

[View in documentation](modeling_ernie_m.py_docs.md)

### `past_key_values`

Occurrences: 35

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_ernie_m.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...mbeds: Optional[torch.LongTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if input...

[View in documentation](modeling_ernie_m.py_docs.md)

### `past_mask`

Occurrences: 2

Context: ... = past_key_values[0][0].shape[0]                 past_mask = torch.zeros([batch_size, 1, 1, past_key_values_...

[View in documentation](modeling_ernie_m.py_docs.md)

### `pooled_output`

Occurrences: 12

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_ernie_m.py_docs.md)

### `pooler_output`

Occurrences: 5

Context: ... sequence_output = encoder_outputs[0]             pooler_output = self.pooler(sequence_output) if self.pooler is ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `position_embedding_type`

Occurrences: 13

Context: ...ention(nn.Module):     def __init__(self, config, position_embedding_type=None):         super().__init__()         if conf...

[View in documentation](modeling_ernie_m.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(             config.max_position_e...

[View in documentation](modeling_ernie_m.py_docs.md)

### `position_ids`

Occurrences: 30

Context: ...t_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_ernie_m.py_docs.md)

### `position_ids_l`

Occurrences: 3

Context: ...hape[2]             if use_cache:                 position_ids_l = torch.tensor(key_length - 1, dtype=torch.long, ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `position_ids_r`

Occurrences: 2

Context: ...ice=hidden_states.device).view(-1, 1)             position_ids_r = torch.arange(key_length, dtype=torch.long, devi...

[View in documentation](modeling_ernie_m.py_docs.md)

### `positional_embedding`

Occurrences: 6

Context: ...ce = position_ids_l - position_ids_r              positional_embedding = self.distance_embedding(distance + self.max_pos...

[View in documentation](modeling_ernie_m.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...nfig) if add_pooling_layer else None         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_ernie_m.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_ernie_m.py_docs.md)

### `processor_class`

Occurrences: 4

Context: ...ength"))     @add_code_sample_docstrings(         processor_class=_TOKENIZER_FOR_DOC,         checkpoint=_CHECKPOIN...

[View in documentation](modeling_ernie_m.py_docs.md)

### `prune_heads`

Occurrences: 1

Context: ...             self.encoder.layers[layer].self_attn.prune_heads(heads)      @add_start_docstrings_to_model_forwar...

[View in documentation](modeling_ernie_m.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...on_heads * self.attention_head_size          self.q_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_ernie_m.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_ernie_m.py_docs.md)

### `query_layer`

Occurrences: 6

Context: ...e_for_scores(self.v_proj(hidden_states))          query_layer = self.transpose_for_scores(mixed_query_layer)   ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...bedding_type == "relative_key_query":             query_length, key_length = query_layer.shape[2], key_layer.sha...

[View in documentation](modeling_ernie_m.py_docs.md)

### `relative_key`

Occurrences: 3

Context: ...    )         if self.position_embedding_type == "relative_key" or self.position_embedding_type == "relative_key...

[View in documentation](modeling_ernie_m.py_docs.md)

### `relative_key_query`

Occurrences: 3

Context: ...relative_key" or self.position_embedding_type == "relative_key_query":             self.max_position_embeddings = conf...

[View in documentation](modeling_ernie_m.py_docs.md)

### `relative_position_scores`

Occurrences: 2

Context: ...embedding_type == "relative_key":                 relative_position_scores = torch.einsum("bhld,lrd->bhlr", query_layer, pos...

[View in documentation](modeling_ernie_m.py_docs.md)

### `relative_position_scores_key`

Occurrences: 2

Context: ...uery_layer, positional_embedding)                 relative_position_scores_key = torch.einsum("bhrd,lrd->bhlr", key_layer, posit...

[View in documentation](modeling_ernie_m.py_docs.md)

### `relative_position_scores_query`

Occurrences: 2

Context: ...ing_type == "relative_key_query":                 relative_position_scores_query = torch.einsum("bhld,lrd->bhlr", query_layer, pos...

[View in documentation](modeling_ernie_m.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_ernie_m.py_docs.md)

### `return_dict`

Occurrences: 45

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple[torc...

[View in documentation](modeling_ernie_m.py_docs.md)

### `self_attn`

Occurrences: 6

Context: ...pe=None):         super().__init__()         self.self_attn = ErnieMSelfAttention(config, position_embedding_...

[View in documentation](modeling_ernie_m.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self_attn(             hidden_states,     ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...h.int64, device=inputs_embeds.device)             seq_length = torch.cumsum(ones, dim=1)             position_...

[View in documentation](modeling_ernie_m.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...ward(ERNIE_M_INPUTS_DOCSTRING.format("batch_size, sequence_length"))     @add_code_sample_docstrings(         proce...

[View in documentation](modeling_ernie_m.py_docs.md)

### `sequence_output`

Occurrences: 16

Context: ...       )          if not return_dict:             sequence_output = encoder_outputs[0]             pooler_output = ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_ernie_m.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_ernie_m.py_docs.md)

### `start_logits`

Occurrences: 16

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_ernie_m.py_docs.md)

### `start_loss`

Occurrences: 4

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `start_positions`

Occurrences: 19

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_ernie_m.py_docs.md)

### `start_prob`

Occurrences: 1

Context: ...n top of the hidden-states output to     compute `start_prob` and `end_prob`, designed for Universal Informati...

[View in documentation](modeling_ernie_m.py_docs.md)

### `tokenizer`

Occurrences: 1

Context: ...sk], dim=-1)         # For 2D attention_mask from tokenizer         elif attention_mask.ndim == 2:           ...

[View in documentation](modeling_ernie_m.py_docs.md)

### `torch`

Occurrences: 100

Context: ...t math from typing import Optional, Union  import torch from torch import nn, tensor from torch.nn import...

[View in documentation](modeling_ernie_m.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...n  import torch from torch import nn, tensor from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_ernie_m.py_docs.md)

### `total_loss`

Occurrences: 9

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_ernie_m.py_docs.md)

### `transpose_for_scores`

Occurrences: 8

Context: ...     self.is_decoder = config.is_decoder      def transpose_for_scores(self, x: torch.Tensor) -> torch.Tensor:         n...

[View in documentation](modeling_ernie_m.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """PyTorch ErnieM model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_ernie_m.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ....transpose_for_scores(mixed_query_layer)          use_cache = past_key_values is not None         if self.is_...

[View in documentation](modeling_ernie_m.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          outputs = self.ernie_m(             inpu...

[View in documentation](modeling_ernie_m.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...fig.hidden_size, self.all_head_size)         self.v_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_ernie_m.py_docs.md)

### `value_layer`

Occurrences: 8

Context: ...       key_layer = past_key_values[0]             value_layer = past_key_values[1]             attention_mask =...

[View in documentation](modeling_ernie_m.py_docs.md)

### `value_states`

Occurrences: 5

Context: ....Tensor, torch.Tensor) of all cross attention key/value_states.             # Further calls to cross_attention l...

[View in documentation](modeling_ernie_m.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_ernie_m.py_docs.md)

### `with`

Occurrences: 9

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_ernie_m.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word and position embeddings."""      def __init__(sel...

[View in documentation](modeling_ernie_m.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ...elf.hidden_size = config.hidden_size         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_ernie_m.py_docs.md)

