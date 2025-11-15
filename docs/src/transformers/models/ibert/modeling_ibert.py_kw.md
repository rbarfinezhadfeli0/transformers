# Keywords: modeling_ibert.py

**File**: `src/transformers/models/ibert/modeling_ibert.py`
**Keywords extracted**: 228

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 1

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_ibert.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_ibert.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...import gelu from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_ibert.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 3

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_ibert.py_docs.md)

### `BertEmbeddings`

Occurrences: 1

Context: ...s IBertEmbeddings(nn.Module):     """     Same as BertEmbeddings with a tiny tweak for positional embeddings index...

[View in documentation](modeling_ibert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_ibert.py_docs.md)

### `FloatTensor`

Occurrences: 19

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_ibert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...hael Mahoney, Kurt Keutzer - UC Berkeley) and The HuggingFace Inc. team. # Copyright (c) 20121, NVIDIA CORPORAT...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertAttention`

Occurrences: 2

Context: ...dden_states, hidden_states_scaling_factor   class IBertAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertClassificationHead`

Occurrences: 2

Context: ...dd_pooling_layer=False)         self.classifier = IBertClassificationHead(config)          # Initialize weights and apply f...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertConfig`

Occurrences: 2

Context: ...cstring, logging from .configuration_ibert import IBertConfig from .quant_modules import IntGELU, IntLayerNorm,...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertEmbeddings`

Occurrences: 2

Context: ...r   logger = logging.get_logger(__name__)   class IBertEmbeddings(nn.Module):     """     Same as BertEmbeddings wi...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertEncoder`

Occurrences: 2

Context: ...layer_output, layer_output_scaling_factor   class IBertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertForMaskedLM`

Occurrences: 2

Context: ...oss_attentions,         )   @auto_docstring class IBertForMaskedLM(IBertPreTrainedModel):     _tied_weights_keys = {...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class IBertForMultipleChoice(IBertPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertForQuestionAnswering`

Occurrences: 2

Context: ...     return hidden_states   @auto_docstring class IBertForQuestionAnswering(IBertPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertForSequenceClassification`

Occurrences: 2

Context: ...     output) e.g. for GLUE tasks.     """ ) class IBertForSequenceClassification(IBertPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class IBertForTokenClassification(IBertPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertIntermediate`

Occurrences: 2

Context: ...   return outputs, outputs_scaling_factor   class IBertIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertLMHead`

Occurrences: 3

Context: ...s_(module.weight)         elif isinstance(module, IBertLMHead):             init.zeros_(module.bias)      def r...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertLayer`

Occurrences: 2

Context: ...dden_states, hidden_states_scaling_factor   class IBertLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertModel`

Occurrences: 8

Context: ... attention mask is (precomputed for all layers in IBertModel forward() function)             attention_scores ...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertOutput`

Occurrences: 2

Context: ...dden_states, hidden_states_scaling_factor   class IBertOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertPooler`

Occurrences: 2

Context: ...ttentions=all_cross_attentions,         )   class IBertPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertPreTrainedModel`

Occurrences: 8

Context: ...     return pooled_output   @auto_docstring class IBertPreTrainedModel(PreTrainedModel):     config: IBertConfig     bas...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertSelfAttention`

Occurrences: 2

Context: ...tion_ids.unsqueeze(0).expand(input_shape)   class IBertSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ibert.py_docs.md)

### `IBertSelfOutput`

Occurrences: 2

Context: ...    return outputs, output_scaling_factor   class IBertSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ibert.py_docs.md)

### `IntGELU`

Occurrences: 2

Context: ...ert import IBertConfig from .quant_modules import IntGELU, IntLayerNorm, IntSoftmax, QuantAct, QuantEmbeddi...

[View in documentation](modeling_ibert.py_docs.md)

### `IntLayerNorm`

Occurrences: 5

Context: ...t IBertConfig from .quant_modules import IntGELU, IntLayerNorm, IntSoftmax, QuantAct, QuantEmbedding, QuantLinea...

[View in documentation](modeling_ibert.py_docs.md)

### `IntSoftmax`

Occurrences: 2

Context: ...from .quant_modules import IntGELU, IntLayerNorm, IntSoftmax, QuantAct, QuantEmbedding, QuantLinear   logger =...

[View in documentation](modeling_ibert.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...ct_bit, quant_mode=self.quant_mode)          self.LayerNorm = IntLayerNorm(             config.hidden_size,  ...

[View in documentation](modeling_ibert.py_docs.md)

### `LongTensor`

Occurrences: 32

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_ibert.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._mode = config.quant_mode         self.layer = nn.ModuleList([IBertLayer(config) for _ in range(config.num_hid...

[View in documentation](modeling_ibert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...oolingAndCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_ibert.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...eddings(self, new_num_tokens=None):         raise NotImplementedError("`resize_token_embeddings` is not supported for I...

[View in documentation](modeling_ibert.py_docs.md)

### `Optional`

Occurrences: 55

Context: ... I-BERT model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_ibert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_ibert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_ibert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...missions and # limitations under the License.  """PyTorch I-BERT model."""  import math from typing import ...

[View in documentation](modeling_ibert.py_docs.md)

### `QuantAct`

Occurrences: 15

Context: ...modules import IntGELU, IntLayerNorm, IntSoftmax, QuantAct, QuantEmbedding, QuantLinear   logger = logging.g...

[View in documentation](modeling_ibert.py_docs.md)

### `QuantEmbedding`

Occurrences: 5

Context: ...port IntGELU, IntLayerNorm, IntSoftmax, QuantAct, QuantEmbedding, QuantLinear   logger = logging.get_logger(__name...

[View in documentation](modeling_ibert.py_docs.md)

### `QuantLinear`

Occurrences: 8

Context: ...tLayerNorm, IntSoftmax, QuantAct, QuantEmbedding, QuantLinear   logger = logging.get_logger(__name__)   class I...

[View in documentation](modeling_ibert.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_ibert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_ibert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_ibert.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_ibert.py_docs.md)

### `__init__`

Occurrences: 34

Context: ... positional embeddings indexing.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_ibert.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...el_prefix = "ibert"      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_ibert.py_docs.md)

### `act_bit`

Occurrences: 17

Context: ...         self.embedding_act_bit = 16         self.act_bit = 8         self.ln_input_bit = 22         self.l...

[View in documentation](modeling_ibert.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...ne         all_cross_attentions = None  # `config.add_cross_attention` is not supported          for i, layer_module in...

[View in documentation](modeling_ibert.py_docs.md)

### `add_pooling_layer`

Occurrences: 7

Context: ...osukhin.      """      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_ibert.py_docs.md)

