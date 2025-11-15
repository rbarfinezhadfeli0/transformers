# Keywords: modeling_deberta_v2.py

**File**: `src/transformers/models/deberta_v2/modeling_deberta_v2.py`
**Keywords extracted**: 276

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss  from ... i...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `BertConfig`

Occurrences: 1

Context: ... new model. The schema is similar to             *BertConfig*, for more details, please refer [`DebertaV2Confi...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `BertEncoder`

Occurrences: 1

Context: ...lass DebertaV2Encoder(nn.Module):     """Modified BertEncoder with relative position bias support"""      def _...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->DebertaV2 class DebertaV2Intermediate(...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...ntion(Q,K,V)*              attention_mask (`torch.BoolTensor`):                 An attention mask matrix of sh...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `ContextPooler`

Occurrences: 4

Context: ...from transformers.models.deberta.modeling_deberta.ContextPooler class ContextPooler(nn.Module):     def __init__(...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `ConvLayer`

Occurrences: 2

Context: ...:             return (layer_output, None)   class ConvLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 7

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss  from ... import initializati...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaAttention`

Occurrences: 1

Context: ...from transformers.models.deberta.modeling_deberta.DebertaAttention with Deberta->DebertaV2 class DebertaV2Attention(...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaEmbeddings`

Occurrences: 1

Context: ...from transformers.models.deberta.modeling_deberta.DebertaEmbeddings with DebertaLayerNorm->LayerNorm,Deberta->Deberta...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaForQuestionAnswering`

Occurrences: 1

Context: ...from transformers.models.deberta.modeling_deberta.DebertaForQuestionAnswering.forward with Deberta->DebertaV2     def forward( ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaForSequenceClassification`

Occurrences: 1

Context: ...from transformers.models.deberta.modeling_deberta.DebertaForSequenceClassification.forward with Deberta->DebertaV2     def forward( ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaForTokenClassification`

Occurrences: 1

Context: ...from transformers.models.deberta.modeling_deberta.DebertaForTokenClassification with Deberta->DebertaV2 class DebertaV2ForTokenCl...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaLayer`

Occurrences: 1

Context: ...from transformers.models.deberta.modeling_deberta.DebertaLayer with Deberta->DebertaV2 class DebertaV2Layer(Grad...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaLayerNorm`

Occurrences: 3

Context: ...s.deberta.modeling_deberta.DebertaSelfOutput with DebertaLayerNorm->LayerNorm class DebertaV2SelfOutput(nn.Module): ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaModel`

Occurrences: 1

Context: ...from transformers.models.deberta.modeling_deberta.DebertaModel with Deberta->DebertaV2 class DebertaV2Model(Debe...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaOutput`

Occurrences: 1

Context: ...from transformers.models.deberta.modeling_deberta.DebertaOutput with DebertaLayerNorm->LayerNorm class DebertaV2O...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaSelfOutput`

Occurrences: 1

Context: ...from transformers.models.deberta.modeling_deberta.DebertaSelfOutput with DebertaLayerNorm->LayerNorm class DebertaV2S...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2Attention`

Occurrences: 2

Context: ...ta.DebertaAttention with Deberta->DebertaV2 class DebertaV2Attention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2Config`

Occurrences: 4

Context: ...ng, logging from .configuration_deberta_v2 import DebertaV2Config   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2Embeddings`

Occurrences: 2

Context: ...ertaLayerNorm->LayerNorm,Deberta->DebertaV2 class DebertaV2Embeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2Encoder`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class DebertaV2Encoder(nn.Module):     """Modified BertEncoder with rela...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2ForMaskedLM`

Occurrences: 2

Context: ... return prediction_scores   @auto_docstring class DebertaV2ForMaskedLM(DebertaV2PreTrainedModel):     _tied_weights_keys...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2ForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class DebertaV2ForMultipleChoice(DebertaV2PreTrainedModel):     def __init__(self,...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2ForQuestionAnswering`

Occurrences: 2

Context: ...puts.attentions         )   @auto_docstring class DebertaV2ForQuestionAnswering(DebertaV2PreTrainedModel):     def __init__(self,...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2ForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class DebertaV2ForSequenceClassification(DebertaV2PreTrainedModel):     def __init__(self,...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2ForTokenClassification`

Occurrences: 2

Context: ...TokenClassification with Deberta->DebertaV2 class DebertaV2ForTokenClassification(DebertaV2PreTrainedModel):     def __init__(self,...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2Intermediate`

Occurrences: 2

Context: ..._bert.BertIntermediate with Bert->DebertaV2 class DebertaV2Intermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2LMPredictionHead`

Occurrences: 3

Context: ...nstance(module, (LegacyDebertaV2LMPredictionHead, DebertaV2LMPredictionHead)):             init.zeros_(module.bias)   @auto_d...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2Layer`

Occurrences: 2

Context: ...eberta.DebertaLayer with Deberta->DebertaV2 class DebertaV2Layer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2Model`

Occurrences: 7

Context: ...eberta.DebertaModel with Deberta->DebertaV2 class DebertaV2Model(DebertaV2PreTrainedModel):     def __init__(self,...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2OnlyMLMHead`

Occurrences: 2

Context: ... + self.bias         return hidden_states   class DebertaV2OnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2Output`

Occurrences: 2

Context: ...ertaOutput with DebertaLayerNorm->LayerNorm class DebertaV2Output(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2PreTrainedModel`

Occurrences: 8

Context: ...=all_attentions         )   @auto_docstring class DebertaV2PreTrainedModel(PreTrainedModel):     config: DebertaV2Config    ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DebertaV2SelfOutput`

Occurrences: 2

Context: ...SelfOutput with DebertaLayerNorm->LayerNorm class DebertaV2SelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `DisentangledSelfAttention`

Occurrences: 2

Context: ...  )     else:         return relative_pos   class DisentangledSelfAttention(nn.Module):     """     Disentangled self-attenti...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...          Args:             hidden_states (`torch.FloatTensor`):                 Input states to the module usu...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `LayerNorm`

Occurrences: 25

Context: ...ch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `LegacyDebertaPredictionHeadTransform`

Occurrences: 1

Context: ...from transformers.models.deberta.modeling_deberta.LegacyDebertaPredictionHeadTransform with Deberta->DebertaV2 class LegacyDebertaV2Pred...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `LegacyDebertaV2LMPredictionHead`

Occurrences: 3

Context: ...it_weights(module)         if isinstance(module, (LegacyDebertaV2LMPredictionHead, DebertaV2LMPredictionHead)):             init.ze...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `LegacyDebertaV2OnlyMLMHead`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class LegacyDebertaV2OnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `LegacyDebertaV2PredictionHeadTransform`

Occurrences: 2

Context: ...ictionHeadTransform with Deberta->DebertaV2 class LegacyDebertaV2PredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `LogSoftmax`

Occurrences: 1

Context: ...       else:                     log_softmax = nn.LogSoftmax(-1)                     loss = -((log_softmax(log...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...sors will be created.      Return:         `torch.LongTensor`: A tensor with shape [1, query_size, key_size]  ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...      super().__init__()          self.layer = nn.ModuleList([DebertaV2Layer(config) for _ in range(config.num...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...rt (     BaseModelOutput,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `Optional`

Occurrences: 58

Context: ...ollections.abc import Sequence from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch DeBERTa-v2 model."""  from collections.abc import...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `Sequence`

Occurrences: 2

Context: ...DeBERTa-v2 model."""  from collections.abc import Sequence from typing import Optional, Union  import torch ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...onfig.num_attention_heads != 0:             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `__init__`

Occurrences: 42

Context: ...orm class DebertaV2SelfOutput(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_deberta_v2.py_docs.md)

### `abs_pos`

Occurrences: 3

Context: ...sign(relative_pos)     mid = bucket_size // 2     abs_pos = torch.where(         (relative_pos < mid) & (re...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...tates,) if output_hidden_states else None         all_attentions = () if output_attentions else None          next...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...on_head_size", _attention_head_size)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...dden_states, query_states, relative_pos)          all_hidden_states: Optional[tuple[torch.Tensor]] = (hidden_states,)...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `att_matrix`

Occurrences: 4

Context: ...or, Optional[torch.Tensor]]:         self_output, att_matrix = self.self(             hidden_states,          ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `att_span`

Occurrences: 6

Context: ... dim 2 or 3 or 4. {relative_pos.dim()}")          att_span = self.pos_ebd_size         relative_pos = relati...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `attention_head_size`

Occurrences: 3

Context: ...n_size // config.num_attention_heads         self.attention_head_size = getattr(config, "attention_head_size", _attenti...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `attention_heads`

Occurrences: 2

Context: ...pout_prob)      def transpose_for_scores(self, x, attention_heads) -> torch.Tensor:         new_x_shape = x.size()[...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `attention_mask`

Occurrences: 50

Context: ...ard(         self,         hidden_states,         attention_mask,         output_attentions=False,         query_s...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...             query_states = hidden_states         attention_output = self.output(self_output, query_states)         ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `attention_probs`

Occurrences: 7

Context: ...      # bsz x height x length x dimension         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x, attention...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `attention_scores`

Occurrences: 10

Context: ...aled_size_sqrt(query_layer, scale_factor)         attention_scores = torch.bmm(query_layer, key_layer.transpose(-1, ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...enumerate(self.layer):             output_states, attn_weights = layer_module(                 next_kv,         ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_deberta_v2 import De...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: DebertaV2Config     base_model_prefix = "deberta"     _keys_to_ignore_on_load_unexpecte...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `bucket_pos`

Occurrences: 2

Context: ...osition - 1) / mid)) * (mid - 1)) + mid     )     bucket_pos = torch.where(abs_pos <= mid, relative_pos.type_a...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `bucket_size`

Occurrences: 10

Context: ...script def make_log_bucket_position(relative_pos, bucket_size: int, max_position: int):     sign = torch.sign(r...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `build_relative_position`

Occurrences: 5

Context: ...pos), log_pos * sign)     return bucket_pos   def build_relative_position(query_layer, key_layer, bucket_size: int = -1, ma...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `build_rpos`

Occurrences: 2

Context: ...ch.float) * scale_factor)   @torch.jit.script def build_rpos(query_layer, key_layer, relative_pos, position_bu...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `c2p_dynamic_expand`

Occurrences: 2

Context: ...from transformers.models.deberta.modeling_deberta.c2p_dynamic_expand def c2p_dynamic_expand(c2p_pos, query_layer, rela...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `cls_dropout`

Occurrences: 2

Context: ..., num_labels)         drop_out = getattr(config, "cls_dropout", None)         drop_out = self.config.hidden_dro...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...he License. """PyTorch DeBERTa-v2 model."""  from collections.abc import Sequence from typing import Optional, Unio...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `context_layer`

Occurrences: 10

Context: ...ion_probs = self.dropout(attention_probs)         context_layer = torch.bmm(             attention_probs.view(-1,...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `context_token`

Occurrences: 4

Context: ...responding         # to the first token.          context_token = hidden_states[:, 0]         context_token = sel...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `conv_act`

Occurrences: 3

Context: ... = getattr(config, "conv_groups", 1)         self.conv_act = getattr(config, "conv_act", "tanh")         sel...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `conv_groups`

Occurrences: 1

Context: ...ernel_size", 3)         groups = getattr(config, "conv_groups", 1)         self.conv_act = getattr(config, "con...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `conv_kernel_size`

Occurrences: 2

Context: ...__init__()         kernel_size = getattr(config, "conv_kernel_size", 3)         groups = getattr(config, "conv_group...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...rn self.config.hidden_size   @auto_docstring(     custom_intro="""     DeBERTa Model transformer with a sequence...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `disentangled_attention_bias`

Occurrences: 2

Context: ...ropout(rel_embeddings)             rel_att = self.disentangled_attention_bias(                 query_layer, key_layer, relative...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `drop_out`

Occurrences: 10

Context: ...ifier = nn.Linear(output_dim, num_labels)         drop_out = getattr(config, "cls_dropout", None)         dr...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `elementwise_affine`

Occurrences: 2

Context: ...erNorm(config.hidden_size, config.layer_norm_eps, elementwise_affine=True)          self.conv = ConvLayer(config) if g...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `embed_proj`

Occurrences: 4

Context: ...ding_size != config.hidden_size:             self.embed_proj = nn.Linear(self.embedding_size, config.hidden_si...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `embedding_output`

Occurrences: 3

Context: ..._shape, dtype=torch.long, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `embedding_size`

Occurrences: 14

Context: ...= getattr(config, "pad_token_id", 0)         self.embedding_size = getattr(config, "embedding_size", config.hidden...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `encoded_layers`

Occurrences: 5

Context: ...       return_dict=return_dict,         )         encoded_layers = encoder_outputs[1]          if self.z_steps > 1...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `encoder_layer`

Occurrences: 4

Context: ...      return_dict=return_dict,         )          encoder_layer = outputs[0]         pooled_output = self.pooler(...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...  inputs_embeds=inputs_embeds,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `extended_attention_mask`

Occurrences: 3

Context: ...        if attention_mask.dim() <= 2:             extended_attention_mask = attention_mask.unsqueeze(1).unsqueeze(2)       ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...) if token_type_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... is not None else inputs_embeds.shape[1]          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `flat_position_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_position_ids = position_ids.view(-1, position_ids.size(-1)) if...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `flat_token_type_ids`

Occurrences: 2

Context: ...1)) if position_ids is not None else None         flat_token_type_ids = token_type_ids.view(-1, token_type_ids.size(-1)...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `forward`

Occurrences: 24

Context: ...= nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states, input_tensor):         hidde...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `get_attention_mask`

Occurrences: 3

Context: ...mbeddings)         return rel_embeddings      def get_attention_mask(self, attention_mask):         if attention_mask....

[View in documentation](modeling_deberta_v2.py_docs.md)

### `get_input_embeddings`

Occurrences: 5

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...erta_v2 import DebertaV2Config   logger = logging.get_logger(__name__)   # Copied from transformers.models.deb...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         if self.legacy:             return...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `get_rel_embedding`

Occurrences: 3

Context: ...     self.gradient_checkpointing = False      def get_rel_embedding(self):         rel_embeddings = self.rel_embeddin...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `get_rel_pos`

Occurrences: 3

Context: ...queeze(1)          return attention_mask      def get_rel_pos(self, hidden_states, query_states=None, relative_...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ..."conv_kernel_size", 0) > 0 else None         self.gradient_checkpointing = False      def get_rel_embedding(self):        ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `hidden_act`

Occurrences: 9

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 8

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states, input_tens...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `hidden_size`

Occurrences: 33

Context: ....__init__()         self.dense = nn.Linear(config.hidden_size, config.hidden_size)         self.LayerNorm = Lay...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `hidden_states`

Occurrences: 86

Context: ...onfig.hidden_dropout_prob)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dens...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sEntropyLoss, LayerNorm, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_deberta_v2.py_docs.md)

### `input_ids`

Occurrences: 31

Context: ...persistent=False         )      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, mas...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `input_mask`

Occurrences: 15

Context: ...def forward(self, hidden_states, residual_states, input_mask):         out = self.conv(hidden_states.permute(0...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `input_shape`

Occurrences: 8

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...opout_prob)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dense(hidden_state...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `inputs_embeds`

Occurrences: 34

Context: ...oken_type_ids=None, position_ids=None, mask=None, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `instance`

Occurrences: 1

Context: ...bertaV2Config`):             A model config class instance with the configuration to build a new model. The ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ... rel_embeddings=rel_embeddings,         )         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `k_ids`

Occurrences: 2

Context: ... dtype=torch.long, device=query_layer.device)     k_ids = torch.arange(key_size, dtype=torch.long, device...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...self, config):         super().__init__()         kernel_size = getattr(config, "conv_kernel_size", 3)         ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `key_layer`

Occurrences: 21

Context: ...et_pos   def build_relative_position(query_layer, key_layer, bucket_size: int = -1, max_position: int = -1): ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `key_proj`

Occurrences: 3

Context: ...size, self.all_head_size, bias=True)         self.key_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `key_size`

Occurrences: 5

Context: ...e position of key     \\(P_k\\) is range from (0, key_size), The relative positions from query to key is \\(...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `label_index`

Occurrences: 5

Context: ...== 1 or labels.size(-1) == 1:                     label_index = (labels >= 0).nonzero()                     lab...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `labeled_logits`

Occurrences: 2

Context: ... label_index.size(0) > 0:                         labeled_logits = torch.gather(                             logit...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=output_states, hidden_states=all_hidden_states, a...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...eddings = self.get_rel_embedding()         for i, layer_module in enumerate(self.layer):             output_stat...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...el_ebd", "none").lower().split("|")]          if "layer_norm" in self.norm_rel_ebd:             self.LayerNorm...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `layer_norm_eps`

Occurrences: 7

Context: ....LayerNorm = LayerNorm(config.hidden_size, config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `layer_norm_input`

Occurrences: 4

Context: ...ACT2FN[self.conv_act](self.dropout(out))          layer_norm_input = residual_states + out         output = self.Lay...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `layer_output`

Occurrences: 3

Context: ...put = self.intermediate(attention_output)         layer_output = self.output(intermediate_output, attention_outp...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ... config):         super().__init__()         self.lm_head = DebertaV2LMPredictionHead(config)      # note t...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `lm_predictions`

Occurrences: 6

Context: ...     self._tied_weights_keys = {                 "lm_predictions.lm_head.weight": "deberta.embeddings.word_embeddi...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `log_pos`

Occurrences: 3

Context: ..._pos),         torch.abs(relative_pos),     )     log_pos = (         torch.ceil(torch.log(abs_pos / mid) /...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `log_softmax`

Occurrences: 2

Context: ...logits)                 else:                     log_softmax = nn.LogSoftmax(-1)                     loss = -(...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `loss_fct`

Occurrences: 18

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `loss_fn`

Occurrences: 2

Context: ...            # regression task                     loss_fn = nn.MSELoss()                     logits = logit...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `make_log_bucket_position`

Occurrences: 2

Context: ...     return hidden_states   @torch.jit.script def make_log_bucket_position(relative_pos, bucket_size: int, max_position: int...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `mask_predictions`

Occurrences: 1

Context: ...    }     _keys_to_ignore_on_load_unexpected = [r"mask_predictions.*"]      def __init__(self, config):         supe...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ool()         attention_scores = attention_scores.masked_fill(~(attention_mask), torch.finfo(query_layer.dtype)...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...      rmask = (1 - input_mask).bool()         out.masked_fill_(rmask.unsqueeze(-1).expand(out.size()), 0)       ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...self.deberta.embeddings.word_embeddings)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `max_position`

Occurrences: 10

Context: ...g_bucket_position(relative_pos, bucket_size: int, max_position: int):     sign = torch.sign(relative_pos)     mi...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...             self.max_relative_positions = config.max_position_embeddings             self.pos_ebd_size = self.max_relative...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `max_relative_positions`

Occurrences: 19

Context: ..., key_layer, relative_pos, position_buckets: int, max_relative_positions: int):     if key_layer.size(-2) != query_layer.s...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...t, None)   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->DebertaV2 class Deber...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `modeling_deberta`

Occurrences: 15

Context: ...me__)   # Copied from transformers.models.deberta.modeling_deberta.DebertaSelfOutput with DebertaLayerNorm->LayerNor...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...1))             elif self.config.problem_type == "multi_label_classification":                 loss_fct = BCEWithLogitsLoss() ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...1, 3)             .contiguous()         )         new_context_layer_shape = context_layer.size()[:-2] + (-1,)         conte...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `new_embeddings`

Occurrences: 11

Context: ...rd_embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings.word_embeddings = new_e...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...elf, x, attention_heads) -> torch.Tensor:         new_x_shape = x.size()[:-1] + (attention_heads, -1)         x...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `next_kv`

Occurrences: 4

Context: ...ions = () if output_attentions else None          next_kv = hidden_states         rel_embeddings = self.get...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `norm_rel_ebd`

Occurrences: 4

Context: ...g(pos_ebd_size, config.hidden_size)          self.norm_rel_ebd = [x.strip() for x in getattr(config, "norm_rel_e...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 19

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0:             raise ValueError(              ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ... loss. Indices should be in `[0, ...,             num_choices-1]` where `num_choices` is the size of the second...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ist([DebertaV2Layer(config) for _ in range(config.num_hidden_layers)])         self.relative_attention = getattr(conf...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `num_labels`

Occurrences: 24

Context: ...onfig):         super().__init__(config)          num_labels = getattr(config, "num_labels", 2)         self.n...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `output_attentions`

Occurrences: 38

Context: ...   hidden_states,         attention_mask,         output_attentions=False,         query_states=None,         relativ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `output_dim`

Occurrences: 7

Context: ...      return pooled_output      @property     def output_dim(self):         return self.config.hidden_size   @...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...   hidden_states,         attention_mask,         output_hidden_states=True,         output_attentions=False,         qu...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `output_states`

Occurrences: 11

Context: ...nput)          if input_mask is None:             output_states = output         else:             if input_mask....

[View in documentation](modeling_deberta_v2.py_docs.md)

### `p2c_dynamic_expand`

Occurrences: 2

Context: ...from transformers.models.deberta.modeling_deberta.p2c_dynamic_expand def p2c_dynamic_expand(c2p_pos, query_layer, key_...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...self, config):         super().__init__()         pad_token_id = getattr(config, "pad_token_id", 0)         self...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...Embedding(config.vocab_size, self.embedding_size, padding_idx=pad_token_id)          self.position_biased_input...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pooled_output`

Occurrences: 12

Context: ...ntext_token = self.dropout(context_token)         pooled_output = self.dense(context_token)         pooled_output...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pooler_dropout`

Occurrences: 1

Context: ...en_size)         self.dropout = nn.Dropout(config.pooler_dropout)         self.config = config      def forward(se...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pooler_hidden_act`

Occurrences: 1

Context: ...token)         pooled_output = ACT2FN[self.config.pooler_hidden_act](pooled_output)         return pooled_output     ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pooler_hidden_size`

Occurrences: 2

Context: ....__init__()         self.dense = nn.Linear(config.pooler_hidden_size, config.pooler_hidden_size)         self.dropout ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pos_att_type`

Occurrences: 11

Context: ...attr(config, "share_att_key", False)         self.pos_att_type = config.pos_att_type if config.pos_att_type is n...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pos_dropout`

Occurrences: 2

Context: ...bd_size = self.position_buckets              self.pos_dropout = nn.Dropout(config.hidden_dropout_prob)         ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pos_dynamic_expand`

Occurrences: 2

Context: ...from transformers.models.deberta.modeling_deberta.pos_dynamic_expand def pos_dynamic_expand(pos_index, p2c_att, key_la...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pos_ebd_size`

Occurrences: 6

Context: ...= config.max_position_embeddings             self.pos_ebd_size = self.max_relative_positions             if self...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pos_index`

Occurrences: 3

Context: ...deberta.pos_dynamic_expand def pos_dynamic_expand(pos_index, p2c_att, key_layer):     return pos_index.expand...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pos_key_layer`

Occurrences: 4

Context: ...0) // self.num_attention_heads, 1, 1)             pos_key_layer = self.transpose_for_scores(self.key_proj(rel_emb...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pos_key_proj`

Occurrences: 2

Context: ...p" in self.pos_att_type:                     self.pos_key_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pos_query_layer`

Occurrences: 4

Context: ...eze(0)         if self.share_att_key:             pos_query_layer = self.transpose_for_scores(                 self...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `pos_query_proj`

Occurrences: 2

Context: ...c" in self.pos_att_type:                     self.pos_query_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `position_biased_input`

Occurrences: 4

Context: ...ing_size, padding_idx=pad_token_id)          self.position_biased_input = getattr(config, "position_biased_input", True) ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `position_buckets`

Occurrences: 14

Context: ... build_rpos(query_layer, key_layer, relative_pos, position_buckets: int, max_relative_positions: int):     if key_la...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ... not self.position_biased_input:             self.position_embeddings = None         else:             self.position_em...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `position_ids`

Occurrences: 28

Context: ...out_prob)         self.config = config          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `prediction_scores`

Occurrences: 9

Context: ...      def forward(self, sequence_output):         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `previous`

Occurrences: 1

Context: ...nput states to the module usually the output from previous layer, it will be the Q,K and V in               ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `problem_type`

Occurrences: 4

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `q_ids`

Occurrences: 2

Context: ...r.size(-2)     key_size = key_layer.size(-2)      q_ids = torch.arange(query_size, dtype=torch.long, devi...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...elf.deberta = DebertaV2Model(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `query`

Occurrences: 6

Context: ... """     Build relative position according to the query and key      We assume the absolute position of q...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `query_layer`

Occurrences: 32

Context: ...  return bucket_pos   def build_relative_position(query_layer, key_layer, bucket_size: int = -1, max_position: ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `query_proj`

Occurrences: 3

Context: ...ion_heads * self.attention_head_size         self.query_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `query_size`

Occurrences: 6

Context: ...ute position of query \\(P_q\\) is range from (0, query_size) and the absolute position of key     \\(P_k\\) i...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `query_states`

Occurrences: 28

Context: ...on_mask,         output_attentions=False,         query_states=None,         relative_pos=None,         rel_embe...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `r_pos`

Occurrences: 2

Context: ...e_sqrt(pos_query_layer, scale_factor)             r_pos = build_rpos(                 query_layer,       ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_deberta_v2.py_docs.md)

### `rel_att`

Occurrences: 4

Context: ...idden_states), self.num_attention_heads)          rel_att = None         # Take the dot product between "qu...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `rel_embeddings`

Occurrences: 31

Context: ...y_states=None,         relative_pos=None,         rel_embeddings=None,     ):         """         Call the module ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `rel_pos`

Occurrences: 2

Context: ...er.get_attention_mask(attention_mask)             rel_pos = self.encoder.get_rel_pos(embedding_output)     ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `rel_pos_ids`

Occurrences: 10

Context: ...e, dtype=torch.long, device=key_layer.device)     rel_pos_ids = q_ids[:, None] - k_ids[None, :]     if bucket_s...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `relative_attention`

Occurrences: 9

Context: ...fig.pos_att_type is not None else []         self.relative_attention = getattr(config, "relative_attention", False)   ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `relative_pos`

Occurrences: 47

Context: ...   @torch.jit.script def make_log_bucket_position(relative_pos, bucket_size: int, max_position: int):     sign =...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `residual_states`

Occurrences: 2

Context: ...ig = config      def forward(self, hidden_states, residual_states, input_mask):         out = self.conv(hidden_stat...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...y_states=None,         relative_pos=None,         return_dict=True,     ):         if attention_mask.dim() <= 2...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `scale_factor`

Occurrences: 10

Context: ...t def scaled_size_sqrt(query_layer: torch.Tensor, scale_factor: int):     return torch.sqrt(torch.tensor(query_l...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `scaled_size_sqrt`

Occurrences: 4

Context: ...-2), key_layer.size(-2)))   @torch.jit.script def scaled_size_sqrt(query_layer: torch.Tensor, scale_factor: int):   ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `self_output`

Occurrences: 2

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         self_output, att_matrix = self.self(             hidden_state...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `sequence_output`

Occurrences: 16

Context: ...     encoded_layers.append(query_states)          sequence_output = encoded_layers[-1]          if not return_dict:...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `set_input_embeddings`

Occurrences: 5

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, new_embeddings):         self.embeddings.wo...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...return self.lm_predictions.lm_head.dense      def set_output_embeddings(self, new_embeddings):         if self.legacy:   ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `share_att_key`

Occurrences: 4

Context: ...ize, self.all_head_size, bias=True)          self.share_att_key = getattr(config, "share_att_key", False)        ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ...ls)             elif self.config.problem_type == "single_label_classification":                 loss_fct = CrossEntropyLoss()  ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..._on_load_unexpected = ["position_embeddings"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `token_type_embeddings`

Occurrences: 6

Context: ...  if config.type_vocab_size > 0:             self.token_type_embeddings = nn.Embedding(config.type_vocab_size, self.embed...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `token_type_ids`

Occurrences: 26

Context: ...         )      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, mask=None, inputs_embeds...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `torch`

Occurrences: 106

Context: ...quence from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, Layer...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transform_act_fn`

Occurrences: 6

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...  return (attention_output, None)   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->DebertaV2 class DebertaV2Intermediate(...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.ContextPooler`

Occurrences: 1

Context: ...ons=outputs.attentions,         )   # Copied from transformers.models.deberta.modeling_deberta.ContextPooler class ContextPooler(nn.Module):     def __init__(...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.DebertaAttention`

Occurrences: 1

Context: ..._att.dtype)          return score   # Copied from transformers.models.deberta.modeling_deberta.DebertaAttention with Deberta->DebertaV2 class DebertaV2Attention(...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.DebertaEmbeddings`

