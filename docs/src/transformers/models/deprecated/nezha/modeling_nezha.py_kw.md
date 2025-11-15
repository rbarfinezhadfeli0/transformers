# Keywords: modeling_nezha.py

**File**: `src/transformers/models/deprecated/nezha/modeling_nezha.py`
**Keywords extracted**: 267

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...EntropyLoss, MSELoss  from ....activations import ACT2FN from ....cache_utils import Cache from ....modeli...

[View in documentation](modeling_nezha.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_nezha.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ....activations ...

[View in documentation](modeling_nezha.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...ntingLayer from ....modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_nezha.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 4

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_nezha.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...vations import ACT2FN from ....cache_utils import Cache from ....modeling_layers import GradientCheckpoin...

[View in documentation](modeling_nezha.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 8

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ....activations import ACT2FN from...

[View in documentation](modeling_nezha.py_docs.md)

### `FloatTensor`

Occurrences: 30

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> torch.Tensor:         if input_...

[View in documentation](modeling_nezha.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...            " `labels` instead.",                 FutureWarning,             )             labels = kwargs.pop("n...

[View in documentation](modeling_nezha.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...tils import Cache from ....modeling_layers import GradientCheckpointingLayer from ....modeling_outputs import (     BaseModelO...

[View in documentation](modeling_nezha.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_nezha.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_nezha.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_nezha.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...y_chunking_to_forward from ....utils import (     ModelOutput,     add_code_sample_docstrings,     add_start_do...

[View in documentation](modeling_nezha.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([NezhaLayer(config) for _ in range(config.num_hid...

[View in documentation](modeling_nezha.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 4

Context: ...oolingAndCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAns...

[View in documentation](modeling_nezha.py_docs.md)

### `NextSentencePredictorOutput`

Occurrences: 4

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaAttention`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class NezhaAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaConfig`

Occurrences: 4

Context: ...rn_docstrings, ) from .configuration_nezha import NezhaConfig   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaEmbeddings`

Occurrences: 2

Context: ...f.positions_encoding[:length, :length, :]   class NezhaEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class NezhaEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaForMaskedLM`

Occurrences: 3

Context: ...ng` head on top.""", NEZHA_START_DOCSTRING) class NezhaForMaskedLM(NezhaPreTrainedModel):     _tied_weights_keys = {...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaForMultipleChoice`

Occurrences: 2

Context: ...asks.     """,     NEZHA_START_DOCSTRING, ) class NezhaForMultipleChoice(NezhaPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaForNextSentencePrediction`

Occurrences: 4

Context: ...ad on top.""",     NEZHA_START_DOCSTRING, ) class NezhaForNextSentencePrediction(NezhaPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaForPreTraining`

Occurrences: 5

Context: ...Output(ModelOutput):     """     Output type of [`NezhaForPreTraining`].      Args:         loss (*optional*, returned ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaForPreTrainingOutput`

Occurrences: 4

Context: ..._gradient_checkpointing = True   @dataclass class NezhaForPreTrainingOutput(ModelOutput):     """     Output type of [`NezhaF...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaForQuestionAnswering`

Occurrences: 2

Context: ...ts`).     """,     NEZHA_START_DOCSTRING, ) class NezhaForQuestionAnswering(NezhaPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaForSequenceClassification`

Occurrences: 2

Context: ...asks.     """,     NEZHA_START_DOCSTRING, ) class NezhaForSequenceClassification(NezhaPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaForTokenClassification`

Occurrences: 2

Context: ...asks.     """,     NEZHA_START_DOCSTRING, ) class NezhaForTokenClassification(NezhaPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaIntermediate`

Occurrences: 2

Context: ... if we output them         return outputs   class NezhaIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaLMPredictionHead`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class NezhaLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class NezhaLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaModel`

Occurrences: 10

Context: ... attention mask is (precomputed for all layers in NezhaModel forward() function)             attention_scores ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaOnlyMLMHead`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class NezhaOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaOnlyNSPHead`

Occurrences: 2

Context: ..._output)         return prediction_scores   class NezhaOnlyNSPHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class NezhaOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaPooler`

Occurrences: 2

Context: ...ttentions=all_cross_attentions,         )   class NezhaPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaPreTrainedModel`

Occurrences: 10

Context: ...prediction_scores, seq_relationship_score   class NezhaPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaPreTrainingHeads`

Occurrences: 2

Context: ...ut)         return seq_relationship_score   class NezhaPreTrainingHeads(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaPredictionHeadTransform`

Occurrences: 2

Context: ...oled_output)         return pooled_output   class NezhaPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaRelativePositionsEncoding`

Occurrences: 2

Context: ...-cn-base" _CONFIG_FOR_DOC = "NezhaConfig"   class NezhaRelativePositionsEncoding(nn.Module):     """Implement the Functional Relat...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class NezhaSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `NezhaSelfOutput`

Occurrences: 2

Context: ...(past_key_values,)         return outputs   class NezhaSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_nezha.py_docs.md)

### `Optional`

Occurrences: 103

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_nezha.py_docs.md)

### `PreTrainedModel`

Occurrences: 5

Context: ...lassifierOutput, ) from ....modeling_utils import PreTrainedModel from ....pytorch_utils import apply_chunking_to_f...

[View in documentation](modeling_nezha.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_nezha.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch Nezha model."""  import math import warnings from...

[View in documentation](modeling_nezha.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 4

Context: ...ModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_nezha.py_docs.md)

### `RocStories`

Occurrences: 1

Context: ... of the pooled output and a     softmax) e.g. for RocStories/SWAG tasks.     """,     NEZHA_START_DOCSTRING, )...

[View in documentation](modeling_nezha.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 4

Context: ...ctorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ....modeling_u...

[View in documentation](modeling_nezha.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).         seq_relationship_logits (`torch.FloatTe...

[View in documentation](modeling_nezha.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 4

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ....modeling_utils import PreTrainedModel...

[View in documentation](modeling_nezha.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...onfig.num_attention_heads != 0:             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_nezha.py_docs.md)

### `__init__`

Occurrences: 46

Context: ...Functional Relative Position Encoding"""      def __init__(self, length, depth, max_relative_position=127): ...

[View in documentation](modeling_nezha.py_docs.md)

### `_prune_heads`

Occurrences: 1

Context: ... self.embeddings.word_embeddings = value      def _prune_heads(self, heads_to_prune):         """         Prunes...

[View in documentation](modeling_nezha.py_docs.md)

### `add_code_sample_docstrings`

Occurrences: 7

Context: ...ward from ....utils import (     ModelOutput,     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrin...

[View in documentation](modeling_nezha.py_docs.md)

### `add_cross_attention`

Occurrences: 7

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_nezha.py_docs.md)

### `add_pooling_layer`

Occurrences: 5

Context: ...ard pass.     """      def __init__(self, config, add_pooling_layer=True):         super().__init__(config)         s...

[View in documentation](modeling_nezha.py_docs.md)

### `add_start_docstrings`

Occurrences: 9

Context: ... ModelOutput,     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     l...

[View in documentation](modeling_nezha.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 9

Context: ..._sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     logging,     replace_return_docstrings, ) fr...

[View in documentation](modeling_nezha.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_nezha.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_nezha.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...seModelOutputWithPastAndCrossAttentions]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_nezha.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_nezha.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...ort PreTrainedModel from ....pytorch_utils import apply_chunking_to_forward from ....utils import (     ModelOutput,     add_...

[View in documentation](modeling_nezha.py_docs.md)

### `attention_head_size`

Occurrences: 7

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_nezha.py_docs.md)

### `attention_mask`

Occurrences: 51

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_nezha.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ...             output_attentions,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_nezha.py_docs.md)

### `attention_probs`

Occurrences: 6

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_nezha.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.relative_positions_encoding = Nezha...

[View in documentation](modeling_nezha.py_docs.md)

### `attention_probs_t`

Occurrences: 2

Context: ...elative_positions_encoding(to_seq_length)         attention_probs_t = attention_probs.permute(2, 0, 1, 3)         att...

[View in documentation](modeling_nezha.py_docs.md)

### `attention_scores`

Occurrences: 9

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_nezha.py_docs.md)

### `attentions_probs_r`

Occurrences: 2

Context: ...s_t = attention_probs.permute(2, 0, 1, 3)         attentions_probs_r = attention_probs_t.contiguous().view(           ...

[View in documentation](modeling_nezha.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...     models.     """      config: NezhaConfig     base_model_prefix = "nezha"     supports_gradient_checkpointing = T...

[View in documentation](modeling_nezha.py_docs.md)

### `batch_size`

Occurrences: 36

Context: ...uery_layer, key_layer.transpose(-1, -2))          batch_size, num_attention_heads, from_seq_length, to_seq_len...

[View in documentation](modeling_nezha.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_nezha.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_nezha.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...Loss  from ....activations import ACT2FN from ....cache_utils import Cache from ....modeling_layers import Grad...

[View in documentation](modeling_nezha.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_nezha.py_docs.md)

### `class`

Occurrences: 28

Context: .../nezha-cn-base" _CONFIG_FOR_DOC = "NezhaConfig"   class NezhaRelativePositionsEncoding(nn.Module):     ""...

[View in documentation](modeling_nezha.py_docs.md)

### `classifier_dropout`

Occurrences: 12

Context: ...          self.nezha = NezhaModel(config)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_nezha.py_docs.md)

### `config_class`

Occurrences: 8

Context: ...ModelOutputWithPoolingAndCrossAttentions,         config_class=_CONFIG_FOR_DOC,     )     def forward(         s...

[View in documentation](modeling_nezha.py_docs.md)

### `configuration_nezha`

Occurrences: 1

Context: ...  logging,     replace_return_docstrings, ) from .configuration_nezha import NezhaConfig   logger = logging.get_logger(...

[View in documentation](modeling_nezha.py_docs.md)

### `context_layer`

Occurrences: 10

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_nezha.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...er)          if self.is_decoder:             # if cross_attention save Tuple(torch.Tensor, torch.Tensor) of all cro...

[View in documentation](modeling_nezha.py_docs.md)

### `cross_attention_outputs`

Occurrences: 4

Context: ...past_key_values is not None else None             cross_attention_outputs = self.crossattention(                 attention_...

[View in documentation](modeling_nezha.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ..._key_values is not None:             # reuse k,v, cross_attentions             key_layer = past_key_values[0]       ...

[View in documentation](modeling_nezha.py_docs.md)

### `cross_attn`

Occurrences: 1

Context: ...attention=True`"                 )              # cross_attn cached key/values tuple is at positions 3,4 of pa...

[View in documentation](modeling_nezha.py_docs.md)

### `cross_attn_past_key_values`

Occurrences: 2

Context: ...ositions 3,4 of past_key_values tuple             cross_attn_past_key_values = past_key_values[-2:] if past_key_values is not ...

[View in documentation](modeling_nezha.py_docs.md)

### `cross_attn_present_key_value`

Occurrences: 3

Context: ...ttentions if we output attention weights          cross_attn_present_key_value = None         if self.is_decoder and encoder_hid...

[View in documentation](modeling_nezha.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_nezha.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...Nezha model."""  import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_nezha.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those that             don't have their past ke...

[View in documentation](modeling_nezha.py_docs.md)

### `distance_mat`

Occurrences: 2

Context: ...e_vec.repeat(length).view(length, length)         distance_mat = range_mat - torch.t(range_mat)         distance...

[View in documentation](modeling_nezha.py_docs.md)

### `distance_mat_clipped`

Occurrences: 2

Context: ...ance_mat = range_mat - torch.t(range_mat)         distance_mat_clipped = torch.clamp(distance_mat, -max_relative_positio...

[View in documentation](modeling_nezha.py_docs.md)

### `div_term`

Occurrences: 3

Context: ..., dtype=torch.int64).float().unsqueeze(1)         div_term = torch.exp(torch.arange(0, depth, 2).float() * (...

[View in documentation](modeling_nezha.py_docs.md)

### `documentation`

Occurrences: 2

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_nezha.py_docs.md)

### `dummy_token`

Occurrences: 2

Context: ...s((attention_mask.shape[0], 1))], dim=-1)         dummy_token = torch.full(             (effective_batch_size, ...

[View in documentation](modeling_nezha.py_docs.md)

### `effective_batch_size`

Occurrences: 2

Context: ...s):         input_shape = input_ids.shape         effective_batch_size = input_shape[0]          #  add a dummy token   ...

[View in documentation](modeling_nezha.py_docs.md)

### `embed_size_per_head`

Occurrences: 1

Context: ...ape `(batch_size, num_heads, sequence_length - 1, embed_size_per_head)`):             Contains precomputed key and valu...

[View in documentation](modeling_nezha.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...  encoder_extended_attention_mask = None          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_nezha.py_docs.md)

### `embeddings_table`

Occurrences: 4

Context: ...ance_mat_clipped + max_relative_position          embeddings_table = torch.zeros(vocab_size, depth)         position...

[View in documentation](modeling_nezha.py_docs.md)

### `encoder_attention_mask`

Occurrences: 18

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_nezha.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_nezha.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...(encoder_hidden_shape, device=device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_nezha.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_nezha.py_docs.md)

### `encoder_hidden_states`

Occurrences: 22

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_nezha.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ...   inputs_embeds=inputs_embeds,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_nezha.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_nezha.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_nezha.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_nezha.py_docs.md)

### `end_positions`

Occurrences: 9

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_nezha.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_nezha.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_nezha.py_docs.md)

### `final_mat`

Occurrences: 3

Context: ...relative_position, max_relative_position)         final_mat = distance_mat_clipped + max_relative_position   ...

[View in documentation](modeling_nezha.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_nezha.py_docs.md)

### `flat_relative_positions_matrix`

Occurrences: 2

Context: ..., 1::2] = torch.cos(position * div_term)          flat_relative_positions_matrix = final_mat.view(-1)         one_hot_relative_pos...

[View in documentation](modeling_nezha.py_docs.md)

### `forward`

Occurrences: 25

Context: ...", positions_encoding, persistent=False)      def forward(self, length):         return self.positions_enco...

[View in documentation](modeling_nezha.py_docs.md)

### `from`

Occurrences: 18

Context: ...orch Nezha model."""  import math import warnings from dataclasses import dataclass from typing import O...

[View in documentation](modeling_nezha.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  NEZHA_IN...

[View in documentation](modeling_nezha.py_docs.md)

### `from_seq_length`

Occurrences: 7

Context: ...1, -2))          batch_size, num_attention_heads, from_seq_length, to_seq_length = attention_scores.size()         ...

[View in documentation](modeling_nezha.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          # If a 2D o...

[View in documentation](modeling_nezha.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_nezha.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_nezha import NezhaConfig   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "sijunhe/nezha-c...

[View in documentation](modeling_nezha.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_nezha.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_nezha.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_nezha.py_docs.md)

### `heads_to_prune`

Occurrences: 3

Context: ...rd_embeddings = value      def _prune_heads(self, heads_to_prune):         """         Prunes heads of the model. ...

[View in documentation](modeling_nezha.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_nezha.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.register_buffer(             "token...

[View in documentation](modeling_nezha.py_docs.md)

### `hidden_size`

Occurrences: 30

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.to...

[View in documentation](modeling_nezha.py_docs.md)

### `hidden_states`

Occurrences: 76

Context: ... 2, 1, 3)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_nezha.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_nezha.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_nezha.py_docs.md)

### `input_ids`

Occurrences: 50

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_nezha.py_docs.md)

### `input_shape`

Occurrences: 12

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_nezha.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_nezha.py_docs.md)

### `inputs_embeds`

Occurrences: 43

Context: ...e_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_nezha.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_nezha.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_nezha.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_nezha.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_nezha.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...der's padding tokens are not attended to.         is_cross_attention = encoder_hidden_states is not None          if i...

[View in documentation](modeling_nezha.py_docs.md)

### `is_decoder`

Occurrences: 16

Context: ...fig.max_relative_position,         )         self.is_decoder = config.is_decoder      def transpose_for_scores...

[View in documentation](modeling_nezha.py_docs.md)

### `key_layer`

Occurrences: 8

Context: ...        # reuse k,v, cross_attentions             key_layer = past_key_values[0]             value_layer = pa...

[View in documentation](modeling_nezha.py_docs.md)

### `key_position_scores`

Occurrences: 2

Context: ...heads, self.attention_head_size         )         key_position_scores = torch.matmul(query_layer_r, relations_keys.perm...

[View in documentation](modeling_nezha.py_docs.md)

### `key_position_scores_r`

Occurrences: 2

Context: ...layer_r, relations_keys.permute(0, 2, 1))         key_position_scores_r = key_position_scores.view(             from_seq_...

[View in documentation](modeling_nezha.py_docs.md)

### `key_position_scores_r_t`

Occurrences: 2

Context: ...ttention_heads, from_seq_length         )         key_position_scores_r_t = key_position_scores_r.permute(1, 2, 0, 3)      ...

[View in documentation](modeling_nezha.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=next_d...

[View in documentation](modeling_nezha.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ..._cache = () if use_cache else None         for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_nezha.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_nezha.py_docs.md)

### `layer_num`

Occurrences: 1

Context: ...unes heads of the model. heads_to_prune: dict of {layer_num: list of heads to prune in this layer} See base  ...

[View in documentation](modeling_nezha.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...key_value + cross_attn_present_key_value          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_nezha.py_docs.md)

### `layer_outputs`

Occurrences: 5

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_nezha.py_docs.md)

### `loss_fct`

Occurrences: 21

Context: ... and next_sentence_label is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_nezha.py_docs.md)

### `masked_lm_loss`

Occurrences: 7

Context: ...        loss_fct = CrossEntropyLoss()             masked_lm_loss = loss_fct(prediction_scores.view(-1, self.config...

[View in documentation](modeling_nezha.py_docs.md)

### `math`

Occurrences: 3

Context: ...r the License. """PyTorch Nezha model."""  import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_nezha.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...         "token_type_ids", torch.zeros((1, config.max_position_embeddings), dtype=torch.long), persistent=False         )  ...

[View in documentation](modeling_nezha.py_docs.md)

### `max_relative_position`

Occurrences: 7

Context: ...ncoding"""      def __init__(self, length, depth, max_relative_position=127):         super().__init__()         vocab_si...

[View in documentation](modeling_nezha.py_docs.md)

### `mixed_query_layer`

Occurrences: 2

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         mixed_query_layer = self.query(hidden_states)          # If this is...

[View in documentation](modeling_nezha.py_docs.md)

### `model_kwargs`

Occurrences: 1

Context: ...eneration(self, input_ids, attention_mask=None, **model_kwargs):         input_shape = input_ids.shape         e...

[View in documentation](modeling_nezha.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ACT2FN from ....cache_utils import Cache from ....modeling_layers import GradientCheckpointingLayer from ....modeli...

[View in documentation](modeling_nezha.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...layers import GradientCheckpointingLayer from ....modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_nezha.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...fierOutput,     TokenClassifierOutput, ) from ....modeling_utils import PreTrainedModel from ....pytorch_utils imp...

[View in documentation](modeling_nezha.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_nezha.py_docs.md)

### `my_shape`

Occurrences: 3

Context: ...ative_positions_matrix, embeddings_table)         my_shape = list(final_mat.size())         my_shape.append(...

[View in documentation](modeling_nezha.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...uple(tuple(torch.FloatTensor))` of length `config.n_layers` with each tuple having 4 tensors of shape `(batc...

[View in documentation](modeling_nezha.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_nezha.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_nezha.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...s(self, x: torch.Tensor) -> torch.Tensor:         new_x_shape = x.size()[:-1] + (self.num_attention_heads, self...

[View in documentation](modeling_nezha.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ..._mask = torch.cat([attention_mask, attention_mask.new_zeros((attention_mask.shape[0], 1))], dim=-1)         d...

[View in documentation](modeling_nezha.py_docs.md)

### `next_decoder_cache`

Occurrences: 4

Context: ...     )                 use_cache = False          next_decoder_cache = () if use_cache else None         for i, layer_...

[View in documentation](modeling_nezha.py_docs.md)

### `next_sentence`

Occurrences: 2

Context: ...a restaurant, is presented unsliced."         >>> next_sentence = "The sky is blue due to the shorter wavelength ...

[View in documentation](modeling_nezha.py_docs.md)

### `next_sentence_label`

Occurrences: 7

Context: ...   labels: Optional[torch.Tensor] = None,         next_sentence_label: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_nezha.py_docs.md)

### `next_sentence_loss`

Occurrences: 7

Context: ....config.vocab_size), labels.view(-1))             next_sentence_loss = loss_fct(seq_relationship_score.view(-1, 2), ne...

[View in documentation](modeling_nezha.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0:             raise ValueError(              ...

[View in documentation](modeling_nezha.py_docs.md)

### `num_choices`

Occurrences: 6

Context: ...orward(NEZHA_INPUTS_DOCSTRING.format("batch_size, num_choices, sequence_length"))     @add_code_sample_docstrin...

[View in documentation](modeling_nezha.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ..._hot(             flat_relative_positions_matrix, num_classes=vocab_size         ).float()         positions_en...

[View in documentation](modeling_nezha.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,             sequence_length)`. ...

[View in documentation](modeling_nezha.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...uleList([NezhaLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_nezha.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_nezha.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...t_relative_positions_matrix = torch.nn.functional.one_hot(             flat_relative_positions_matrix, num_...

[View in documentation](modeling_nezha.py_docs.md)

### `one_hot_relative_positions_matrix`

Occurrences: 2

Context: ...ive_positions_matrix = final_mat.view(-1)         one_hot_relative_positions_matrix = torch.nn.functional.one_hot(             flat_r...

[View in documentation](modeling_nezha.py_docs.md)

### `output_attentions`

Occurrences: 44

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_nezha.py_docs.md)

### `output_hidden_states`

Occurrences: 35

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_nezha.py_docs.md)

### `output_type`

Occurrences: 8

Context: ...(         checkpoint=_CHECKPOINT_FOR_DOC,         output_type=BaseModelOutputWithPoolingAndCrossAttentions,    ...

[View in documentation](modeling_nezha.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embeddin...

[View in documentation](modeling_nezha.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embe...

[View in documentation](modeling_nezha.py_docs.md)

### `past_key_values`

Occurrences: 34

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_nezha.py_docs.md)

### `past_key_values_length`

Occurrences: 3

Context: ... is not None else inputs_embeds.device          # past_key_values_length         past_key_values_length = past_key_values....

[View in documentation](modeling_nezha.py_docs.md)

### `pooled_output`

Occurrences: 24

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_nezha.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             past_key_values=encode...

[View in documentation](modeling_nezha.py_docs.md)

### `positions_encoding`

Occurrences: 6

Context: ... num_classes=vocab_size         ).float()         positions_encoding = torch.matmul(one_hot_relative_positions_matrix,...

[View in documentation](modeling_nezha.py_docs.md)

### `post_init`

Occurrences: 8

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_nezha.py_docs.md)

### `prediction_logits`

Occurrences: 5

Context: ...iction             (classification) loss.         prediction_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_nezha.py_docs.md)

### `prediction_scores`

Occurrences: 12

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_nezha.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(self, input_ids, attention_mask=None, **model_kwa...

[View in documentation](modeling_nezha.py_docs.md)

### `present_key_value`

Occurrences: 5

Context: ...utputs = self_attention_outputs[1:-1]             present_key_value = self_attention_outputs[-1]         else:       ...

[View in documentation](modeling_nezha.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_nezha.py_docs.md)

### `prune_heads`

Occurrences: 1

Context: ...:             self.encoder.layer[layer].attention.prune_heads(heads)      @add_start_docstrings_to_model_forwar...

[View in documentation](modeling_nezha.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ......modeling_utils import PreTrainedModel from ....pytorch_utils import apply_chunking_to_forward from ....utils i...

[View in documentation](modeling_nezha.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_nezha.py_docs.md)

### `query_layer`

Occurrences: 3

Context: ...se_for_scores(self.value(hidden_states))          query_layer = self.transpose_for_scores(mixed_query_layer)   ...

[View in documentation](modeling_nezha.py_docs.md)

### `query_layer_r`

Occurrences: 2

Context: ...ayer_t = query_layer.permute(2, 0, 1, 3)          query_layer_r = query_layer_t.contiguous().view(             fr...

[View in documentation](modeling_nezha.py_docs.md)

### `query_layer_t`

Occurrences: 2

Context: ...elative_positions_encoding(to_seq_length)         query_layer_t = query_layer.permute(2, 0, 1, 3)          query_...

[View in documentation](modeling_nezha.py_docs.md)

### `range_mat`

Occurrences: 3

Context: ...         range_vec = torch.arange(length)         range_mat = range_vec.repeat(length).view(length, length)  ...

[View in documentation](modeling_nezha.py_docs.md)

### `range_vec`

Occurrences: 2

Context: ...ocab_size = max_relative_position * 2 + 1         range_vec = torch.arange(length)         range_mat = range_...

[View in documentation](modeling_nezha.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... = positions_encoding.view(my_shape)         self.register_buffer("positions_encoding", positions_encoding, persist...

[View in documentation](modeling_nezha.py_docs.md)

### `relations_keys`

Occurrences: 2

Context: ..., to_seq_length = attention_scores.size()         relations_keys = self.relative_positions_encoding(to_seq_length)...

[View in documentation](modeling_nezha.py_docs.md)

### `relations_values`

Occurrences: 2

Context: ...orch.matmul(attention_probs, value_layer)         relations_values = self.relative_positions_encoding(to_seq_length)...

[View in documentation](modeling_nezha.py_docs.md)

### `relative_positions_encoding`

Occurrences: 3

Context: ...config.attention_probs_dropout_prob)         self.relative_positions_encoding = NezhaRelativePositionsEncoding(             len...

[View in documentation](modeling_nezha.py_docs.md)

### `replace_return_docstrings`

Occurrences: 3

Context: ...art_docstrings_to_model_forward,     logging,     replace_return_docstrings, ) from .configuration_nezha import NezhaConfig  ...

[View in documentation](modeling_nezha.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...(logits.shape)         print(num_choices)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_nezha.py_docs.md)

### `return_dict`

Occurrences: 59

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple[torc...

[View in documentation](modeling_nezha.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_nezha.py_docs.md)

### `self_attention_outputs`

Occurrences: 5

Context: ... if past_key_values is not None else None         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_nezha.py_docs.md)

### `self_attn_past_key_values`

Occurrences: 2

Context: ...ched key/values tuple is at positions 1,2         self_attn_past_key_values = past_key_values[:2] if past_key_values is not N...

[View in documentation](modeling_nezha.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_nezha.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = NezhaAttention(confi...

[View in documentation](modeling_nezha.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if inputs_embeds is Non...

[View in documentation](modeling_nezha.py_docs.md)

### `seq_relationship`

Occurrences: 4

Context: ... config):         super().__init__()         self.seq_relationship = nn.Linear(config.hidden_size, 2)      def forwa...

[View in documentation](modeling_nezha.py_docs.md)

### `seq_relationship_logits`

Occurrences: 5

Context: ...or each vocabulary token before SoftMax).         seq_relationship_logits (`torch.FloatTensor` of shape `(batch_size, 2)`):...

[View in documentation](modeling_nezha.py_docs.md)

### `seq_relationship_score`

Occurrences: 8

Context: ...2)      def forward(self, pooled_output):         seq_relationship_score = self.seq_relationship(pooled_output)         re...

[View in documentation](modeling_nezha.py_docs.md)

### `seq_relationship_scores`

Occurrences: 4

Context: ...   )          pooled_output = outputs[1]          seq_relationship_scores = self.cls(pooled_output)          next_sentence_...

[View in documentation](modeling_nezha.py_docs.md)

### `sequence_length`

Occurrences: 21

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):             Prediction sco...

[View in documentation](modeling_nezha.py_docs.md)

### `sequence_output`

Occurrences: 18

Context: ...haLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_nezha.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_nezha.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_nezha.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_nezha.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_nezha.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_nezha.py_docs.md)

### `start_positions`

Occurrences: 9

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_nezha.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...: NezhaConfig     base_model_prefix = "nezha"     supports_gradient_checkpointing = True   @dataclass class NezhaForPreTrainingOutp...

[View in documentation](modeling_nezha.py_docs.md)

### `to_seq_length`

Occurrences: 5

Context: ...batch_size, num_attention_heads, from_seq_length, to_seq_length = attention_scores.size()         relations_keys ...

[View in documentation](modeling_nezha.py_docs.md)

### `token_type`

Occurrences: 1

Context: ...e):     """Construct the embeddings from word and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_nezha.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_nezha.py_docs.md)

### `token_type_ids`

Occurrences: 44

Context: ..._prob)         self.register_buffer(             "token_type_ids", torch.zeros((1, config.max_position_embeddings)...

[View in documentation](modeling_nezha.py_docs.md)

### `torch`

Occurrences: 167

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_nezha.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_nezha.py_docs.md)

### `total_loss`

Occurrences: 10

Context: ...self.cls(sequence_output, pooled_output)          total_loss = None         if labels is not None and next_sen...

[View in documentation](modeling_nezha.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_nezha.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, NezhaForPreTraining        ...

[View in documentation](modeling_nezha.py_docs.md)

### `transpose_for_scores`

Occurrences: 8

Context: ...     self.is_decoder = config.is_decoder      def transpose_for_scores(self, x: torch.Tensor) -> torch.Tensor:         n...

[View in documentation](modeling_nezha.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_nezha.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_nezha.py_docs.md)

### `use_cache`

Occurrences: 16

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_nezha.py_docs.md)

### `use_return_dict`

Occurrences: 8

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.config.is_decoder:             u...

[View in documentation](modeling_nezha.py_docs.md)

### `value_layer`

Occurrences: 8

Context: ...       key_layer = past_key_values[0]             value_layer = past_key_values[1]             attention_mask =...

[View in documentation](modeling_nezha.py_docs.md)

### `value_position_scores`

Occurrences: 2

Context: ..._attention_heads, to_seq_length         )         value_position_scores = torch.matmul(attentions_probs_r, relations_valu...

[View in documentation](modeling_nezha.py_docs.md)

### `value_position_scores_r`

Occurrences: 2

Context: ...mul(attentions_probs_r, relations_values)         value_position_scores_r = value_position_scores.view(             from_se...

[View in documentation](modeling_nezha.py_docs.md)

### `value_position_scores_r_t`

Occurrences: 2

Context: ...heads, self.attention_head_size         )         value_position_scores_r_t = value_position_scores_r.permute(1, 2, 0, 3)    ...

[View in documentation](modeling_nezha.py_docs.md)

### `value_states`

Occurrences: 5

Context: ....Tensor, torch.Tensor) of all cross attention key/value_states.             # Further calls to cross_attention l...

[View in documentation](modeling_nezha.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...position=127):         super().__init__()         vocab_size = max_relative_position * 2 + 1         range_vec...

[View in documentation](modeling_nezha.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_nezha.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_nezha.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...e. """PyTorch Nezha model."""  import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_nezha.py_docs.md)

### `with`

Occurrences: 21

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_nezha.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word and token_type embeddings."""      def __init__(s...

[View in documentation](modeling_nezha.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_nezha.py_docs.md)