### `all_cross_attentions`

Occurrences: 3

Context: ...tions = () if output_attentions else None         all_cross_attentions = None  # `config.add_cross_attention` is not sup...

[View in documentation](modeling_ibert.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_ibert.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_ibert.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_ibert.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_ibert.py_docs.md)

### `attention_mask`

Occurrences: 32

Context: ...es,         hidden_states_scaling_factor,         attention_mask=None,         output_attentions=False,     ):    ...

[View in documentation](modeling_ibert.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ...             output_attentions,         )         attention_output, attention_output_scaling_factor = self.output(  ...

[View in documentation](modeling_ibert.py_docs.md)

### `attention_output_scaling_factor`

Occurrences: 9

Context: ...t_attentions,         )         attention_output, attention_output_scaling_factor = self.output(             self_outputs[0], self_...

[View in documentation](modeling_ibert.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs, attention_probs_scaling_factor = self.softmax(  ...

[View in documentation](modeling_ibert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...t_mode)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.softmax = IntSoftmax(self.act_bit,...

[View in documentation](modeling_ibert.py_docs.md)

### `attention_probs_scaling_factor`

Occurrences: 4

Context: ...scores to probabilities.         attention_probs, attention_probs_scaling_factor = self.softmax(             attention_scores, att...

[View in documentation](modeling_ibert.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_ibert.py_docs.md)

### `attention_scores_scaling_factor`

Occurrences: 3

Context: ...s / scale         if self.quant_mode:             attention_scores_scaling_factor = query_layer_scaling_factor * key_layer_scaling_...

[View in documentation](modeling_ibert.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_ibert import IBertCo...

[View in documentation](modeling_ibert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: IBertConfig     base_model_prefix = "ibert"      @torch.no_grad()     def _init_wei...

[View in documentation](modeling_ibert.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...ing_factor         )          # Transpose         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_ibert.py_docs.md)

### `bias_bit`

Occurrences: 16

Context: ...ant_mode         self.weight_bit = 8         self.bias_bit = 32         self.act_bit = 8          self.num_a...

[View in documentation](modeling_ibert.py_docs.md)

### `configuration_ibert`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_ibert import IBertConfig from .quant_modules import Int...

[View in documentation](modeling_ibert.py_docs.md)

### `context_layer`

Occurrences: 10

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_ibert.py_docs.md)

### `context_layer_scaling_factor`

Occurrences: 6

Context: ...ion_probs_scaling_factor is not None:             context_layer_scaling_factor = attention_probs_scaling_factor * value_layer_sc...

[View in documentation](modeling_ibert.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...ens remain padded.                 position_ids = create_position_ids_from_input_ids(                     input_ids, self.padding_idx,...

[View in documentation](modeling_ibert.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds)          if input_ids is not None:...

[View in documentation](modeling_ibert.py_docs.md)

### `cross_attentions`

Occurrences: 3

Context: ...      attentions=all_self_attentions,             cross_attentions=all_cross_attentions,         )   class IBertPool...

[View in documentation](modeling_ibert.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...coder(x)          return x   @auto_docstring(     custom_intro="""     I-BERT Model transformer with a sequence ...

[View in documentation](modeling_ibert.py_docs.md)

### `embedding_act_bit`

Occurrences: 3

Context: ..._mode         self.embedding_bit = 8         self.embedding_act_bit = 16         self.act_bit = 8         self.ln_inp...

[View in documentation](modeling_ibert.py_docs.md)

### `embedding_bit`

Occurrences: 4

Context: ... self.quant_mode = config.quant_mode         self.embedding_bit = 8         self.embedding_act_bit = 16         s...

[View in documentation](modeling_ibert.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ention_mask(attention_mask, input_shape)          embedding_output, embedding_output_scaling_factor = self.embedding...

[View in documentation](modeling_ibert.py_docs.md)

### `embedding_output_scaling_factor`

Occurrences: 2

Context: ...ion_mask, input_shape)          embedding_output, embedding_output_scaling_factor = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_ibert.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_ibert.py_docs.md)

### `embeddings_scaling_factor`

Occurrences: 8

Context: ...e_embeddings(token_type_ids)          embeddings, embeddings_scaling_factor = self.embeddings_act1(             inputs_embeds...

[View in documentation](modeling_ibert.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...   inputs_embeds=inputs_embeds,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_ibert.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_ibert.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_ibert.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_ibert.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_ibert.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ng symbols     are ignored. This is modified from fairseq's *utils.make_positions*.      Args:     input_id...

[View in documentation](modeling_ibert.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ... layer_output, layer_output_scaling_factor = self.feed_forward_chunk(             attention_output, attention_output_s...

[View in documentation](modeling_ibert.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_ibert.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...) if token_type_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modeling_ibert.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... is not None else inputs_embeds.shape[1]          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modeling_ibert.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modeling_ibert.py_docs.md)

### `flat_position_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_position_ids = position_ids.view(-1, position_ids.size(-1)) if...

[View in documentation](modeling_ibert.py_docs.md)

### `flat_token_type_ids`

Occurrences: 2

Context: ...1)) if position_ids is not None else None         flat_token_type_ids = token_type_ids.view(-1, token_type_ids.size(-1)...

[View in documentation](modeling_ibert.py_docs.md)

### `force_dequant`

Occurrences: 10

Context: ...          quant_mode=self.quant_mode,             force_dequant=config.force_dequant,         )         self.outp...

[View in documentation](modeling_ibert.py_docs.md)

### `forward`

Occurrences: 18

Context: ...= nn.Dropout(config.hidden_dropout_prob)      def forward(         self, input_ids=None, token_type_ids=Non...

[View in documentation](modeling_ibert.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_ibert.py_docs.md)

### `gelu`

Occurrences: 4

Context: ...initialization as init from ...activations import gelu from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_ibert.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          embedding_o...

[View in documentation](modeling_ibert.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_ibert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t, QuantEmbedding, QuantLinear   logger = logging.get_logger(__name__)   class IBertEmbeddings(nn.Module):    ...

[View in documentation](modeling_ibert.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.lm_head.decoder      d...

[View in documentation](modeling_ibert.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...    per_channel=True,         )         if config.hidden_act != "gelu":             raise ValueError("I-BERT o...

[View in documentation](modeling_ibert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...nt_mode)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(         self, input_ids=None, ...

[View in documentation](modeling_ibert.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...            config.vocab_size,             config.hidden_size,             padding_idx=config.pad_token_id,    ...

[View in documentation](modeling_ibert.py_docs.md)

### `hidden_states`

Occurrences: 76

Context: ..._dequant)      def forward(         self,         hidden_states,         hidden_states_scaling_factor,         at...

[View in documentation](modeling_ibert.py_docs.md)

### `hidden_states_scaling_factor`

Occurrences: 39

Context: ...ard(         self,         hidden_states,         hidden_states_scaling_factor,         attention_mask=None,         output_atte...

[View in documentation](modeling_ibert.py_docs.md)

### `identity_scaling_factor`

Occurrences: 4

Context: ...      identity=token_type_embeddings,             identity_scaling_factor=token_type_embeddings_scaling_factor,         )  ...

[View in documentation](modeling_ibert.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_ibert.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_ibert.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...A.     mask = input_ids.ne(padding_idx).int()     incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_ibert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import gelu from ...m...

[View in documentation](modeling_ibert.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_ibert.py_docs.md)

### `input_ids`

Occurrences: 40

Context: ...den_dropout_prob)      def forward(         self, input_ids=None, token_type_ids=None, position_ids=None, inp...

[View in documentation](modeling_ibert.py_docs.md)

### `input_shape`

Occurrences: 11

Context: ...s)          if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_ibert.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...elf, hidden_states, hidden_states_scaling_factor, input_tensor, input_tensor_scaling_factor):         hidden_sta...

[View in documentation](modeling_ibert.py_docs.md)

### `input_tensor_scaling_factor`

Occurrences: 4

Context: ...ates, hidden_states_scaling_factor, input_tensor, input_tensor_scaling_factor):         hidden_states, hidden_states_scaling_fa...

[View in documentation](modeling_ibert.py_docs.md)

### `inputs_embeds`

Occurrences: 39

Context: ...ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None, past_key_values_length=0     ):         if ...

[View in documentation](modeling_ibert.py_docs.md)

### `inputs_embeds_scaling_factor`

Occurrences: 3

Context: ...inputs_embeds is None:             inputs_embeds, inputs_embeds_scaling_factor = self.word_embeddings(input_ids)         else:  ...

[View in documentation](modeling_ibert.py_docs.md)

### `intermediate_act_fn`

Occurrences: 2

Context: ...rts 'gelu' for `config.hidden_act`")         self.intermediate_act_fn = IntGELU(quant_mode=self.quant_mode, force_dequa...

[View in documentation](modeling_ibert.py_docs.md)

### `intermediate_output`

Occurrences: 4

Context: ...attention_output_scaling_factor         )         intermediate_output, intermediate_output_scaling_factor = self.interm...

[View in documentation](modeling_ibert.py_docs.md)

### `intermediate_output_scaling_factor`

Occurrences: 4

Context: ...ing_factor         )         intermediate_output, intermediate_output_scaling_factor = self.intermediate(             attention_output...

[View in documentation](modeling_ibert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...           config.hidden_size,             config.intermediate_size,             bias=True,             weight_bit=se...

[View in documentation](modeling_ibert.py_docs.md)

### `key_activation`

Occurrences: 2

Context: ...act_bit, quant_mode=self.quant_mode)         self.key_activation = QuantAct(self.act_bit, quant_mode=self.quant_mo...

[View in documentation](modeling_ibert.py_docs.md)

### `key_layer`

Occurrences: 4

Context: ...ixed_query_layer_scaling_factor         )         key_layer, key_layer_scaling_factor = self.key_activation(m...

[View in documentation](modeling_ibert.py_docs.md)

### `key_layer_scaling_factor`

Occurrences: 2

Context: ...layer_scaling_factor         )         key_layer, key_layer_scaling_factor = self.key_activation(mixed_key_layer, mixed_key_...

[View in documentation](modeling_ibert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_ibert.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...cross_attention` is not supported          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_ibert.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_ibert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...       config.hidden_size,             eps=config.layer_norm_eps,             output_bit=self.ln_output_bit,      ...

[View in documentation](modeling_ibert.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output, layer_output_scaling_factor = self.feed_forward_...

[View in documentation](modeling_ibert.py_docs.md)

### `layer_output_scaling_factor`

Occurrences: 3

Context: ...e output attention weights          layer_output, layer_output_scaling_factor = self.feed_forward_chunk(             attention_...

[View in documentation](modeling_ibert.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_ibert.py_docs.md)

### `lm_head`

Occurrences: 8

Context: ...rainedModel):     _tied_weights_keys = {         "lm_head.decoder.weight": "ibert.embeddings.word_embedding...

[View in documentation](modeling_ibert.py_docs.md)

### `ln_input_act`

Occurrences: 4

Context: ...         per_channel=True,         )         self.ln_input_act = QuantAct(self.ln_input_bit, quant_mode=self.qua...

[View in documentation](modeling_ibert.py_docs.md)

### `ln_input_bit`

Occurrences: 5

Context: ...ct_bit = 16         self.act_bit = 8         self.ln_input_bit = 22         self.ln_output_bit = 32          sel...

[View in documentation](modeling_ibert.py_docs.md)

### `ln_output_bit`

Occurrences: 6

Context: ...t = 8         self.ln_input_bit = 22         self.ln_output_bit = 32          self.word_embeddings = QuantEmbeddi...

[View in documentation](modeling_ibert.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_ibert.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's *utils.make_positions*.      Args:     input_ids (`torch.LongTensor`): ...

[View in documentation](modeling_ibert.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...n_scores = self.lm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_ibert.py_docs.md)

### `math`

Occurrences: 2

Context: ...the License.  """PyTorch I-BERT model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_ibert.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...(             "position_ids", torch.arange(config.max_position_embeddings).expand((1, -1)), persistent=False         )     ...

[View in documentation](modeling_ibert.py_docs.md)

### `mixed_key_layer`

Occurrences: 2

Context: ...den_states, hidden_states_scaling_factor)         mixed_key_layer, mixed_key_layer_scaling_factor = self.key(hidden...

[View in documentation](modeling_ibert.py_docs.md)

### `mixed_key_layer_scaling_factor`

Occurrences: 2

Context: ...n_states_scaling_factor)         mixed_key_layer, mixed_key_layer_scaling_factor = self.key(hidden_states, hidden_states_scaling_f...

[View in documentation](modeling_ibert.py_docs.md)

### `mixed_query_layer`

Occurrences: 2

Context: ...ntions=False,     ):         # Projection         mixed_query_layer, mixed_query_layer_scaling_factor = self.query(hi...

[View in documentation](modeling_ibert.py_docs.md)

### `mixed_query_layer_scaling_factor`

Occurrences: 2

Context: ...:         # Projection         mixed_query_layer, mixed_query_layer_scaling_factor = self.query(hidden_states, hidden_states_scaling...

[View in documentation](modeling_ibert.py_docs.md)

### `mixed_value_layer`

Occurrences: 2

Context: ...den_states, hidden_states_scaling_factor)         mixed_value_layer, mixed_value_layer_scaling_factor = self.value(hi...

[View in documentation](modeling_ibert.py_docs.md)

### `mixed_value_layer_scaling_factor`

Occurrences: 2

Context: ...states_scaling_factor)         mixed_value_layer, mixed_value_layer_scaling_factor = self.value(hidden_states, hidden_states_scaling...

[View in documentation](modeling_ibert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...n as init from ...activations import gelu from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_ibert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_ibert.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_ibert.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_ibert.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modeling_ibert.py_docs.md)

### `new_num_tokens`

Occurrences: 1

Context: ...dule.bias)      def resize_token_embeddings(self, new_num_tokens=None):         raise NotImplementedError("`resize...

[View in documentation](modeling_ibert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...onfig     base_model_prefix = "ibert"      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_ibert.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_ibert.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_ibert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...uleList([IBertLayer(config) for _ in range(config.num_hidden_layers)])      def forward(         self,         hidden...

[View in documentation](modeling_ibert.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels          self.ibert = IBertMo...

[View in documentation](modeling_ibert.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ....Dropout(config.hidden_dropout_prob)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_ibert.py_docs.md)

### `output_activation`

Occurrences: 10

Context: ...uant=config.force_dequant,         )         self.output_activation = QuantAct(self.act_bit, quant_mode=self.quant_mo...

[View in documentation](modeling_ibert.py_docs.md)

### `output_attentions`

Occurrences: 34

Context: ...ling_factor,         attention_mask=None,         output_attentions=False,     ):         # Projection         mixed_...

[View in documentation](modeling_ibert.py_docs.md)

### `output_bit`

Occurrences: 3

Context: ...           eps=config.layer_norm_eps,             output_bit=self.ln_output_bit,             quant_mode=self.q...

[View in documentation](modeling_ibert.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modeling_ibert.py_docs.md)

### `output_scaling_factor`

Occurrences: 2

Context: ...f output_attentions else (context_layer,)         output_scaling_factor = (             (context_layer_scaling_factor, at...

[View in documentation](modeling_ibert.py_docs.md)

### `outputs_scaling_factor`

Occurrences: 2

Context: ...s[1:]  # add attentions if we output them         outputs_scaling_factor = (attention_output_scaling_factor,) + self_outpu...

[View in documentation](modeling_ibert.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...onfig.hidden_size,             padding_idx=config.pad_token_id,             weight_bit=self.embedding_bit,      ...

[View in documentation](modeling_ibert.py_docs.md)

### `padding_idx`

Occurrences: 13

Context: ...size,             config.hidden_size,             padding_idx=config.pad_token_id,             weight_bit=self....

[View in documentation](modeling_ibert.py_docs.md)

### `past_key_values_length`

Occurrences: 4

Context: ..._ids=None, position_ids=None, inputs_embeds=None, past_key_values_length=0     ):         if position_ids is None:        ...

[View in documentation](modeling_ibert.py_docs.md)

### `per_channel`

Occurrences: 6

Context: ...          quant_mode=self.quant_mode,             per_channel=True,         )         self.key = QuantLinear(  ...

[View in documentation](modeling_ibert.py_docs.md)

### `pooled_output`

Occurrences: 11

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_ibert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_ibert.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...lf.padding_idx = config.pad_token_id         self.position_embeddings = QuantEmbedding(             config.max_position...

[View in documentation](modeling_ibert.py_docs.md)

### `position_embeddings_scaling_factor`

Occurrences: 2

Context: ...g_factor,         )          position_embeddings, position_embeddings_scaling_factor = self.position_embeddings(position_ids)         ...

[View in documentation](modeling_ibert.py_docs.md)

### `position_ids`

Occurrences: 31

Context: ..., quant_mode=self.quant_mode         )          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_ibert.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_ibert.py_docs.md)

### `pre_intermediate_act`

Occurrences: 2

Context: ...  self.output = IBertOutput(config)          self.pre_intermediate_act = QuantAct(self.act_bit, quant_mode=self.quant_mo...

[View in documentation](modeling_ibert.py_docs.md)

### `pre_output_act`

Occurrences: 2

Context: ...act_bit, quant_mode=self.quant_mode)         self.pre_output_act = QuantAct(self.act_bit, quant_mode=self.quant_mo...

[View in documentation](modeling_ibert.py_docs.md)

### `prediction_scores`

Occurrences: 4

Context: ...   )         sequence_output = outputs[0]         prediction_scores = self.lm_head(sequence_output)          masked_l...

[View in documentation](modeling_ibert.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_ibert.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_ibert.py_docs.md)

### `quant_mode`

Occurrences: 77

Context: ... config):         super().__init__()         self.quant_mode = config.quant_mode         self.embedding_bit = ...

[View in documentation](modeling_ibert.py_docs.md)

### `quant_modules`

Occurrences: 1

Context: ...rom .configuration_ibert import IBertConfig from .quant_modules import IntGELU, IntLayerNorm, IntSoftmax, QuantAc...

[View in documentation](modeling_ibert.py_docs.md)

### `query_activation`

Occurrences: 2

Context: ...bit -> 8bit) for Q, K, V activations         self.query_activation = QuantAct(self.act_bit, quant_mode=self.quant_mo...

[View in documentation](modeling_ibert.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...scaling_factor)          # Requantization         query_layer, query_layer_scaling_factor = self.query_activati...

[View in documentation](modeling_ibert.py_docs.md)

### `query_layer_scaling_factor`

Occurrences: 2

Context: ...r)          # Requantization         query_layer, query_layer_scaling_factor = self.query_activation(             mixed_query_...

[View in documentation](modeling_ibert.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_ibert.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_ibert.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...d):             init.zeros_(module.bias)      def resize_token_embeddings(self, new_num_tokens=None):         raise NotImpl...

[View in documentation](modeling_ibert.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_ibert.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...,         output_attentions=False,     ):         self_attention_outputs, self_attention_outputs_scaling_factor = self.att...

[View in documentation](modeling_ibert.py_docs.md)

### `self_attention_outputs_scaling_factor`

Occurrences: 2

Context: ...ons=False,     ):         self_attention_outputs, self_attention_outputs_scaling_factor = self.attention(             hidden_states,     ...

[View in documentation](modeling_ibert.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...,         output_attentions=False,     ):         self_outputs, self_outputs_scaling_factor = self.self(        ...

[View in documentation](modeling_ibert.py_docs.md)

### `self_outputs_scaling_factor`

Occurrences: 3

Context: ...ut_attentions=False,     ):         self_outputs, self_outputs_scaling_factor = self.self(             hidden_states,          ...

[View in documentation](modeling_ibert.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ...quant_mode         self.act_bit = 8          self.seq_len_dim = 1         self.attention = IBertAttention(confi...

[View in documentation](modeling_ibert.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...       )          # Transpose         batch_size, seq_length, _ = hidden_states.shape         query_layer = qu...

[View in documentation](modeling_ibert.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_ibert.py_docs.md)

### `sequence_output`

Occurrences: 14

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_ibert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_ibert.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...lf):         return self.lm_head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decod...

[View in documentation](modeling_ibert.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_ibert.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_ibert.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_ibert.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_ibert.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_ibert.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...uant_mode=self.quant_mode,         )         self.token_type_embeddings = QuantEmbedding(             config.type_vocab_s...

[View in documentation](modeling_ibert.py_docs.md)

### `token_type_embeddings_scaling_factor`

Occurrences: 2

Context: ...ling_factor = None         token_type_embeddings, token_type_embeddings_scaling_factor = self.token_type_embeddings(token_type_ids)     ...

[View in documentation](modeling_ibert.py_docs.md)

### `token_type_ids`

Occurrences: 27

Context: ...)      def forward(         self, input_ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None, past...

[View in documentation](modeling_ibert.py_docs.md)

### `torch`

Occurrences: 74

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_ibert.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_ibert.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_ibert.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask     return...

[View in documentation](modeling_ibert.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ...e_embeddings = QuantEmbedding(             config.type_vocab_size, config.hidden_size, weight_bit=self.embedding_bi...

[View in documentation](modeling_ibert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e.  """PyTorch I-BERT model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_ibert.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_ibert.py_docs.md)

### `value_activation`

Occurrences: 2

Context: ...act_bit, quant_mode=self.quant_mode)         self.value_activation = QuantAct(self.act_bit, quant_mode=self.quant_mo...

[View in documentation](modeling_ibert.py_docs.md)

### `value_layer`

Occurrences: 4

Context: ...ey_layer, mixed_key_layer_scaling_factor)         value_layer, value_layer_scaling_factor = self.value_activati...

[View in documentation](modeling_ibert.py_docs.md)

### `value_layer_scaling_factor`

Occurrences: 2

Context: ...ed_key_layer_scaling_factor)         value_layer, value_layer_scaling_factor = self.value_activation(             mixed_value_...

[View in documentation](modeling_ibert.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...d_embeddings = QuantEmbedding(             config.vocab_size,             config.hidden_size,             padd...

[View in documentation](modeling_ibert.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_ibert.py_docs.md)

### `weight_bit`

Occurrences: 19

Context: ...     padding_idx=config.pad_token_id,             weight_bit=self.embedding_bit,             quant_mode=self.q...

[View in documentation](modeling_ibert.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... 22         self.ln_output_bit = 32          self.word_embeddings = QuantEmbedding(             config.vocab_size, ...

[View in documentation](modeling_ibert.py_docs.md)