Occurrences: 1

Context: ...ask          return output_states   # Copied from transformers.models.deberta.modeling_deberta.DebertaEmbeddings with DebertaLayerNorm->LayerNorm,Deberta->Deberta...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.DebertaForMaskedLM.forward`

Occurrences: 1

Context: ...dings.bias      @auto_docstring     # Copied from transformers.models.deberta.modeling_deberta.DebertaForMaskedLM.forward with Deberta->DebertaV2     def forward(         ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.DebertaForQuestionAnswering.forward`

Occurrences: 1

Context: ...ost_init()      @auto_docstring     # Copied from transformers.models.deberta.modeling_deberta.DebertaForQuestionAnswering.forward with Deberta->DebertaV2     def forward(         ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.DebertaForSequenceClassification.forward`

Occurrences: 1

Context: ...mbeddings)      @auto_docstring     # Copied from transformers.models.deberta.modeling_deberta.DebertaForSequenceClassification.forward with Deberta->DebertaV2     def forward(         ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.DebertaForTokenClassification`

Occurrences: 1

Context: ...entions         )   @auto_docstring # Copied from transformers.models.deberta.modeling_deberta.DebertaForTokenClassification with Deberta->DebertaV2 class DebertaV2ForTokenCl...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.DebertaLayer`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.deberta.modeling_deberta.DebertaLayer with Deberta->DebertaV2 class DebertaV2Layer(Grad...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.DebertaModel`

