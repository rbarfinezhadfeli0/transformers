# Keywords: modeling_luke.py

**File**: `src/transformers/models/luke/modeling_luke.py`
**Keywords extracted**: 262

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN, gelu from ...modeling_layers import GradientChec...

[View in documentation](modeling_luke.py_docs.md)

### `AutoTokenizer`

Occurrences: 18

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_luke.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_luke.py_docs.md)

### `BaseLukeModelOutput`

Occurrences: 2

Context: ...ial hidden states and attentions.     """ ) class BaseLukeModelOutput(BaseModelOutput):     r"""     entity_last_hidden...

[View in documentation](modeling_luke.py_docs.md)

### `BaseLukeModelOutputWithPooling`

Occurrences: 3

Context: ...ss for outputs of the LUKE model.     """ ) class BaseLukeModelOutputWithPooling(BaseModelOutputWithPooling):     r"""     pooler_...

[View in documentation](modeling_luke.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_util...

[View in documentation](modeling_luke.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 2

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_luke.py_docs.md)

### `BertEmbeddings`

Occurrences: 1

Context: ...ss LukeEmbeddings(nn.Module):     """     Same as BertEmbeddings with a tiny tweak for positional embeddings index...

[View in documentation](modeling_luke.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class LukeIntermediate(nn.Module):     def __init...

[View in documentation](modeling_luke.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ...th, get the output. LukeModel outputs the same as BertModel, namely sequence_output of shape (batch_size, seq...

[View in documentation](modeling_luke.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput class LukeOutput(nn.Module):     def __init__(sel...

[View in documentation](modeling_luke.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler class LukePooler(nn.Module):     def __init__(sel...

[View in documentation](modeling_luke.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput class LukeSelfOutput(nn.Module):     def __init__...

[View in documentation](modeling_luke.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_luke.py_docs.md)

### `EntityClassificationOutput`

Occurrences: 3

Context: ... of entity classification models.     """ ) class EntityClassificationOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_luke.py_docs.md)

### `EntityPairClassificationOutput`

Occurrences: 3

Context: ...ntity pair classification models.     """ ) class EntityPairClassificationOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_luke.py_docs.md)

### `EntityPredictionHead`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EntityPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_luke.py_docs.md)

### `EntityPredictionHeadTransform`

Occurrences: 2

Context: ...oled_output)         return pooled_output   class EntityPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_luke.py_docs.md)

### `EntitySpanClassificationOutput`

Occurrences: 3

Context: ...ntity span classification models.     """ ) class EntitySpanClassificationOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_luke.py_docs.md)

### `FloatTensor`

Occurrences: 129

Context: ...tWithPooling):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         L...

[View in documentation](modeling_luke.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...mport ACT2FN, gelu from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_luke.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright Studio Ousia and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_luke.py_docs.md)

### `LayerNorm`

Occurrences: 17

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_luke.py_docs.md)

### `LongTensor`

Occurrences: 110

Context: ... forward(         self,         entity_ids: torch.LongTensor,         position_ids: torch.LongTensor,         ...

[View in documentation](modeling_luke.py_docs.md)

### `LukeAttention`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class LukeAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_luke.py_docs.md)

### `LukeConfig`

Occurrences: 4

Context: ...ocstring, logging from .configuration_luke import LukeConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_luke.py_docs.md)

### `LukeEmbeddings`

Occurrences: 2

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class LukeEmbeddings(nn.Module):     """     Same as BertEmbeddings wi...

[View in documentation](modeling_luke.py_docs.md)

### `LukeEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class LukeEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_luke.py_docs.md)

### `LukeEntityEmbeddings`

Occurrences: 3

Context: ...tion_ids.unsqueeze(0).expand(input_shape)   class LukeEntityEmbeddings(nn.Module):     def __init__(self, config: LukeCo...

[View in documentation](modeling_luke.py_docs.md)

### `LukeForEntityClassification`

Occurrences: 4

Context: ...ation tasks, such as Open Entity.     """ ) class LukeForEntityClassification(LukePreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_luke.py_docs.md)

### `LukeForEntityPairClassification`

Occurrences: 4

Context: ...sification tasks, such as TACRED.     """ ) class LukeForEntityPairClassification(LukePreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_luke.py_docs.md)

### `LukeForEntitySpanClassification`

Occurrences: 5

Context: ...such as named entity recognition.     """ ) class LukeForEntitySpanClassification(LukePreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_luke.py_docs.md)

