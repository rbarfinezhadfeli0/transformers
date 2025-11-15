# Keywords: modeling_deberta.py

**File**: `src/transformers/models/deberta/modeling_deberta.py`
**Keywords extracted**: 226

---

## Keyword Index

### `ACT2FN`

Occurrences: 5

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_deberta.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_deberta.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,     QuestionAnsweringModelOu...

[View in documentation](modeling_deberta.py_docs.md)

### `BertConfig`

Occurrences: 1

Context: ... new model. The schema is similar to             *BertConfig*, for more details, please refer [`DebertaConfig`...

[View in documentation](modeling_deberta.py_docs.md)

### `BertEncoder`

Occurrences: 1

Context: ... class DebertaEncoder(nn.Module):     """Modified BertEncoder with relative position bias support"""      def _...

[View in documentation](modeling_deberta.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Deberta class DebertaIntermediate(nn.M...

[View in documentation](modeling_deberta.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...ntion(Q,K,V)*              attention_mask (`torch.BoolTensor`):                 An attention mask matrix of sh...

[View in documentation](modeling_deberta.py_docs.md)

### `ContextPooler`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class ContextPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class DebertaAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaConfig`

Occurrences: 3

Context: ...tring, logging from .configuration_deberta import DebertaConfig   logger = logging.get_logger(__name__)   class D...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaEmbeddings`

Occurrences: 2

Context: ...   score += p2c_att          return score   class DebertaEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaEncoder`

Occurrences: 2

Context: ...:             return (layer_output, None)   class DebertaEncoder(nn.Module):     """Modified BertEncoder with rela...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaForMaskedLM`

Occurrences: 2

Context: ... return prediction_scores   @auto_docstring class DebertaForMaskedLM(DebertaPreTrainedModel):     _tied_weights_keys =...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaForQuestionAnswering`

Occurrences: 2

Context: ...puts.attentions         )   @auto_docstring class DebertaForQuestionAnswering(DebertaPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class DebertaForSequenceClassification(DebertaPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaForTokenClassification`

Occurrences: 2

Context: ...puts.attentions         )   @auto_docstring class DebertaForTokenClassification(DebertaPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaIntermediate`

Occurrences: 2

Context: ...ng_bert.BertIntermediate with Bert->Deberta class DebertaIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaLMPredictionHead`

Occurrences: 3

Context: ...sinstance(module, (LegacyDebertaLMPredictionHead, DebertaLMPredictionHead)):             init.zeros_(module.bias)   @auto_d...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class DebertaLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaLayerNorm`

Occurrences: 4

Context: ...g   logger = logging.get_logger(__name__)   class DebertaLayerNorm(nn.Module):     """LayerNorm module (epsilon insi...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaModel`

Occurrences: 6

Context: ... init.zeros_(module.bias)   @auto_docstring class DebertaModel(DebertaPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaOnlyMLMHead`

Occurrences: 2

Context: ... + self.bias         return hidden_states   class DebertaOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class DebertaOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaPreTrainedModel`

Occurrences: 7

Context: ...=all_attentions         )   @auto_docstring class DebertaPreTrainedModel(PreTrainedModel):     config: DebertaConfig     b...

[View in documentation](modeling_deberta.py_docs.md)

### `DebertaSelfOutput`

Occurrences: 2

Context: ...idden_states + self.bias         return y   class DebertaSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta.py_docs.md)

### `DisentangledSelfAttention`

Occurrences: 3

Context: ...#########################################   class DisentangledSelfAttention(nn.Module):     """     Disentangled self-attenti...

[View in documentation](modeling_deberta.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...          Args:             hidden_states (`torch.FloatTensor`):                 Input states to the module usu...

[View in documentation](modeling_deberta.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_deberta.py_docs.md)

### `LayerNorm`

Occurrences: 13

Context: ...me__)   class DebertaLayerNorm(nn.Module):     """LayerNorm module (epsilon inside the square root)."""      ...

[View in documentation](modeling_deberta.py_docs.md)

### `LegacyDeberta`

Occurrences: 1

Context: ...els.bert.modeling_bert.BertOnlyMLMHead with Bert->LegacyDeberta class LegacyDebertaOnlyMLMHead(nn.Module):     de...

[View in documentation](modeling_deberta.py_docs.md)

### `LegacyDebertaLMPredictionHead`

Occurrences: 3

Context: ..._(module.v_bias)         elif isinstance(module, (LegacyDebertaLMPredictionHead, DebertaLMPredictionHead)):             init.zero...

[View in documentation](modeling_deberta.py_docs.md)

### `LegacyDebertaOnlyMLMHead`

Occurrences: 2

Context: ...rt.BertOnlyMLMHead with Bert->LegacyDeberta class LegacyDebertaOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta.py_docs.md)

### `LegacyDebertaPredictionHeadTransform`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class LegacyDebertaPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta.py_docs.md)

### `LogSoftmax`

Occurrences: 1

Context: ...       else:                     log_softmax = nn.LogSoftmax(-1)                     loss = -((log_softmax(log...

[View in documentation](modeling_deberta.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...t): the length of key      Return:         `torch.LongTensor`: A tensor with shape [1, query_size, key_size]  ...

[View in documentation](modeling_deberta.py_docs.md)

### `MaskedLayerNorm`

Occurrences: 1

Context: ...         hidden_states         )  # original used MaskedLayerNorm, but passed no mask. This is equivalent.         ...

[View in documentation](modeling_deberta.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...       super().__init__()         self.layer = nn.ModuleList([DebertaLayer(config) for _ in range(config.num_h...

[View in documentation](modeling_deberta.py_docs.md)

### `Optional`

Occurrences: 53

Context: ... """PyTorch DeBERTa model."""  from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_deberta.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_deberta.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch DeBERTa model."""  from typing import Optional, U...

[View in documentation](modeling_deberta.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...rt (     BaseModelOutput,     MaskedLMOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_deberta.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...edLMOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_deberta.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_deberta.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...onfig.num_attention_heads != 0:             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_deberta.py_docs.md)

### `__init__`

Occurrences: 40

Context: ...ule (epsilon inside the square root)."""      def __init__(self, size, eps=1e-12):         super().__init__(...

[View in documentation](modeling_deberta.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_deberta.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...tates,) if output_hidden_states else None         all_attentions = () if output_attentions else None          next...

[View in documentation](modeling_deberta.py_docs.md)

### `all_head_size`

Occurrences: 7

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_deberta.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...dden_states, query_states, relative_pos)          all_hidden_states: Optional[tuple[torch.Tensor]] = (hidden_states,)...

[View in documentation](modeling_deberta.py_docs.md)

### `att_m`

Occurrences: 2

Context: ...enumerate(self.layer):             hidden_states, att_m = layer_module(                 next_kv,         ...

[View in documentation](modeling_deberta.py_docs.md)

### `att_matrix`

Occurrences: 4

Context: ...or, Optional[torch.Tensor]]:         self_output, att_matrix = self.self(             hidden_states,          ...

[View in documentation](modeling_deberta.py_docs.md)

### `att_span`

Occurrences: 7

Context: ... dim 2 or 3 or 4. {relative_pos.dim()}")          att_span = compute_attention_span(query_layer, key_layer, ...

[View in documentation](modeling_deberta.py_docs.md)

### `attention_head_size`

Occurrences: 2

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_deberta.py_docs.md)

### `attention_mask`

Occurrences: 42

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: torch.Tensor,         output_attentions: bool = ...

[View in documentation](modeling_deberta.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...             query_states = hidden_states         attention_output = self.output(self_output, query_states)         ...

[View in documentation](modeling_deberta.py_docs.md)

### `attention_probs`

Occurrences: 7

Context: ...      # bsz x height x length x dimension         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_deberta.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x):         ...

[View in documentation](modeling_deberta.py_docs.md)

### `attention_scores`

Occurrences: 8

Context: ...layer / scale.to(dtype=query_layer.dtype)         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_deberta.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_deberta import Deber...

[View in documentation](modeling_deberta.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: DebertaConfig     base_model_prefix = "deberta"     _keys_to_ignore_on_load_unexpecte...

[View in documentation](modeling_deberta.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modeling_deberta.py_docs.md)

### `build_relative_position`

Occurrences: 5

Context: ...     return hidden_states   @torch.jit.script def build_relative_position(query_layer, key_layer):     """     Build relati...

[View in documentation](modeling_deberta.py_docs.md)

### `build_rpos`

Occurrences: 2

Context: ...ch.float) * scale_factor)   @torch.jit.script def build_rpos(query_layer: torch.Tensor, key_layer: torch.Tenso...

[View in documentation](modeling_deberta.py_docs.md)

### `c2p_dynamic_expand`

Occurrences: 2

Context: ...0)     return rel_pos_ids   @torch.jit.script def c2p_dynamic_expand(c2p_pos, query_layer, relative_pos):     return c...

[View in documentation](modeling_deberta.py_docs.md)

### `cls_dropout`

Occurrences: 1

Context: ..., num_labels)         drop_out = getattr(config, "cls_dropout", None)         drop_out = self.config.hidden_dro...

[View in documentation](modeling_deberta.py_docs.md)

### `compute_attention_span`

Occurrences: 2

Context: ...      return relative_pos   @torch.jit.script def compute_attention_span(query_layer: torch.Tensor, key_layer: torch.Tenso...

[View in documentation](modeling_deberta.py_docs.md)

### `configuration_deberta`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_deberta import DebertaConfig   logger = logging.get_logge...

[View in documentation](modeling_deberta.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...permute(0, 2, 3, 1)).permute(0, 3, 1, 2)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_deberta.py_docs.md)

### `context_token`

Occurrences: 4

Context: ...responding         # to the first token.          context_token = hidden_states[:, 0]         context_token = sel...

[View in documentation](modeling_deberta.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...rn self.config.hidden_size   @auto_docstring(     custom_intro="""     DeBERTa Model transformer with a sequence...

[View in documentation](modeling_deberta.py_docs.md)

### `disentangled_att_bias`

Occurrences: 2

Context: ...ropout(rel_embeddings)             rel_att = self.disentangled_att_bias(query_layer, key_layer, relative_pos, rel_embeddi...

[View in documentation](modeling_deberta.py_docs.md)

### `drop_out`

Occurrences: 5

Context: ...ifier = nn.Linear(output_dim, num_labels)         drop_out = getattr(config, "cls_dropout", None)         dr...

[View in documentation](modeling_deberta.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...rm(config.hidden_size, eps=config.layer_norm_eps, elementwise_affine=True)          self.bias = nn.Parameter(torch.zer...

[View in documentation](modeling_deberta.py_docs.md)

### `embed_proj`

Occurrences: 4

Context: ...ding_size != config.hidden_size:             self.embed_proj = nn.Linear(self.embedding_size, config.hidden_si...

[View in documentation](modeling_deberta.py_docs.md)

### `embedding_output`

Occurrences: 3

Context: ..._shape, dtype=torch.long, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_deberta.py_docs.md)

### `embedding_size`

Occurrences: 14

Context: ...= getattr(config, "pad_token_id", 0)         self.embedding_size = getattr(config, "embedding_size", config.hidden...

[View in documentation](modeling_deberta.py_docs.md)

### `encoded_layers`

Occurrences: 5

Context: ...       return_dict=return_dict,         )         encoded_layers = encoder_outputs[1]          if self.z_steps > 1...

[View in documentation](modeling_deberta.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          encoder_layer = outputs[0]         pooled_output = self.pooler(...

[View in documentation](modeling_deberta.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...  inputs_embeds=inputs_embeds,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_deberta.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_deberta.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_deberta.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_deberta.py_docs.md)

### `extended_attention_mask`

Occurrences: 3

Context: ...        if attention_mask.dim() <= 2:             extended_attention_mask = attention_mask.unsqueeze(1).unsqueeze(2)       ...

[View in documentation](modeling_deberta.py_docs.md)

### `forward`

Occurrences: 20

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_type = hidden...

[View in documentation](modeling_deberta.py_docs.md)

### `get_attention_mask`

Occurrences: 3

Context: ... else None         return rel_embeddings      def get_attention_mask(self, attention_mask):         if attention_mask....

[View in documentation](modeling_deberta.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_deberta.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_deberta import DebertaConfig   logger = logging.get_logger(__name__)   class DebertaLayerNorm(nn.Module):   ...

[View in documentation](modeling_deberta.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         if self.legacy:             return...

[View in documentation](modeling_deberta.py_docs.md)

### `get_rel_embedding`

Occurrences: 3

Context: ...     self.gradient_checkpointing = False      def get_rel_embedding(self):         rel_embeddings = self.rel_embeddin...

[View in documentation](modeling_deberta.py_docs.md)

### `get_rel_pos`

Occurrences: 3

Context: ...queeze(1)          return attention_mask      def get_rel_pos(self, hidden_states, query_states=None, relative_...

[View in documentation](modeling_deberta.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...e_positions * 2, config.hidden_size)         self.gradient_checkpointing = False      def get_rel_embedding(self):        ...

[View in documentation](modeling_deberta.py_docs.md)

### `head_logits_proj`

Occurrences: 4

Context: ...)          if self.talking_head:             self.head_logits_proj = nn.Linear(config.num_attention_heads, config.nu...

[View in documentation](modeling_deberta.py_docs.md)

### `head_weights_proj`

Occurrences: 4

Context: ...num_attention_heads, bias=False)             self.head_weights_proj = nn.Linear(config.num_attention_heads, config.nu...

[View in documentation](modeling_deberta.py_docs.md)

### `hidden_act`

Occurrences: 9

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_deberta.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states, input_tens...

[View in documentation](modeling_deberta.py_docs.md)

### `hidden_size`

Occurrences: 27

Context: ....__init__()         self.dense = nn.Linear(config.hidden_size, config.hidden_size)         self.LayerNorm = Deb...

[View in documentation](modeling_deberta.py_docs.md)

### `hidden_states`

Occurrences: 96

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_type = hidden_states.dtype       ...

[View in documentation](modeling_deberta.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_deberta.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_deberta.py_docs.md)

### `in_proj`

Occurrences: 3

Context: ...ion_heads * self.attention_head_size         self.in_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_deberta.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_deberta.py_docs.md)

### `input_ids`

Occurrences: 24

Context: ...persistent=False         )      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, mas...

[View in documentation](modeling_deberta.py_docs.md)

### `input_shape`

Occurrences: 8

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_deberta.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...opout_prob)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dense(hidden_state...

[View in documentation](modeling_deberta.py_docs.md)

### `input_type`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_type = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_deberta.py_docs.md)

### `inputs_embeds`

Occurrences: 27

Context: ...oken_type_ids=None, position_ids=None, mask=None, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_deberta.py_docs.md)

### `instance`

Occurrences: 1

Context: ... config (`str`):             A model config class instance with the configuration to build a new model. The ...

[View in documentation](modeling_deberta.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_deberta.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ... rel_embeddings=rel_embeddings,         )         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_deberta.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_deberta.py_docs.md)

### `k_ids`

Occurrences: 2

Context: ... dtype=torch.long, device=query_layer.device)     k_ids = torch.arange(key_size, dtype=torch.long, device...

[View in documentation](modeling_deberta.py_docs.md)

### `key_layer`

Occurrences: 28

Context: ...t.script def build_relative_position(query_layer, key_layer):     """     Build relative position according t...

[View in documentation](modeling_deberta.py_docs.md)

### `key_size`

Occurrences: 5

Context: ...e position of key     \\(P_k\\) is range from (0, key_size), The relative positions from query to key is \\(...

[View in documentation](modeling_deberta.py_docs.md)

### `label_index`

Occurrences: 5

Context: ...== 1 or labels.size(-1) == 1:                     label_index = (labels >= 0).nonzero()                     lab...

[View in documentation](modeling_deberta.py_docs.md)

### `labeled_logits`

Occurrences: 2

Context: ... label_index.size(0) > 0:                         labeled_logits = torch.gather(                             logit...

[View in documentation](modeling_deberta.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=all_hidden_states, a...

[View in documentation](modeling_deberta.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...eddings = self.get_rel_embedding()         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_deberta.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm = DebertaLayerNorm(config.hidden_size, config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_deberta.py_docs.md)

### `layer_output`

Occurrences: 3

Context: ...put = self.intermediate(attention_output)         layer_output = self.output(intermediate_output, attention_outp...

[View in documentation](modeling_deberta.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ... config):         super().__init__()         self.lm_head = DebertaLMPredictionHead(config)      # note tha...

[View in documentation](modeling_deberta.py_docs.md)

### `lm_predictions`

Occurrences: 6

Context: ...     self._tied_weights_keys = {                 "lm_predictions.lm_head.weight": "deberta.embeddings.word_embeddi...

[View in documentation](modeling_deberta.py_docs.md)

### `log_softmax`

Occurrences: 2

Context: ...logits)                 else:                     log_softmax = nn.LogSoftmax(-1)                     loss = -(...

[View in documentation](modeling_deberta.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_deberta.py_docs.md)

### `loss_fn`

Occurrences: 2

Context: ...            # regression task                     loss_fn = nn.MSELoss()                     logits = logit...

[View in documentation](modeling_deberta.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ool()         attention_scores = attention_scores.masked_fill(~(attention_mask), torch.finfo(query_layer.dtype)...

[View in documentation](modeling_deberta.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...self.deberta.embeddings.word_embeddings)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_deberta.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...             self.max_relative_positions = config.max_position_embeddings             self.pos_dropout = nn.Dropout(config....

[View in documentation](modeling_deberta.py_docs.md)

### `max_relative_positions`

Occurrences: 17

Context: ...ery_layer: torch.Tensor, key_layer: torch.Tensor, max_relative_positions: int):     return torch.tensor(min(max(query_laye...

[View in documentation](modeling_deberta.py_docs.md)

### `modeling_bert`

Occurrences: 2

Context: ...t, None)   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Deberta class Deberta...

[View in documentation](modeling_deberta.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_deberta.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,...

[View in documentation](modeling_deberta.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_deberta.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...1))             elif self.config.problem_type == "multi_label_classification":                 loss_fct = BCEWithLogitsLoss() ...

[View in documentation](modeling_deberta.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (-1,)         conte...

[View in documentation](modeling_deberta.py_docs.md)

### `new_embeddings`

Occurrences: 9

Context: ...rd_embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings.word_embeddings = new_e...

[View in documentation](modeling_deberta.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...)      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (self.num_attention_heads, -1) ...

[View in documentation](modeling_deberta.py_docs.md)

### `next_kv`

Occurrences: 3

Context: ...ions = () if output_attentions else None          next_kv = hidden_states          rel_embeddings = self.ge...

[View in documentation](modeling_deberta.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_deberta.py_docs.md)

### `num_attention_heads`

Occurrences: 13

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0:             raise ValueError(              ...

[View in documentation](modeling_deberta.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...eList([DebertaLayer(config) for _ in range(config.num_hidden_layers)])         self.relative_attention = getattr(conf...

[View in documentation](modeling_deberta.py_docs.md)

### `num_labels`

Occurrences: 20

Context: ...onfig):         super().__init__(config)          num_labels = getattr(config, "num_labels", 2)         self.n...

[View in documentation](modeling_deberta.py_docs.md)

### `output_attentions`

Occurrences: 35

Context: ...or,         attention_mask: torch.Tensor,         output_attentions: bool = False,         query_states: Optional[tor...

[View in documentation](modeling_deberta.py_docs.md)

### `output_dim`

Occurrences: 4

Context: ...      return pooled_output      @property     def output_dim(self):         return self.config.hidden_size   @...

[View in documentation](modeling_deberta.py_docs.md)

### `output_hidden_states`

Occurrences: 23

Context: ...or,         attention_mask: torch.Tensor,         output_hidden_states: bool = True,         output_attentions: bool = F...

[View in documentation](modeling_deberta.py_docs.md)

### `p2c_dynamic_expand`

Occurrences: 2

Context: ..., relative_pos.size(-1)])   @torch.jit.script def p2c_dynamic_expand(c2p_pos, query_layer, key_layer):     return c2p_...

[View in documentation](modeling_deberta.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...self, config):         super().__init__()         pad_token_id = getattr(config, "pad_token_id", 0)         self...

[View in documentation](modeling_deberta.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...Embedding(config.vocab_size, self.embedding_size, padding_idx=pad_token_id)          self.position_biased_input...

[View in documentation](modeling_deberta.py_docs.md)

### `pooled_output`

Occurrences: 8

Context: ...ntext_token = self.dropout(context_token)         pooled_output = self.dense(context_token)         pooled_output...

[View in documentation](modeling_deberta.py_docs.md)

### `pooler_dropout`

Occurrences: 1

Context: ...en_size)         self.dropout = nn.Dropout(config.pooler_dropout)         self.config = config      def forward(se...

[View in documentation](modeling_deberta.py_docs.md)

### `pooler_hidden_act`

Occurrences: 1

Context: ...token)         pooled_output = ACT2FN[self.config.pooler_hidden_act](pooled_output)         return pooled_output     ...

[View in documentation](modeling_deberta.py_docs.md)

### `pooler_hidden_size`

Occurrences: 2

Context: ....__init__()         self.dense = nn.Linear(config.pooler_hidden_size, config.pooler_hidden_size)         self.dropout ...

[View in documentation](modeling_deberta.py_docs.md)

### `pos_att_type`

Occurrences: 8

Context: ....all_head_size), dtype=torch.float))         self.pos_att_type = config.pos_att_type if config.pos_att_type is n...

[View in documentation](modeling_deberta.py_docs.md)

### `pos_dropout`

Occurrences: 2

Context: ...= config.max_position_embeddings             self.pos_dropout = nn.Dropout(config.hidden_dropout_prob)         ...

[View in documentation](modeling_deberta.py_docs.md)

### `pos_dynamic_expand`

Occurrences: 2

Context: ...-2), key_layer.size(-2)])   @torch.jit.script def pos_dynamic_expand(pos_index, p2c_att, key_layer):     return pos_in...

[View in documentation](modeling_deberta.py_docs.md)

### `pos_index`

Occurrences: 5

Context: ...(-2)])   @torch.jit.script def pos_dynamic_expand(pos_index, p2c_att, key_layer):     return pos_index.expand...

[View in documentation](modeling_deberta.py_docs.md)

### `pos_key_layer`

Occurrences: 4

Context: ...       if "c2p" in self.pos_att_type:             pos_key_layer = self.pos_proj(rel_embeddings)             pos_k...

[View in documentation](modeling_deberta.py_docs.md)

### `pos_proj`

Occurrences: 2

Context: ... "c2p" in self.pos_att_type:                 self.pos_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_deberta.py_docs.md)

### `pos_q_proj`

Occurrences: 2

Context: ... "p2c" in self.pos_att_type:                 self.pos_q_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_deberta.py_docs.md)

### `pos_query_layer`

Occurrences: 6

Context: ...       if "p2c" in self.pos_att_type:             pos_query_layer = self.pos_q_proj(rel_embeddings)             pos...

[View in documentation](modeling_deberta.py_docs.md)

### `position_biased_input`

Occurrences: 4

Context: ...ing_size, padding_idx=pad_token_id)          self.position_biased_input = getattr(config, "position_biased_input", True) ...

[View in documentation](modeling_deberta.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ... not self.position_biased_input:             self.position_embeddings = None         else:             self.position_em...

[View in documentation](modeling_deberta.py_docs.md)

### `position_ids`

Occurrences: 23

Context: ...out_prob)         self.config = config          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_deberta.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_deberta.py_docs.md)

### `prediction_scores`

Occurrences: 9

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_deberta.py_docs.md)

### `previous`

Occurrences: 1

Context: ...nput states to the module usually the output from previous layer, it will be the Q,K and V in               ...

[View in documentation](modeling_deberta.py_docs.md)

### `problem_type`

Occurrences: 4

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_deberta.py_docs.md)

### `q_bias`

Occurrences: 3

Context: ... self.all_head_size * 3, bias=False)         self.q_bias = nn.Parameter(torch.zeros((self.all_head_size), ...

[View in documentation](modeling_deberta.py_docs.md)

### `q_ids`

Occurrences: 2

Context: ...r.size(-2)     key_size = key_layer.size(-2)      q_ids = torch.arange(query_size, dtype=torch.long, devi...

[View in documentation](modeling_deberta.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ... self.deberta = DebertaModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_deberta.py_docs.md)

### `query`

Occurrences: 5

Context: ... """     Build relative position according to the query and key      We assume the absolute position of q...

[View in documentation](modeling_deberta.py_docs.md)

### `query_layer`

Occurrences: 39

Context: ...s   @torch.jit.script def build_relative_position(query_layer, key_layer):     """     Build relative position ...

[View in documentation](modeling_deberta.py_docs.md)

### `query_size`

Occurrences: 7

Context: ...ute position of query \\(P_q\\) is range from (0, query_size) and the absolute position of key     \\(P_k\\) i...

[View in documentation](modeling_deberta.py_docs.md)

### `query_states`

Occurrences: 27

Context: ...         output_attentions: bool = False,         query_states: Optional[torch.Tensor] = None,         relative_...

[View in documentation](modeling_deberta.py_docs.md)

### `r_pos`

Occurrences: 2

Context: ...e_sqrt(pos_query_layer, scale_factor)             r_pos = build_rpos(                 query_layer,       ...

[View in documentation](modeling_deberta.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_deberta.py_docs.md)

### `rel_att`

Occurrences: 4

Context: ...e_for_scores(self.v_bias[None, None, :])          rel_att: int = 0         # Take the dot product between "...

[View in documentation](modeling_deberta.py_docs.md)

### `rel_embeddings`

Occurrences: 27

Context: ...ative_pos: Optional[torch.Tensor] = None,         rel_embeddings: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_deberta.py_docs.md)

### `rel_pos`

Occurrences: 2

Context: ...er.get_attention_mask(attention_mask)             rel_pos = self.encoder.get_rel_pos(embedding_output)     ...

[View in documentation](modeling_deberta.py_docs.md)

### `rel_pos_ids`

Occurrences: 6

Context: ...e, dtype=torch.long, device=key_layer.device)     rel_pos_ids = q_ids[:, None] - k_ids.view(1, -1).repeat(query...

[View in documentation](modeling_deberta.py_docs.md)

### `relative_attention`

Occurrences: 9

Context: ...ig.pos_att_type is not None else []          self.relative_attention = getattr(config, "relative_attention", False)   ...

[View in documentation](modeling_deberta.py_docs.md)

### `relative_pos`

Occurrences: 44

Context: ...ript def c2p_dynamic_expand(c2p_pos, query_layer, relative_pos):     return c2p_pos.expand([query_layer.size(0),...

[View in documentation](modeling_deberta.py_docs.md)

### `return_dict`

Occurrences: 37

Context: ...y_states=None,         relative_pos=None,         return_dict: bool = True,     ):         attention_mask = sel...

[View in documentation](modeling_deberta.py_docs.md)

### `scale_factor`

Occurrences: 7

Context: ...t def scaled_size_sqrt(query_layer: torch.Tensor, scale_factor: int):     return torch.sqrt(torch.tensor(query_l...

[View in documentation](modeling_deberta.py_docs.md)

### `scaled_size_sqrt`

Occurrences: 3

Context: ... Full credits to @Szustarol @torch.jit.script def scaled_size_sqrt(query_layer: torch.Tensor, scale_factor: int):   ...

[View in documentation](modeling_deberta.py_docs.md)

### `self_output`

Occurrences: 2

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         self_output, att_matrix = self.self(             hidden_state...

[View in documentation](modeling_deberta.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_deberta.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_deberta.py_docs.md)

### `sequence_output`

Occurrences: 16

Context: ...     encoded_layers.append(query_states)          sequence_output = encoded_layers[-1]          if not return_dict:...

[View in documentation](modeling_deberta.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings.wo...

[View in documentation](modeling_deberta.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...return self.lm_predictions.lm_head.dense      def set_output_embeddings(self, new_embeddings):         if self.legacy:   ...

[View in documentation](modeling_deberta.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ...ls)             elif self.config.problem_type == "single_label_classification":                 loss_fct = CrossEntropyLoss()  ...

[View in documentation](modeling_deberta.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_deberta.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_deberta.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_deberta.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..._on_load_unexpected = ["position_embeddings"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_deberta.py_docs.md)

### `talking_head`

Occurrences: 3

Context: ...config, "relative_attention", False)         self.talking_head = getattr(config, "talking_head", False)         ...

[View in documentation](modeling_deberta.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_deberta.py_docs.md)

### `token_type_embeddings`

Occurrences: 6

Context: ...  if config.type_vocab_size > 0:             self.token_type_embeddings = nn.Embedding(config.type_vocab_size, self.embed...

[View in documentation](modeling_deberta.py_docs.md)

### `token_type_ids`

Occurrences: 21

Context: ...         )      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, mask=None, inputs_embeds...

[View in documentation](modeling_deberta.py_docs.md)

### `torch`

Occurrences: 123

Context: ...l."""  from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_deberta.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_deberta.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_deberta.py_docs.md)

### `transform_act_fn`

Occurrences: 6

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_deberta.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...  return (attention_output, None)   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Deberta class DebertaIntermediate(nn.M...

[View in documentation](modeling_deberta.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->LegacyDeberta class LegacyDebertaOnlyM...

[View in documentation](modeling_deberta.py_docs.md)

### `transpose_for_scores`

Occurrences: 7

Context: ...out(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (...

[View in documentation](modeling_deberta.py_docs.md)

### `type_vocab_size`

Occurrences: 2

Context: ...beddings, self.embedding_size)          if config.type_vocab_size > 0:             self.token_type_embeddings = nn....

[View in documentation](modeling_deberta.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r the License. """PyTorch DeBERTa model."""  from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_deberta.py_docs.md)

### `uneven_size_corrected`

Occurrences: 2

Context: ... max_relative_positions))   @torch.jit.script def uneven_size_corrected(p2c_att, query_layer: torch.Tensor, key_layer: to...

[View in documentation](modeling_deberta.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_deberta.py_docs.md)

### `v_bias`

Occurrences: 3

Context: ....all_head_size), dtype=torch.float))         self.v_bias = nn.Parameter(torch.zeros((self.all_head_size), ...

[View in documentation](modeling_deberta.py_docs.md)

### `value_layer`

Occurrences: 5

Context: ...size, dim=-1)             query_layer, key_layer, value_layer = self.transpose_for_scores(qp).chunk(3, dim=-1) ...

[View in documentation](modeling_deberta.py_docs.md)

### `variance_epsilon`

Occurrences: 2

Context: ...as = nn.Parameter(torch.zeros(size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_deberta.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, self.embedding_size, padding_idx=pad_token_id)  ...

[View in documentation](modeling_deberta.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_deberta.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_deberta.py_docs.md)

### `word_embeddings`

Occurrences: 11

Context: ...embedding_size", config.hidden_size)         self.word_embeddings = nn.Embedding(config.vocab_size, self.embedding_...

[View in documentation](modeling_deberta.py_docs.md)

### `z_steps`

Occurrences: 3

Context: ...elf.encoder = DebertaEncoder(config)         self.z_steps = 0         self.config = config         # Initia...

[View in documentation](modeling_deberta.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...    else:             position_embeddings = torch.zeros_like(inputs_embeds)          embeddings = inputs_embed...

[View in documentation](modeling_deberta.py_docs.md)

