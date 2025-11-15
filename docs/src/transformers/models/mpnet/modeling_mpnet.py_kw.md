# Keywords: modeling_mpnet.py

**File**: `src/transformers/models/mpnet/modeling_mpnet.py`
**Keywords extracted**: 175

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN, gelu from ...modeling_outputs import (     BaseM...

[View in documentation](modeling_mpnet.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_mpnet.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_mpnet.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...CT2FN, gelu from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutp...

[View in documentation](modeling_mpnet.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_mpnet.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class MPNetIntermediate(nn.Module):     def __ini...

[View in documentation](modeling_mpnet.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput class MPNetOutput(nn.Module):     def __init__(se...

[View in documentation](modeling_mpnet.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler class MPNetPooler(nn.Module):     def __init__(se...

[View in documentation](modeling_mpnet.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_mpnet.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_mpnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2018 The HuggingFace Inc. team, Microsoft Corporation. # Copyright (c)...

[View in documentation](modeling_mpnet.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...ding_idx=self.padding_idx         )          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_mpnet.py_docs.md)

### `LongTensor`

Occurrences: 24

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetAttention`

Occurrences: 2

Context: ...tentions else (o,)         return outputs   class MPNetAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetClassificationHead`

Occurrences: 2

Context: ...dd_pooling_layer=False)         self.classifier = MPNetClassificationHead(config)          # Initialize weights and apply f...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetConfig`

Occurrences: 2

Context: ...cstring, logging from .configuration_mpnet import MPNetConfig   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetEmbeddings`

Occurrences: 2

Context: ...ad):             init.zeros_(module.bias)   class MPNetEmbeddings(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetEncoder`

Occurrences: 3

Context: ...Apply relative position embedding (precomputed in MPNetEncoder) if provided.         if position_bias is not Non...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetForMaskedLM`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class MPNetForMaskedLM(MPNetPreTrainedModel):     _tied_weights_keys = {...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class MPNetForMultipleChoice(MPNetPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetForQuestionAnswering`

Occurrences: 2

Context: ..._proj(x)         return x   @auto_docstring class MPNetForQuestionAnswering(MPNetPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetForSequenceClassification`

Occurrences: 2

Context: ...     output) e.g. for GLUE tasks.     """ ) class MPNetForSequenceClassification(MPNetPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class MPNetForTokenClassification(MPNetPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetIntermediate`

Occurrences: 2

Context: ....models.bert.modeling_bert.BertIntermediate class MPNetIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetLMHead`

Occurrences: 3

Context: ...nit_weights(module)         if isinstance(module, MPNetLMHead):             init.zeros_(module.bias)   class MP...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetLayer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class MPNetLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetModel`

Occurrences: 7

Context: ...     return pooled_output   @auto_docstring class MPNetModel(MPNetPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetOutput`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertOutput class MPNetOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetPooler`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertPooler class MPNetPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetPreTrainedModel`

Occurrences: 8

Context: ...ging.get_logger(__name__)   @auto_docstring class MPNetPreTrainedModel(PreTrainedModel):     config: MPNetConfig     bas...

[View in documentation](modeling_mpnet.py_docs.md)

### `MPNetSelfAttention`

Occurrences: 2

Context: ...tion_ids.unsqueeze(0).expand(input_shape)   class MPNetSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mpnet.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...onfig.num_attention_heads         self.layer = nn.ModuleList([MPNetLayer(config) for _ in range(config.num_hid...

[View in documentation](modeling_mpnet.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...seModelOutputWithPooling,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_mpnet.py_docs.md)

### `Optional`

Occurrences: 50

Context: ...h MPNet model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_mpnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_mpnet.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_mpnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MPNet model."""  import math from typing import O...

[View in documentation](modeling_mpnet.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_mpnet.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_mpnet.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_mpnet.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_mpnet.py_docs.md)

### `__init__`

Occurrences: 32

Context: ...bias)   class MPNetEmbeddings(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_mpnet.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...el_prefix = "mpnet"      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_mpnet.py_docs.md)

### `add_pooling_layer`

Occurrences: 7

Context: ...tPreTrainedModel):     def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_mpnet.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         for i...

[View in documentation](modeling_mpnet.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_mpnet.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...self.compute_position_bias(hidden_states)         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_mpnet.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_mpnet.py_docs.md)

### `attention_mask`

Occurrences: 32

Context: ...ard(         self,         hidden_states,         attention_mask=None,         position_bias=None,         output_...

[View in documentation](modeling_mpnet.py_docs.md)

### `attention_output`

Occurrences: 5

Context: ...t_attentions=output_attentions,         )         attention_output = self.LayerNorm(self.dropout(self_outputs[0]) + ...

[View in documentation](modeling_mpnet.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_mpnet.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...n_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         hidden_s...

[View in documentation](modeling_mpnet.py_docs.md)

### `attention_scores`

Occurrences: 7

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(q, k.transpose(-1, -2))         at...

[View in documentation](modeling_mpnet.py_docs.md)

### `auto_docstring`

Occurrences: 13

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_mpnet import MPNetCo...

[View in documentation](modeling_mpnet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: MPNetConfig     base_model_prefix = "mpnet"      @torch.no_grad()     def _init_wei...

[View in documentation](modeling_mpnet.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...ttentions=False,         **kwargs,     ):         batch_size, seq_length, _ = hidden_states.shape         q = ...

[View in documentation](modeling_mpnet.py_docs.md)

### `compute_position_bias`

Occurrences: 2

Context: ...    **kwargs,     ):         position_bias = self.compute_position_bias(hidden_states)         all_hidden_states = () if ...

[View in documentation](modeling_mpnet.py_docs.md)

### `configuration_mpnet`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_mpnet import MPNetConfig   logger = logging.get_logger(...

[View in documentation](modeling_mpnet.py_docs.md)

### `context_position`

Occurrences: 3

Context: ...         if position_ids is not None:             context_position = position_ids[:, :, None]             memory_pos...

[View in documentation](modeling_mpnet.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...t_ids is not None:                 position_ids = create_position_ids_from_input_ids(input_ids, self.padding_idx)             else:   ...

[View in documentation](modeling_mpnet.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds)          if input_ids is not None:...

[View in documentation](modeling_mpnet.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...coder(x)          return x   @auto_docstring(     custom_intro="""     MPNet Model transformer with a sequence c...

[View in documentation](modeling_mpnet.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ention_mask(attention_mask, input_shape)          embedding_output = self.embeddings(input_ids=input_ids, position_i...

[View in documentation](modeling_mpnet.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_mpnet.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...osition_ids, inputs_embeds=inputs_embeds)         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_mpnet.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_mpnet.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_mpnet.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_mpnet.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ... = torch.ones(input_shape, device=device)         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_mpnet.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ng symbols     are ignored. This is modified from fairseq's `utils.make_positions`. :param torch.Tensor x: ...

[View in documentation](modeling_mpnet.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_mpnet.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...1)) if position_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modeling_mpnet.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... is not None else inputs_embeds.shape[1]          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modeling_mpnet.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modeling_mpnet.py_docs.md)

### `flat_position_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_position_ids = position_ids.view(-1, position_ids.size(-1)) if...

[View in documentation](modeling_mpnet.py_docs.md)

### `forward`

Occurrences: 16

Context: ...and((1, -1)), persistent=False         )      def forward(self, input_ids=None, position_ids=None, inputs_e...

[View in documentation](modeling_mpnet.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...     val_if_large = torch.min(val_if_large, torch.full_like(val_if_large, num_buckets - 1))         ret += to...

[View in documentation](modeling_mpnet.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          embedding_o...

[View in documentation](modeling_mpnet.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_mpnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_mpnet import MPNetConfig   logger = logging.get_logger(__name__)   @auto_docstring class MPNetPreTrained...

[View in documentation](modeling_mpnet.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.lm_head.decoder      d...

[View in documentation](modeling_mpnet.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_mpnet.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.register_buffer(             "posit...

[View in documentation](modeling_mpnet.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=self.padding_idx)         self.posit...

[View in documentation](modeling_mpnet.py_docs.md)

### `hidden_states`

Occurrences: 47

Context: ...out_prob)      def forward(         self,         hidden_states,         attention_mask=None,         position_bi...

[View in documentation](modeling_mpnet.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_mpnet.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_mpnet.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...A.     mask = input_ids.ne(padding_idx).int()     incremental_indices = torch.cumsum(mask, dim=1).type_as(mask) * mask ...

[View in documentation](modeling_mpnet.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN, gelu f...

[View in documentation](modeling_mpnet.py_docs.md)

### `input_ids`

Occurrences: 38

Context: ...persistent=False         )      def forward(self, input_ids=None, position_ids=None, inputs_embeds=None, **kw...

[View in documentation](modeling_mpnet.py_docs.md)

### `input_shape`

Occurrences: 10

Context: ...s)          if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_mpnet.py_docs.md)

### `input_tensor`

Occurrences: 2

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_mpnet.py_docs.md)

### `inputs_embeds`

Occurrences: 39

Context: ... forward(self, input_ids=None, position_ids=None, inputs_embeds=None, **kwargs):         if position_ids is None:...

[View in documentation](modeling_mpnet.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_mpnet.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ttentions if we output attention weights          intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_mpnet.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_mpnet.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...(n)          max_exact = num_buckets // 2         is_small = n < max_exact          val_if_large = max_exact...

[View in documentation](modeling_mpnet.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_mpnet.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... () if output_attentions else None         for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_mpnet.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_mpnet.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_mpnet.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ...put = self.intermediate(attention_output)         layer_output = self.output(intermediate_output, attention_outp...

[View in documentation](modeling_mpnet.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_mpnet.py_docs.md)

### `lm_head`

Occurrences: 8

Context: ...rainedModel):     _tied_weights_keys = {         "lm_head.decoder.weight": "mpnet.embeddings.word_embedding...

[View in documentation](modeling_mpnet.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_mpnet.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`. :param torch.Tensor x: :return torch.Tensor:   ...

[View in documentation](modeling_mpnet.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...n_scores = self.lm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_mpnet.py_docs.md)

### `math`

Occurrences: 3

Context: ...r the License. """PyTorch MPNet model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_mpnet.py_docs.md)

### `max_distance`

Occurrences: 2

Context: ...osition_bucket(relative_position, num_buckets=32, max_distance=128):         ret = 0         n = -relative_posit...

[View in documentation](modeling_mpnet.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...) * num_buckets         n = torch.abs(n)          max_exact = num_buckets // 2         is_small = n < max_exa...

[View in documentation](modeling_mpnet.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...ion_embeddings = nn.Embedding(             config.max_position_embeddings, config.hidden_size, padding_idx=self.padding_idx...

[View in documentation](modeling_mpnet.py_docs.md)

### `memory_position`

Occurrences: 3

Context: ...t_position = position_ids[:, :, None]             memory_position = position_ids[:, None, :]         else:         ...

[View in documentation](modeling_mpnet.py_docs.md)

### `modeling_bert`

Occurrences: 3

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class MPNetIntermediate(nn.Modul...

[View in documentation](modeling_mpnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...t from ...activations import ACT2FN, gelu from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_mpnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_mpnet.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_mpnet.py_docs.md)

### `n_heads`

Occurrences: 2

Context: ...nit__()         self.config = config         self.n_heads = config.num_attention_heads         self.layer =...

[View in documentation](modeling_mpnet.py_docs.md)

### `new_c_shape`

Occurrences: 2

Context: ...   c = c.permute(0, 2, 1, 3).contiguous()         new_c_shape = c.size()[:-2] + (self.all_head_size,)         c...

[View in documentation](modeling_mpnet.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modeling_mpnet.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...onfig     base_model_prefix = "mpnet"      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_mpnet.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_mpnet.py_docs.md)

### `num_buckets`

Occurrences: 9

Context: ...compute_position_bias(self, x, position_ids=None, num_buckets=32):         bsz, qlen, klen = x.size(0), x.size(...

[View in documentation](modeling_mpnet.py_docs.md)

### `num_choices`

Occurrences: 7

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_mpnet.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...uleList([MPNetLayer(config) for _ in range(config.num_hidden_layers)])         self.relative_attention_bias = nn.Embe...

[View in documentation](modeling_mpnet.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...):         super().__init__(config)          self.num_labels = config.num_labels         self.mpnet = MPNetMod...

[View in documentation](modeling_mpnet.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ....Dropout(config.hidden_dropout_prob)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_mpnet.py_docs.md)

### `output_attentions`

Occurrences: 35

Context: ...on_mask=None,         position_bias=None,         output_attentions=False,         **kwargs,     ):         batch_siz...

[View in documentation](modeling_mpnet.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = False,...

[View in documentation](modeling_mpnet.py_docs.md)

### `padding_idx`

Occurrences: 12

Context: ... config):         super().__init__()         self.padding_idx = 1         self.word_embeddings = nn.Embedding(c...

[View in documentation](modeling_mpnet.py_docs.md)

### `pooled_output`

Occurrences: 11

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_mpnet.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_mpnet.py_docs.md)

### `position_bias`

Occurrences: 10

Context: ...dden_states,         attention_mask=None,         position_bias=None,         output_attentions=False,         **...

[View in documentation](modeling_mpnet.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ..._size, padding_idx=self.padding_idx)         self.position_embeddings = nn.Embedding(             config.max_position_e...

[View in documentation](modeling_mpnet.py_docs.md)

### `position_ids`

Occurrences: 36

Context: ..._prob)         self.register_buffer(             "position_ids", torch.arange(config.max_position_embeddings).ex...

[View in documentation](modeling_mpnet.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_mpnet.py_docs.md)

### `prediction_scores`

Occurrences: 4

Context: ...  )          sequence_output = outputs[0]         prediction_scores = self.lm_head(sequence_output)          masked_l...

[View in documentation](modeling_mpnet.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_mpnet.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_mpnet.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ....Dropout(config.hidden_dropout_prob)         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_mpnet.py_docs.md)

### `relative_attention_bias`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.relative_attention_bias = nn.Embedding(config.relative_attention_num_buck...

[View in documentation](modeling_mpnet.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 1

Context: ...elf.relative_attention_bias = nn.Embedding(config.relative_attention_num_buckets, self.n_heads)      def forward(         self,   ...

[View in documentation](modeling_mpnet.py_docs.md)

### `relative_position`

Occurrences: 4

Context: ....arange(klen, dtype=torch.long)[None, :]          relative_position = memory_position - context_position          rp_...

[View in documentation](modeling_mpnet.py_docs.md)

### `relative_position_bucket`

Occurrences: 2

Context: ...tion - context_position          rp_bucket = self.relative_position_bucket(relative_position, num_buckets=num_buckets)      ...

[View in documentation](modeling_mpnet.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_mpnet.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...      output_hidden_states: bool = False,         return_dict: bool = False,         **kwargs,     ):         p...

[View in documentation](modeling_mpnet.py_docs.md)

### `rp_bucket`

Occurrences: 4

Context: ...ion = memory_position - context_position          rp_bucket = self.relative_position_bucket(relative_position...

[View in documentation](modeling_mpnet.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...ttentions=False,         **kwargs,     ):         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_mpnet.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...ttentions=False,         **kwargs,     ):         self_outputs = self.attn(             hidden_states,          ...

[View in documentation](modeling_mpnet.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_mpnet.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_mpnet.py_docs.md)

### `sequence_output`

Occurrences: 14

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_mpnet.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_mpnet.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...lf):         return self.lm_head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decod...

[View in documentation](modeling_mpnet.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_mpnet.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_mpnet.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_mpnet.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_mpnet.py_docs.md)

### `torch`

Occurrences: 83

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_mpnet.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_mpnet.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_mpnet.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class MPNetIntermediate(nn.Module):     def __ini...

[View in documentation](modeling_mpnet.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput class MPNetOutput(nn.Module):     def __init__(se...

[View in documentation](modeling_mpnet.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ... val_if_large)         return ret   # Copied from transformers.models.bert.modeling_bert.BertPooler class MPNetPooler(nn.Module):     def __init__(se...

[View in documentation](modeling_mpnet.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...  incremental_indices = torch.cumsum(mask, dim=1).type_as(mask) * mask     return incremental_indices.long(...

[View in documentation](modeling_mpnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """PyTorch MPNet model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mpnet.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_mpnet.py_docs.md)

### `val_if_large`

Occurrences: 5

Context: ...ts // 2         is_small = n < max_exact          val_if_large = max_exact + (             torch.log(n.float() /...

[View in documentation](modeling_mpnet.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=self.padding_idx...

[View in documentation](modeling_mpnet.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_mpnet.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ...nit__()         self.padding_idx = 1         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_mpnet.py_docs.md)