### `LukeForMaskedLM`

Occurrences: 2

Context: ...and     masked entity prediction.     """ ) class LukeForMaskedLM(LukePreTrainedModel):     _tied_weights_keys = { ...

[View in documentation](modeling_luke.py_docs.md)

### `LukeForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class LukeForMultipleChoice(LukePreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_luke.py_docs.md)

### `LukeForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class LukeForQuestionAnswering(LukePreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_luke.py_docs.md)

### `LukeForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class LukeForSequenceClassification(LukePreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_luke.py_docs.md)

### `LukeForTokenClassification`

Occurrences: 2

Context: ...ore suitable than this     class.     """ ) class LukeForTokenClassification(LukePreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_luke.py_docs.md)

### `LukeIntermediate`

Occurrences: 2

Context: ....models.bert.modeling_bert.BertIntermediate class LukeIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_luke.py_docs.md)

### `LukeLMHead`

Occurrences: 2

Context: ...dels.roberta.modeling_roberta.RobertaLMHead class LukeLMHead(nn.Module):     """Roberta Head for masked langua...

[View in documentation](modeling_luke.py_docs.md)

### `LukeLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class LukeLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_luke.py_docs.md)

### `LukeMaskedLMOutput`

Occurrences: 3

Context: ...ial hidden states and attentions.     """ ) class LukeMaskedLMOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_luke.py_docs.md)

### `LukeModel`

Occurrences: 14

Context: ... attention mask is (precomputed for all layers in LukeModel forward() function)             attention_scores ...

[View in documentation](modeling_luke.py_docs.md)

### `LukeMultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputs of multiple choice models.     """ ) class LukeMultipleChoiceModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_luke.py_docs.md)

### `LukeOutput`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertOutput class LukeOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_luke.py_docs.md)

### `LukePooler`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertPooler class LukePooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_luke.py_docs.md)

### `LukePreTrainedModel`

Occurrences: 11

Context: ...     return hidden_states   @auto_docstring class LukePreTrainedModel(PreTrainedModel):     config: LukeConfig     base...

[View in documentation](modeling_luke.py_docs.md)

### `LukeQuestionAnsweringModelOutput`

Occurrences: 3

Context: ...uts of question answering models.     """ ) class LukeQuestionAnsweringModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_luke.py_docs.md)

### `LukeSelfAttention`

Occurrences: 2

Context: ...ut(embeddings)          return embeddings   class LukeSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_luke.py_docs.md)

### `LukeSelfOutput`

Occurrences: 2

Context: ...rs.models.bert.modeling_bert.BertSelfOutput class LukeSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_luke.py_docs.md)

### `LukeSequenceClassifierOutput`

Occurrences: 3

Context: ...f sentence classification models.     """ ) class LukeSequenceClassifierOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_luke.py_docs.md)

### `LukeTokenClassifierOutput`

Occurrences: 3

Context: ...s of token classification models.     """ ) class LukeTokenClassifierOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_luke.py_docs.md)

### `ModelOutput`

Occurrences: 9

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_luke...

[View in documentation](modeling_luke.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([LukeLayer(config) for _ in range(config.num_hidd...

[View in documentation](modeling_luke.py_docs.md)

### `Optional`

Occurrences: 171

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_luke.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...elOutputWithPooling from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_luke.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 20

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_luke.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch LUKE model."""  import math from dataclasses impo...

[View in documentation](modeling_luke.py_docs.md)

### `SoftMax`

Occurrences: 8