Occurrences: 1

Context: ...ros_(module.bias)   @auto_docstring # Copied from transformers.models.deberta.modeling_deberta.DebertaModel with Deberta->DebertaV2 class DebertaV2Model(Debe...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.DebertaOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.deberta.modeling_deberta.DebertaOutput with DebertaLayerNorm->LayerNorm class DebertaV2O...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.DebertaSelfOutput`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.deberta.modeling_deberta.DebertaSelfOutput with DebertaLayerNorm->LayerNorm class DebertaV2S...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.LegacyDebertaPredictionHeadTransform`

Occurrences: 1

Context: ...der_outputs.attentions,         )   # Copied from transformers.models.deberta.modeling_deberta.LegacyDebertaPredictionHeadTransform with Deberta->DebertaV2 class LegacyDebertaV2Pred...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.c2p_dynamic_expand`

Occurrences: 1

Context: ...urn rel_pos_ids   @torch.jit.script # Copied from transformers.models.deberta.modeling_deberta.c2p_dynamic_expand def c2p_dynamic_expand(c2p_pos, query_layer, rela...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.p2c_dynamic_expand`

Occurrences: 1

Context: ..._pos.size(-1)])   @torch.jit.script # Copied from transformers.models.deberta.modeling_deberta.p2c_dynamic_expand def p2c_dynamic_expand(c2p_pos, query_layer, key_...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transformers.models.deberta.modeling_deberta.pos_dynamic_expand`