Context: ...ing head (scores for each vocabulary token before SoftMax).     entity_logits (`torch.FloatTensor` of shape...

[View in documentation](modeling_luke.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size {config.hidden...

[View in documentation](modeling_luke.py_docs.md)

### `__init__`

Occurrences: 44

Context: ... positional embeddings indexing.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_luke.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...eEntityEmbeddings"]      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_luke.py_docs.md)

### `add_pooling_layer`

Occurrences: 5

Context: ...odel):     def __init__(self, config: LukeConfig, add_pooling_layer: bool = True):         r"""         add_pooling_l...

[View in documentation](modeling_luke.py_docs.md)

### `add_prefix_space`

Occurrences: 2

Context: ...ding = tokenizer(text, entity_spans=entity_spans, add_prefix_space=True, return_tensors="pt")         >>> outputs = ...

[View in documentation](modeling_luke.py_docs.md)

### `all_entity_hidden_states`

Occurrences: 7

Context: ...es = () if output_hidden_states else None         all_entity_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_luke.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_luke.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_luke.py_docs.md)

### `all_word_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_word_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_luke.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_luke.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_luke.py_docs.md)

### `attention_mask`

Occurrences: 53

Context: ...den_states,         entity_hidden_states,         attention_mask=None,         output_attentions=False,     ):    ...

[View in documentation](modeling_luke.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...en_states, entity_hidden_states], dim=1)          attention_output = self.output(concat_self_outputs, concat_hidden_...

[View in documentation](modeling_luke.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_luke.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x):         ...

[View in documentation](modeling_luke.py_docs.md)

### `attention_scores`

Occurrences: 7

Context: ...scores, e2e_attention_scores], dim=3)             attention_scores = torch.cat([word_attention_scores, entity_attent...

[View in documentation](modeling_luke.py_docs.md)

### `auto_docstring`

Occurrences: 30

Context: ...king_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_luke import LukeConf...

[View in documentation](modeling_luke.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: LukeConfig     base_model_prefix = "luke"     supports_gradient_checkpointing = Tr...

[View in documentation](modeling_luke.py_docs.md)

### `batch_size`

Occurrences: 83

Context: ...    pooler_output (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         Last layer hidden-state ...

[View in documentation](modeling_luke.py_docs.md)

### `binary_cross_entropy_with_logits`

Occurrences: 3

Context: ...       else:                 loss = nn.functional.binary_cross_entropy_with_logits(logits.view(-1), labels.view(-1).type_as(logits))...

[View in documentation](modeling_luke.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_luke.py_docs.md)

### `cities_of_residence`

Occurrences: 1

Context: ...redicted_class_idx])         Predicted class: per:cities_of_residence         ```"""         return_dict = return_dict ...

[View in documentation](modeling_luke.py_docs.md)

### `classifier_dropout`

Occurrences: 6

Context: ...    self.dropout = nn.Dropout(             config.classifier_dropout if config.classifier_dropout is not None else con...

[View in documentation](modeling_luke.py_docs.md)

### `concat_attention_output`

Occurrences: 3

Context: ...     if entity_hidden_states is None:             concat_attention_output = self_attention_outputs[0]         else:        ...

[View in documentation](modeling_luke.py_docs.md)

### `concat_hidden_states`

Occurrences: 8

Context: ...     if entity_hidden_states is None:             concat_hidden_states = word_hidden_states         else:             co...

[View in documentation](modeling_luke.py_docs.md)

### `concat_self_outputs`

Occurrences: 3

Context: ...     if entity_hidden_states is None:             concat_self_outputs = self_outputs[0]             concat_hidden_state...

[View in documentation](modeling_luke.py_docs.md)

### `configuration_luke`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_luke import LukeConfig   logger = logging.get_logger(_...

[View in documentation](modeling_luke.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_luke.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...ens remain padded.                 position_ids = create_position_ids_from_input_ids(input_ids, self.padding_idx).to(input_ids.device)...

[View in documentation](modeling_luke.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds)          if input_ids is not None:...

[View in documentation](modeling_luke.py_docs.md)

### `cross_entropy`

Occurrences: 3

Context: ...s.ndim == 1:                 loss = nn.functional.cross_entropy(logits, labels)             else:                ...

[View in documentation](modeling_luke.py_docs.md)

### `custom_intro`

Occurrences: 17

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for outputs of the LUKE model....

[View in documentation](modeling_luke.py_docs.md)

### `dataclass`

Occurrences: 11

Context: ...KE model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_luke.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ense. """PyTorch LUKE model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_luke.py_docs.md)

### `embedding_dim`

Occurrences: 1

Context: ...ance(module, nn.Embedding):             if module.embedding_dim == 1:  # embedding for bias parameters           ...

[View in documentation](modeling_luke.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_luke.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ...Fourth, send embeddings through the model         encoder_outputs = self.encoder(             word_embedding_output...

[View in documentation](modeling_luke.py_docs.md)

### `end_logits`

Occurrences: 8

Context: ...rt_logits: Optional[torch.FloatTensor] = None     end_logits: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_luke.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_luke.py_docs.md)

### `end_pos`

Occurrences: 2

Context: ...merate(word_start_positions):         ...     for end_pos in word_end_positions[i:]:         ...         en...

[View in documentation](modeling_luke.py_docs.md)

### `end_positions`

Occurrences: 7

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_luke.py_docs.md)

### `end_states`

Occurrences: 2

Context: ...ions.to(outputs.last_hidden_state.device)         end_states = torch.gather(outputs.last_hidden_state, -2, ent...

[View in documentation](modeling_luke.py_docs.md)

### `entity_attention_mask`

Occurrences: 45

Context: ...y_ids: Optional[torch.LongTensor] = None,         entity_attention_mask: Optional[torch.FloatTensor] = None,         enti...

[View in documentation](modeling_luke.py_docs.md)

### `entity_attention_output`

Occurrences: 3

Context: ...     if entity_hidden_states is None:             entity_attention_output = None         else:             entity_attention...

[View in documentation](modeling_luke.py_docs.md)

### `entity_attention_scores`

Occurrences: 2

Context: ...scores, w2e_attention_scores], dim=3)             entity_attention_scores = torch.cat([e2w_attention_scores, e2e_attention_...

[View in documentation](modeling_luke.py_docs.md)

### `entity_emb_size`

Occurrences: 7

Context: ...s = nn.Embedding(config.entity_vocab_size, config.entity_emb_size, padding_idx=0)         if config.entity_emb_size...

[View in documentation](modeling_luke.py_docs.md)

### `entity_embedding_dense`

Occurrences: 2

Context: ..._emb_size != config.hidden_size:             self.entity_embedding_dense = nn.Linear(config.entity_emb_size, config.hidden...

[View in documentation](modeling_luke.py_docs.md)

### `entity_embedding_output`

Occurrences: 3

Context: ...ddings         if entity_ids is None:             entity_embedding_output = None         else:             entity_embedding...

[View in documentation](modeling_luke.py_docs.md)

### `entity_embeddings`

Occurrences: 14

Context: ...it__()         self.config = config          self.entity_embeddings = nn.Embedding(config.entity_vocab_size, config.e...

[View in documentation](modeling_luke.py_docs.md)

### `entity_end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         entity_end_positions: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_luke.py_docs.md)

### `entity_hidden_states`

Occurrences: 71

Context: ...at the output of the last layer of the model.     entity_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_luke.py_docs.md)

### `entity_ids`

Occurrences: 45

Context: ...out_prob)      def forward(         self,         entity_ids: torch.LongTensor,         position_ids: torch.Lo...

[View in documentation](modeling_luke.py_docs.md)

### `entity_labels`

Occurrences: 4

Context: ...abels: Optional[torch.LongTensor] = None,         entity_labels: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_luke.py_docs.md)

### `entity_last_hidden_state`

Occurrences: 17

Context: ... Linear layer and a Tanh activation function.     entity_last_hidden_state (`torch.FloatTensor` of shape `(batch_size, entit...

[View in documentation](modeling_luke.py_docs.md)

### `entity_layer_output`

Occurrences: 3

Context: ...     if entity_hidden_states is None:             entity_layer_output = None         else:             entity_layer_out...

[View in documentation](modeling_luke.py_docs.md)

### `entity_length`

Occurrences: 54

Context: ...state (`torch.FloatTensor` of shape `(batch_size, entity_length, hidden_size)`):         Sequence of entity hidde...

[View in documentation](modeling_luke.py_docs.md)

### `entity_logits`

Occurrences: 8

Context: ...es for each vocabulary token before SoftMax).     entity_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_luke.py_docs.md)

### `entity_position_ids`

Occurrences: 40

Context: ...e_ids: Optional[torch.LongTensor] = None,         entity_position_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_luke.py_docs.md)

### `entity_predictions`

Occurrences: 3

Context: ...rainedModel):     _tied_weights_keys = {         "entity_predictions.decoder.weight": "luke.entity_embeddings.entity_e...

[View in documentation](modeling_luke.py_docs.md)

### `entity_seq_length`

Occurrences: 3

Context: ...e)         if entity_ids is not None:             entity_seq_length = entity_ids.size(1)             if entity_attent...

[View in documentation](modeling_luke.py_docs.md)

### `entity_sequence_output`

Occurrences: 1

Context: ...mpute the pooled_output, word_sequence_output and entity_sequence_output based on the sequence_output         pooled_outpu...

[View in documentation](modeling_luke.py_docs.md)

### `entity_spans`

Occurrences: 17

Context: ...ext = "Beyoncé lives in Los Angeles."         >>> entity_spans = [(0, 7)]  # character-based entity span corresp...

[View in documentation](modeling_luke.py_docs.md)

### `entity_start_positions`

Occurrences: 8

Context: ...n_ids: Optional[torch.LongTensor] = None,         entity_start_positions: Optional[torch.LongTensor] = None,         entit...

[View in documentation](modeling_luke.py_docs.md)

### `entity_token_type_ids`

Occurrences: 41

Context: ...mask: Optional[torch.FloatTensor] = None,         entity_token_type_ids: Optional[torch.LongTensor] = None,         entit...

[View in documentation](modeling_luke.py_docs.md)

### `entity_vocab_size`

Occurrences: 4

Context: ...     self.entity_embeddings = nn.Embedding(config.entity_vocab_size, config.entity_emb_size, padding_idx=0)         i...

[View in documentation](modeling_luke.py_docs.md)

### `extended_attention_mask`

Occurrences: 9

Context: ...# Second, compute extended attention mask         extended_attention_mask = self.get_extended_attention_mask(attention_mask...

[View in documentation](modeling_luke.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ng symbols     are ignored. This is modified from fairseq's `utils.make_positions`.      Args:         x: t...

[View in documentation](modeling_luke.py_docs.md)

### `feature_vector`

Occurrences: 12

Context: ...             return_dict=True,         )          feature_vector = outputs.entity_last_hidden_state[:, 0, :]      ...

[View in documentation](modeling_luke.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_luke.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_luke.py_docs.md)

### `forward`

Occurrences: 23

Context: ..., padding_idx=self.padding_idx         )      def forward(         self,         input_ids=None,         to...

[View in documentation](modeling_luke.py_docs.md)

### `from`

Occurrences: 24

Context: ...e License. """PyTorch LUKE model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_luke.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ... LukeModel          >>> tokenizer = AutoTokenizer.from_pretrained("studio-ousia/luke-base")         >>> model = Luk...

[View in documentation](modeling_luke.py_docs.md)

### `get_entity_embeddings`

Occurrences: 1

Context: ... self.embeddings.word_embeddings = value      def get_entity_embeddings(self):         return self.entity_embeddings.enti...

[View in documentation](modeling_luke.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 2

Context: ...ntion mask         extended_attention_mask = self.get_extended_attention_mask(attention_mask, entity_attention_mask)          #...

[View in documentation](modeling_luke.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_luke.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_luke import LukeConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_luke.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.lm_head.decoder      d...

[View in documentation](modeling_luke.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         w...

[View in documentation](modeling_luke.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_luke.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 10

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # End copy         self.padding_idx = c...

[View in documentation](modeling_luke.py_docs.md)

### `hidden_size`

Occurrences: 58

Context: ...utput (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         Last layer hidden-state of the first ...

[View in documentation](modeling_luke.py_docs.md)

### `hidden_states`

Occurrences: 73

Context: ...ty_logits: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_luke.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_luke.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_luke.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...A.     mask = input_ids.ne(padding_idx).int()     incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask)) * mas...

[View in documentation](modeling_luke.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN, gelu f...

[View in documentation](modeling_luke.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_luke.py_docs.md)

### `input_ids`

Occurrences: 58

Context: ... the second dimension of the input tensors. (see *input_ids* above).          Classification scores (before S...

[View in documentation](modeling_luke.py_docs.md)

### `input_shape`

Occurrences: 10

Context: ...s)          if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_luke.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_luke.py_docs.md)

### `inputs_embeds`

Occurrences: 50

Context: ...type_ids=None,         position_ids=None,         inputs_embeds=None,     ):         if position_ids is None:    ...

[View in documentation](modeling_luke.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_luke.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_luke.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_luke.py_docs.md)

### `key_layer`

Occurrences: 6

Context: ...en_states, entity_hidden_states], dim=1)          key_layer = self.transpose_for_scores(self.key(concat_hidde...

[View in documentation](modeling_luke.py_docs.md)

### `last_hidden_state`

Occurrences: 14

Context: ...)         return BaseLukeModelOutput(             last_hidden_state=word_hidden_states,             hidden_states=all...

[View in documentation](modeling_luke.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_luke.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_luke.py_docs.md)

### `layer_norm_eps`

Occurrences: 6

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_luke.py_docs.md)

### `layer_output`

Occurrences: 5

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_luke.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...den_states + (entity_hidden_states,)              layer_outputs = layer_module(                 word_hidden_state...

[View in documentation](modeling_luke.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...ty_embeddings.entity_embeddings.weight",         "lm_head.bias": "lm_head.decoder.bias",     }      def __i...

[View in documentation](modeling_luke.py_docs.md)

### `loss_fct`

Occurrences: 14

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_luke.py_docs.md)

### `loss_fn`

Occurrences: 3

Context: ...ions = EntityPredictionHead(config)          self.loss_fn = nn.CrossEntropyLoss()          # Initialize wei...

[View in documentation](modeling_luke.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.      Args:         x: torch.Tensor x:      Retu...

[View in documentation](modeling_luke.py_docs.md)

### `math`

Occurrences: 2

Context: ...er the License. """PyTorch LUKE model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_luke.py_docs.md)

### `max_mention_length`

Occurrences: 9

Context: ...LongTensor` of shape `(batch_size, entity_length, max_mention_length)`, *optional*):             Indices of positions ...

[View in documentation](modeling_luke.py_docs.md)

### `max_position_embeddings`

Occurrences: 13

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_luke.py_docs.md)

### `mep_loss`

Occurrences: 9

Context: ...         Masked language modeling (MLM) loss.     mep_loss (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_luke.py_docs.md)

### `mlm_loss`

Occurrences: 8

Context: ...deling (MLM) loss and entity prediction loss.     mlm_loss (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_luke.py_docs.md)

### `modeling_bert`

Occurrences: 4

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class LukeSelfOutput(nn.Module):  ...

[View in documentation](modeling_luke.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...t from ...activations import ACT2FN, gelu from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_luke.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_luke.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...g_idx   # Copied from transformers.models.roberta.modeling_roberta.RobertaLMHead class LukeLMHead(nn.Module):     ""...

[View in documentation](modeling_luke.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutput, BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_luke.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_luke.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_luke.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modeling_luke.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...)      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (self.num_attention_heads, self...

[View in documentation](modeling_luke.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...keAttention", "LukeEntityEmbeddings"]      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_luke.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_luke.py_docs.md)

### `num_choices`

Occurrences: 12

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_choices)`):         *num_choices* is the second dimension...

[View in documentation](modeling_luke.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...duleList([LukeLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_luke.py_docs.md)

### `num_labels`

Occurrences: 43

Context: ...`torch.FloatTensor` of shape `(batch_size, config.num_labels)`):         Classification scores (before SoftMax...

[View in documentation](modeling_luke.py_docs.md)

### `output_attentions`

Occurrences: 42

Context: ...dden_states,         attention_mask=None,         output_attentions=False,     ):         word_size = word_hidden_sta...

[View in documentation](modeling_luke.py_docs.md)

### `output_entity_hidden_states`

Occurrences: 4

Context: ...     if entity_hidden_states is None:             output_entity_hidden_states = None         else:             output_entity_hi...

[View in documentation](modeling_luke.py_docs.md)

### `output_hidden_states`

Occurrences: 56

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_luke.py_docs.md)

### `output_word_hidden_states`

Occurrences: 3

Context: ...ext_layer.view(*new_context_layer_shape)          output_word_hidden_states = context_layer[:, :word_size, :]         if enti...

[View in documentation](modeling_luke.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_luke.py_docs.md)

### `padding_idx`

Occurrences: 14

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_luke.py_docs.md)

### `pooled_output`

Occurrences: 16

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_luke.py_docs.md)

### `pooler_output`

Occurrences: 4

Context: ...Pooling(BaseModelOutputWithPooling):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_luke.py_docs.md)

### `position_embedding_mask`

Occurrences: 3

Context: ...ion_embeddings(position_ids.clamp(min=0))         position_embedding_mask = (position_ids != -1).type_as(position_embedding...

[View in documentation](modeling_luke.py_docs.md)

### `position_embeddings`

Occurrences: 16

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_luke.py_docs.md)

### `position_ids`

Occurrences: 43

Context: ...ut_ids=None,         token_type_ids=None,         position_ids=None,         inputs_embeds=None,     ):         ...

[View in documentation](modeling_luke.py_docs.md)

### `post_init`

Occurrences: 9

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_luke.py_docs.md)

### `predicted_class_idx`

Occurrences: 7

Context: ...)         >>> logits = outputs.logits         >>> predicted_class_idx = logits.argmax(-1).item()         >>> print("Pre...

[View in documentation](modeling_luke.py_docs.md)

### `predicted_class_indices`

Occurrences: 2

Context: ...)         >>> logits = outputs.logits         >>> predicted_class_indices = logits.argmax(-1).squeeze().tolist()         >>...

[View in documentation](modeling_luke.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_luke.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_luke.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_luke.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...ention_scores], dim=2)          else:             query_layer = self.transpose_for_scores(self.query(concat_hid...

[View in documentation](modeling_luke.py_docs.md)

### `reshaped_logits`

Occurrences: 5

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_luke.py_docs.md)

### `return_dict`

Occurrences: 57

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_word_hidden_states = () ...

[View in documentation](modeling_luke.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...entity_spans=entity_spans, add_prefix_space=True, return_tensors="pt")         >>> outputs = model(**encoding)    ...

[View in documentation](modeling_luke.py_docs.md)

### `self_attention_outputs`

Occurrences: 4

Context: ...  word_size = word_hidden_states.size(1)          self_attention_outputs = self.attention(             word_hidden_states,...

[View in documentation](modeling_luke.py_docs.md)

### `self_outputs`

Occurrences: 4

Context: ...   word_size = word_hidden_states.size(1)         self_outputs = self.self(             word_hidden_states,     ...

[View in documentation](modeling_luke.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...del, namely sequence_output of shape (batch_size, seq_len, hidden_size)         sequence_output = encoder_o...

[View in documentation](modeling_luke.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = LukeAttention(config...

[View in documentation](modeling_luke.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...input_ids or inputs_embeds")          batch_size, seq_length = input_shape         device = input_ids.device i...

[View in documentation](modeling_luke.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_luke.py_docs.md)

### `sequence_output`

Occurrences: 12

Context: .... LukeModel outputs the same as BertModel, namely sequence_output of shape (batch_size, seq_len, hidden_size)      ...

[View in documentation](modeling_luke.py_docs.md)

### `set_entity_embeddings`

Occurrences: 1

Context: ...self.entity_embeddings.entity_embeddings      def set_entity_embeddings(self, value):         self.entity_embeddings.enti...

[View in documentation](modeling_luke.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_luke.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...lf):         return self.lm_head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decod...

[View in documentation](modeling_luke.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_luke.py_docs.md)

### `start_logits`

Occurrences: 9

Context: ...     loss: Optional[torch.FloatTensor] = None     start_logits: Optional[torch.FloatTensor] = None     end_logit...

[View in documentation](modeling_luke.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_luke.py_docs.md)

### `start_pos`

Occurrences: 2

Context: ...         >>> entity_spans = []         >>> for i, start_pos in enumerate(word_start_positions):         ...  ...

[View in documentation](modeling_luke.py_docs.md)

### `start_positions`

Occurrences: 7

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_luke.py_docs.md)

### `start_states`

Occurrences: 2

Context: ...ions.to(outputs.last_hidden_state.device)         start_states = torch.gather(outputs.last_hidden_state, -2, ent...

[View in documentation](modeling_luke.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ig: LukeConfig     base_model_prefix = "luke"     supports_gradient_checkpointing = True     _no_split_modules = ["LukeAttention", ...

[View in documentation](modeling_luke.py_docs.md)

### `token_type_embeddings`

Occurrences: 8

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_luke.py_docs.md)

### `token_type_ids`

Occurrences: 42

Context: ...rd(         self,         input_ids=None,         token_type_ids=None,         position_ids=None,         inputs_e...

[View in documentation](modeling_luke.py_docs.md)

### `torch`

Occurrences: 294

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_luke.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_luke.py_docs.md)

### `total_loss`

Occurrences: 4

Context: ...     end_logits = end_logits.squeeze(-1)          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_luke.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_luke.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...n_states)          return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class Lu...

[View in documentation](modeling_luke.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...tputs[2:]          return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class LukeIntermediate(nn.Module):     def __init...

[View in documentation](modeling_luke.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput class LukeOutput(nn.Module):     def __init__(sel...

[View in documentation](modeling_luke.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...l_entity_hidden_states,         )   # Copied from transformers.models.bert.modeling_bert.BertPooler class LukePooler(nn.Module):     def __init__(sel...

[View in documentation](modeling_luke.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...n_states)          return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class LukeSelfOutput(nn.Module):     def __init__...

[View in documentation](modeling_luke.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaLMHead`

Occurrences: 1

Context: ...ntal_indices.long() + padding_idx   # Copied from transformers.models.roberta.modeling_roberta.RobertaLMHead class LukeLMHead(nn.Module):     """Roberta Head ...

[View in documentation](modeling_luke.py_docs.md)

### `transpose_for_scores`

Occurrences: 8

Context: ...out(config.attention_probs_dropout_prob)      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (...

[View in documentation](modeling_luke.py_docs.md)

### `type_as`

Occurrences: 5

Context: ...   position_embedding_mask = (position_ids != -1).type_as(position_embeddings).unsqueeze(-1)         positi...

[View in documentation](modeling_luke.py_docs.md)

### `type_vocab_size`

Occurrences: 2

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_luke.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_luke.py_docs.md)

### `use_entity_aware_attention`

Occurrences: 4

Context: ...ion_heads * self.attention_head_size         self.use_entity_aware_attention = config.use_entity_aware_attention          self...

[View in documentation](modeling_luke.py_docs.md)

### `use_return_dict`

Occurrences: 9

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_luke.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...or_scores(self.key(concat_hidden_states))         value_layer = self.transpose_for_scores(self.value(concat_hid...

[View in documentation](modeling_luke.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_luke.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_luke.py_docs.md)

### `word_attention_mask`

Occurrences: 3

Context: ...   def get_extended_attention_mask(         self, word_attention_mask: torch.LongTensor, entity_attention_mask: Optiona...

[View in documentation](modeling_luke.py_docs.md)

### `word_attention_output`

Occurrences: 2

Context: ...ncat_self_outputs, concat_hidden_states)          word_attention_output = attention_output[:, :word_size, :]         if e...

[View in documentation](modeling_luke.py_docs.md)

### `word_attention_scores`

Occurrences: 2

Context: ...eate the final attention score matrix             word_attention_scores = torch.cat([w2w_attention_scores, w2e_attention_...

[View in documentation](modeling_luke.py_docs.md)

### `word_embedding_output`

Occurrences: 2

Context: ...         # First, compute word embeddings         word_embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_luke.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_luke.py_docs.md)

### `word_end_positions`

Occurrences: 2

Context: ...-based start positions of word tokens         >>> word_end_positions = [7, 13, 16, 20, 28]  # character-based end posi...

[View in documentation](modeling_luke.py_docs.md)

### `word_hidden_states`

Occurrences: 21

Context: ... 2, 1, 3)      def forward(         self,         word_hidden_states,         entity_hidden_states,         attention_...

[View in documentation](modeling_luke.py_docs.md)

### `word_last_hidden_state`

Occurrences: 2

Context: ...      >>> outputs = model(**encoding)         >>> word_last_hidden_state = outputs.last_hidden_state         >>> entity_la...

[View in documentation](modeling_luke.py_docs.md)

### `word_layer_output`

Occurrences: 2

Context: ...en_dim, concat_attention_output         )         word_layer_output = layer_output[:, :word_size, :]         if entit...

[View in documentation](modeling_luke.py_docs.md)

### `word_sequence_output`

Occurrences: 1

Context: ...]          # Sixth, we compute the pooled_output, word_sequence_output and entity_sequence_output based on the sequence_...

[View in documentation](modeling_luke.py_docs.md)

### `word_size`

Occurrences: 13

Context: ...,         output_attentions=False,     ):         word_size = word_hidden_states.size(1)          if entity_h...

[View in documentation](modeling_luke.py_docs.md)

### `word_start_positions`

Occurrences: 2

Context: ...ll possible entity spans in the text          >>> word_start_positions = [0, 8, 14, 17, 21]  # character-based start pos...

[View in documentation](modeling_luke.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...e_ids is None:             token_type_ids = torch.zeros_like(entity_ids)          entity_embeddings = self.ent...

[View in documentation](modeling_luke.py_docs.md)