Occurrences: 1

Context: ...ayer.size(-2)])   @torch.jit.script # Copied from transformers.models.deberta.modeling_deberta.pos_dynamic_expand def pos_dynamic_expand(pos_index, p2c_att, key_la...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `transpose_for_scores`

Occurrences: 8

Context: ...out(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x, attention_heads) -> torch.Tensor:       ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...lative_pos > -mid),         torch.tensor(mid - 1).type_as(relative_pos),         torch.abs(relative_pos),  ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `type_vocab_size`

Occurrences: 2

Context: ...beddings, self.embedding_size)          if config.type_vocab_size > 0:             self.token_type_embeddings = nn....

[View in documentation](modeling_deberta_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Sequence from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...hidden_states), self.num_attention_heads)         value_layer = self.transpose_for_scores(self.value_proj(hidde...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `value_proj`

Occurrences: 2

Context: ...size, self.all_head_size, bias=True)         self.value_proj = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, self.embedding_size, padding_idx=pad_token_id)  ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `word_embeddings`

Occurrences: 11

Context: ...embedding_size", config.hidden_size)         self.word_embeddings = nn.Embedding(config.vocab_size, self.embedding_...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `z_steps`

Occurrences: 3

Context: ...f.encoder = DebertaV2Encoder(config)         self.z_steps = 0         self.config = config         # Initia...

[View in documentation](modeling_deberta_v2.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...    else:             position_embeddings = torch.zeros_like(inputs_embeds)          embeddings = inputs_embed...

[View in documentation](modeling_deberta_v2.py_docs.md)

