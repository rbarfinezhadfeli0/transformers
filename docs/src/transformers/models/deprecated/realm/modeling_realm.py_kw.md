# Keywords: modeling_realm.py

**File**: `src/transformers/models/deprecated/realm/modeling_realm.py`
**Keywords extracted**: 341

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...ort CrossEntropyLoss  from ....activations import ACT2FN from ....cache_utils import Cache from ....modeli...

[View in documentation](modeling_realm.py_docs.md)

### `AutoTokenizer`

Occurrences: 11

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_realm.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...ntingLayer from ....modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_realm.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 2

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     MaskedLMOutput,     ModelOutput, ) from .......

[View in documentation](modeling_realm.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ...reTrainedModel):     """     Same as the original BertModel but remove docstrings.     """      def __init__(...

[View in documentation](modeling_realm.py_docs.md)

### `BoolTensor`

Occurrences: 8

Context: ...   Reader loss.         retriever_correct (`torch.BoolTensor` of shape `(config.searcher_beam_size,)`, *option...

[View in documentation](modeling_realm.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...vations import ACT2FN from ....cache_utils import Cache from ....modeling_layers import GradientCheckpoin...

[View in documentation](modeling_realm.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ....activations import ACT2FN from ....cach...

[View in documentation](modeling_realm.py_docs.md)

### `FloatTensor`

Occurrences: 59

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,...

[View in documentation](modeling_realm.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...tils import Cache from ....modeling_layers import GradientCheckpointingLayer from ....modeling_outputs import (     BaseModelO...

[View in documentation](modeling_realm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2022 The REALM authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_realm.py_docs.md)

### `IntTensor`

Occurrences: 4

Context: ... answer is most likely.         start_pos (`torch.IntTensor` of shape `()`):             Predicted answer sta...

[View in documentation](modeling_realm.py_docs.md)

### `LayerNorm`

Occurrences: 16

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_realm.py_docs.md)

### `LongTensor`

Occurrences: 41

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_realm.py_docs.md)

### `ModelOutput`

Occurrences: 7

Context: ...oolingAndCrossAttentions,     MaskedLMOutput,     ModelOutput, ) from ....modeling_utils import PreTrainedModel...

[View in documentation](modeling_realm.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([RealmLayer(config) for _ in range(config.num_hid...

[View in documentation](modeling_realm.py_docs.md)

### `Optional`

Occurrences: 96

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_realm.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...    ModelOutput, ) from ....modeling_utils import PreTrainedModel from ....pytorch_utils import apply_chunking_to_f...

[View in documentation](modeling_realm.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 6

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_realm.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch REALM model."""  import math from dataclasses imp...

[View in documentation](modeling_realm.py_docs.md)

### `RealmAttention`

Occurrences: 3

Context: ...ES = {     "eager": RealmSelfAttention, }   class RealmAttention(nn.Module):     def __init__(self, config, positi...

[View in documentation](modeling_realm.py_docs.md)

### `RealmBertModel`

Occurrences: 4

Context: ...d(tensor)         return flattened_inputs   class RealmBertModel(RealmPreTrainedModel):     """     Same as the or...

[View in documentation](modeling_realm.py_docs.md)

### `RealmConfig`

Occurrences: 4

Context: ...eturn_docstrings from .configuration_realm import RealmConfig   logger = logging.get_logger(__name__) _EMBEDDER...

[View in documentation](modeling_realm.py_docs.md)

### `RealmEmbedder`

Occurrences: 8

Context: ...dderOutput(ModelOutput):     """     Outputs of [`RealmEmbedder`] models.      Args:         projected_score (`to...

[View in documentation](modeling_realm.py_docs.md)

### `RealmEmbedderOutput`

Occurrences: 4

Context: ...)         return pooled_output   @dataclass class RealmEmbedderOutput(ModelOutput):     """     Outputs of [`RealmEmbed...

[View in documentation](modeling_realm.py_docs.md)

### `RealmEmbeddings`

Occurrences: 2

Context: ...d-scorer" _CONFIG_FOR_DOC = "RealmConfig"   class RealmEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_realm.py_docs.md)

### `RealmEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class RealmEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_realm.py_docs.md)

### `RealmForOpenQA`

Occurrences: 6

Context: ...nQAOutput(ModelOutput):     """      Outputs of [`RealmForOpenQA`] models.      Args:         reader_output (`dict...

[View in documentation](modeling_realm.py_docs.md)

### `RealmIntermediate`

Occurrences: 2

Context: ... if we output them         return outputs   class RealmIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_realm.py_docs.md)

### `RealmKnowledgeAugEncoder`

Occurrences: 4

Context: ...     " loss.",     REALM_START_DOCSTRING, ) class RealmKnowledgeAugEncoder(RealmPreTrainedModel):     _tied_weights_keys = {...

[View in documentation](modeling_realm.py_docs.md)

### `RealmLMPredictionHead`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class RealmLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_realm.py_docs.md)

### `RealmLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class RealmLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_realm.py_docs.md)

### `RealmModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in RealmModel forward() function)             attention_scores ...

[View in documentation](modeling_realm.py_docs.md)

### `RealmOnlyMLMHead`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class RealmOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_realm.py_docs.md)

### `RealmOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class RealmOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_realm.py_docs.md)

### `RealmPooler`

Occurrences: 2

Context: ...ttentions=all_cross_attentions,         )   class RealmPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_realm.py_docs.md)

### `RealmPreTrainedModel`

Occurrences: 8

Context: ...delOutput`] instead of a plain tuple. """   class RealmPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_realm.py_docs.md)

### `RealmPredictionHeadTransform`

Occurrences: 2

Context: ...er_ids: Optional[torch.LongTensor] = None   class RealmPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_realm.py_docs.md)

### `RealmReader`

Occurrences: 6

Context: ...aderOutput(ModelOutput):     """     Outputs of [`RealmReader`] models.      Args:         loss (`torch.FloatTe...

[View in documentation](modeling_realm.py_docs.md)

### `RealmReaderOutput`

Occurrences: 4

Context: ...onal[torch.FloatTensor] = None   @dataclass class RealmReaderOutput(ModelOutput):     """     Outputs of [`RealmReade...

[View in documentation](modeling_realm.py_docs.md)

### `RealmReaderProjection`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class RealmReaderProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_realm.py_docs.md)

### `RealmRetriever`

Occurrences: 2

Context: ...     >>> from transformers import RealmForOpenQA, RealmRetriever, AutoTokenizer          >>> retriever = RealmRetr...

[View in documentation](modeling_realm.py_docs.md)

### `RealmScorer`

Occurrences: 6

Context: ...orerOutput(ModelOutput):     """     Outputs of [`RealmScorer`] models.      Args:         relevance_score (`to...

[View in documentation](modeling_realm.py_docs.md)

### `RealmScorerOutput`

Occurrences: 4

Context: ...ple[torch.FloatTensor]] = None   @dataclass class RealmScorerOutput(ModelOutput):     """     Outputs of [`RealmScore...

[View in documentation](modeling_realm.py_docs.md)

### `RealmScorerProjection`

Occurrences: 2

Context: ..._output)         return prediction_scores   class RealmScorerProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_realm.py_docs.md)

### `RealmSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class RealmSelfAttention(nn.Module):     def __init__(self, config, positi...

[View in documentation](modeling_realm.py_docs.md)

### `RealmSelfOutput`

Occurrences: 2

Context: ...(past_key_values,)         return outputs   class RealmSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_realm.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_realm.py_docs.md)

### `__init__`

Occurrences: 40

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_realm.py_docs.md)

### `_flatten_inputs`

Occurrences: 3

Context: ...lmConfig     base_model_prefix = "realm"      def _flatten_inputs(self, *inputs):         """Flatten inputs' shape ...

[View in documentation](modeling_realm.py_docs.md)

### `_prune_heads`

Occurrences: 1

Context: ... self.embeddings.word_embeddings = value      def _prune_heads(self, heads_to_prune):         """         Prunes...

[View in documentation](modeling_realm.py_docs.md)

### `_spans_given_width`

Occurrences: 2

Context: ..., max_sequence_len = masks.shape              def _spans_given_width(width):                 current_starts = torch.ar...

[View in documentation](modeling_realm.py_docs.md)

### `add_cross_attention`

Occurrences: 6

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_realm.py_docs.md)

### `add_pooling_layer`

Occurrences: 2

Context: ...cstrings.     """      def __init__(self, config, add_pooling_layer=True):         super().__init__(config)         s...

[View in documentation](modeling_realm.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ......     ["alan mathison turing"],         ...     add_special_tokens=False,         ...     return_token_type_ids=Fals...

[View in documentation](modeling_realm.py_docs.md)

### `add_start_docstrings`

Occurrences: 6

Context: ...t apply_chunking_to_forward from ....utils import add_start_docstrings, add_start_docstrings_to_model_forward, logging, ...

[View in documentation](modeling_realm.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 6

Context: ...rward from ....utils import add_start_docstrings, add_start_docstrings_to_model_forward, logging, replace_return_docstrings from .configu...

[View in documentation](modeling_realm.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_realm.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_realm.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...seModelOutputWithPastAndCrossAttentions]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_realm.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_realm.py_docs.md)

### `answer_ids`

Occurrences: 6

Context: ...en type IDs?](../glossary#token-type-ids)         answer_ids (`list` of shape `(num_answers, answer_length)`, ...

[View in documentation](modeling_realm.py_docs.md)

### `answer_length`

Occurrences: 1

Context: ...       answer_ids (`list` of shape `(num_answers, answer_length)`, *optional*):             Answer ids for comput...

[View in documentation](modeling_realm.py_docs.md)

### `answer_sequence_length`

Occurrences: 1

Context: ...edicted_answer_ids (`torch.LongTensor` of shape `(answer_sequence_length)`):             Predicted answer ids.     """    ...

[View in documentation](modeling_realm.py_docs.md)

### `any_reader_correct`

Occurrences: 2

Context: ...nfig.reader_beam_size],             )             any_reader_correct = torch.any(reader_correct)              retrieve...

[View in documentation](modeling_realm.py_docs.md)

### `any_retriever_correct`

Occurrences: 2

Context: ...      retriever_correct = has_answers             any_retriever_correct = torch.any(retriever_correct)              reade...

[View in documentation](modeling_realm.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...ort PreTrainedModel from ....pytorch_utils import apply_chunking_to_forward from ....utils import add_start_docstrings, add_s...

[View in documentation](modeling_realm.py_docs.md)

### `attention_head_size`

Occurrences: 5

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_realm.py_docs.md)

### `attention_mask`

Occurrences: 39

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_realm.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ...             output_attentions,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_realm.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_realm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.position_embedding_type = position_...

[View in documentation](modeling_realm.py_docs.md)

### `attention_scores`

Occurrences: 10

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_realm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...     models.     """      config: RealmConfig     base_model_prefix = "realm"      def _flatten_inputs(self, *inputs)...

[View in documentation](modeling_realm.py_docs.md)

### `batch_encode_candidates`

Occurrences: 2

Context: ...s="pt")         >>> candidates_inputs = tokenizer.batch_encode_candidates(candidates_texts, max_length=10, return_tensors="...

[View in documentation](modeling_realm.py_docs.md)

### `batch_scores`

Occurrences: 2

Context: ...ion starts.         # [1, block_emb_size]         batch_scores = torch.einsum("BD,QD->QB", self.block_emb, quest...

[View in documentation](modeling_realm.py_docs.md)

### `batch_size`

Occurrences: 44

Context: ...  projected_score (`torch.FloatTensor` of shape `(batch_size, config.retriever_proj_size)`):              Proj...

[View in documentation](modeling_realm.py_docs.md)

### `block_emb`

Occurrences: 8

Context: ...onfig)         self.register_buffer(             "block_emb",             torch.zeros(()).new_empty(         ...

[View in documentation](modeling_realm.py_docs.md)

### `block_emb_size`

Occurrences: 1

Context: ...          # CPU computation starts.         # [1, block_emb_size]         batch_scores = torch.einsum("BD,QD->QB",...

[View in documentation](modeling_realm.py_docs.md)

### `block_embedding_to`

Occurrences: 1

Context: ...     return self.config.reader_beam_size      def block_embedding_to(self, device):         """Send `self.block_emb` t...

[View in documentation](modeling_realm.py_docs.md)

### `block_idx`

Occurrences: 4

Context: ... or not a span candidate contains answer.         block_idx (`torch.LongTensor` of shape `()`):             T...

[View in documentation](modeling_realm.py_docs.md)

### `block_mask`

Occurrences: 11

Context: ...= nn.ReLU()      def forward(self, hidden_states, block_mask):         def span_candidates(masks):            ...

[View in documentation](modeling_realm.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_realm.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_realm.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...Loss  from ....activations import ACT2FN from ....cache_utils import Cache from ....modeling_layers import Grad...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_attention_mask`

Occurrences: 4

Context: ...t_ids: Optional[torch.LongTensor] = None,         candidate_attention_mask: Optional[torch.FloatTensor] = None,         cand...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_end_projections`

Occurrences: 2

Context: ...rojection, dim=1, index=candidate_starts)         candidate_end_projections = torch.index_select(end_projection, dim=1, index...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_ends`

Occurrences: 9

Context: ...tates.chunk(2, dim=-1)          candidate_starts, candidate_ends, candidate_mask = span_candidates(block_mask)    ...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_hidden`

Occurrences: 6

Context: ..._projection, dim=1, index=candidate_ends)         candidate_hidden = candidate_start_projections + candidate_end_pro...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_input_ids`

Occurrences: 8

Context: ...n_ids: Optional[torch.LongTensor] = None,         candidate_input_ids: Optional[torch.LongTensor] = None,         candi...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_inputs_embeds`

Occurrences: 5

Context: ...e_ids: Optional[torch.LongTensor] = None,         candidate_inputs_embeds: Optional[torch.FloatTensor] = None,         inpu...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_log_prob`

Occurrences: 2

Context: ...    # [batch_size, num_candidates, 1]             candidate_log_prob = candidate_score.log_softmax(-1).unsqueeze(-1)  ...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_mask`

Occurrences: 2

Context: ...im=-1)          candidate_starts, candidate_ends, candidate_mask = span_candidates(block_mask)          candidate_...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_outputs`

Occurrences: 2

Context: ...mask, candidate_token_type_ids         )          candidate_outputs = self.embedder(             flattened_input_ids,...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_score`

Occurrences: 11

Context: ...ry score derived from the query embedder.         candidate_score (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_seq_len`

Occurrences: 1

Context: ...       )          # [batch_size * num_candidates, candidate_seq_len]         (flattened_input_ids, flattened_attentio...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_start_projections`

Occurrences: 2

Context: ...idate_mask = span_candidates(block_mask)          candidate_start_projections = torch.index_select(start_projection, dim=1, ind...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_starts`

Occurrences: 9

Context: ...jection = hidden_states.chunk(2, dim=-1)          candidate_starts, candidate_ends, candidate_mask = span_candidates...

[View in documentation](modeling_realm.py_docs.md)

### `candidate_token_type_ids`

Occurrences: 4

Context: ...mask: Optional[torch.FloatTensor] = None,         candidate_token_type_ids: Optional[torch.LongTensor] = None,         candi...

[View in documentation](modeling_realm.py_docs.md)

### `candidates_inputs`

Occurrences: 4

Context: ...zer(input_texts, return_tensors="pt")         >>> candidates_inputs = tokenizer.batch_encode_candidates(candidates_te...

[View in documentation](modeling_realm.py_docs.md)

### `candidates_texts`

Occurrences: 2

Context: ..., "What is the item in the picture?"]         >>> candidates_texts = [["Hello world!", "Nice to meet you!"], ["A cut...

[View in documentation](modeling_realm.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_realm.py_docs.md)

### `class`

Occurrences: 29

Context: ...trained-scorer" _CONFIG_FOR_DOC = "RealmConfig"   class RealmEmbeddings(nn.Module):     """Construct the ...

[View in documentation](modeling_realm.py_docs.md)

### `compute_correct_candidates`

Occurrences: 2

Context: ...one and has_answers is not None:              def compute_correct_candidates(candidate_starts, candidate_ends, gold_starts, go...

[View in documentation](modeling_realm.py_docs.md)

### `concat_inputs`

Occurrences: 9

Context: ... answers         has_answers, start_pos, end_pos, concat_inputs = self.retriever(             retrieved_block_ids...

[View in documentation](modeling_realm.py_docs.md)

### `config_class`

Occurrences: 5

Context: ...eturn_docstrings(output_type=RealmEmbedderOutput, config_class=_CONFIG_FOR_DOC)     def forward(         self,  ...

[View in documentation](modeling_realm.py_docs.md)

### `configuration_realm`

Occurrences: 1

Context: ...forward, logging, replace_return_docstrings from .configuration_realm import RealmConfig   logger = logging.get_logger(...

[View in documentation](modeling_realm.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_realm.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...None         if self.is_decoder:             # if cross_attention save Tuple(torch.Tensor, torch.Tensor) of all cro...

[View in documentation](modeling_realm.py_docs.md)

### `cross_attention_outputs`

Occurrences: 4

Context: ...past_key_values is not None else None             cross_attention_outputs = self.crossattention(                 attention_...

[View in documentation](modeling_realm.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ..._key_values is not None:             # reuse k,v, cross_attentions             key_layer = past_key_values[0]       ...

[View in documentation](modeling_realm.py_docs.md)

### `cross_attn`

Occurrences: 1

Context: ...attention=True`"                 )              # cross_attn cached key/values tuple is at positions 3,4 of pa...

[View in documentation](modeling_realm.py_docs.md)

### `cross_attn_past_key_values`

Occurrences: 2

Context: ...ositions 3,4 of past_key_values tuple             cross_attn_past_key_values = past_key_values[-2:] if past_key_values is not ...

[View in documentation](modeling_realm.py_docs.md)

### `cross_attn_present_key_value`

Occurrences: 3

Context: ...ttentions if we output attention weights          cross_attn_present_key_value = None         if self.is_decoder and encoder_hid...

[View in documentation](modeling_realm.py_docs.md)

### `current_ends`

Occurrences: 2

Context: ...- width + 1, device=masks.device)                 current_ends = torch.arange(width - 1, max_sequence_len, devic...

[View in documentation](modeling_realm.py_docs.md)

### `current_starts`

Occurrences: 2

Context: ...   def _spans_given_width(width):                 current_starts = torch.arange(max_sequence_len - width + 1, devi...

[View in documentation](modeling_realm.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...LM model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_realm.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...nse. """PyTorch REALM model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_realm.py_docs.md)

### `dense_intermediate`

Occurrences: 2

Context: ...nit__()         self.config = config         self.dense_intermediate = nn.Linear(config.hidden_size, config.span_hidde...

[View in documentation](modeling_realm.py_docs.md)

### `dense_output`

Occurrences: 2

Context: ...n_size, config.span_hidden_size * 2)         self.dense_output = nn.Linear(config.span_hidden_size, 1)         s...

[View in documentation](modeling_realm.py_docs.md)

### `distance_embedding`

Occurrences: 2

Context: ...= config.max_position_embeddings             self.distance_embedding = nn.Embedding(2 * config.max_position_embeddings...

[View in documentation](modeling_realm.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...  encoder_extended_attention_mask = None          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_realm.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_realm.py_docs.md)

### `encoder_attention_mask`

Occurrences: 14

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_realm.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_realm.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...(encoder_hidden_shape, device=device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_realm.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_realm.py_docs.md)

### `encoder_hidden_states`

Occurrences: 17

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_realm.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ..._length=past_key_values_length,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_realm.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_realm.py_docs.md)

### `end_masks`

Occurrences: 2

Context: ...x_select(masks, dim=-1, index=starts)             end_masks = torch.index_select(masks, dim=-1, index=ends)  ...

[View in documentation](modeling_realm.py_docs.md)

### `end_pos`

Occurrences: 8

Context: ...rting position in *RealmReader*'s inputs.         end_pos (`torch.IntTensor` of shape `()`):             Pr...

[View in documentation](modeling_realm.py_docs.md)

### `end_positions`

Occurrences: 10

Context: ...)`, *optional*, returned when `start_positions`, `end_positions`, `has_answers` are provided):             Total ...

[View in documentation](modeling_realm.py_docs.md)

### `end_projection`

Occurrences: 2

Context: ..._len, span_hidden_size]         start_projection, end_projection = hidden_states.chunk(2, dim=-1)          candida...

[View in documentation](modeling_realm.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_realm.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_realm.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_realm.py_docs.md)

### `flattened_attention_mask`

Occurrences: 4

Context: ... candidate_seq_len]         (flattened_input_ids, flattened_attention_mask, flattened_token_type_ids) = self._flatten_inputs...

[View in documentation](modeling_realm.py_docs.md)

### `flattened_input_ids`

Occurrences: 4

Context: ...ize * num_candidates, candidate_seq_len]         (flattened_input_ids, flattened_attention_mask, flattened_token_type_i...

[View in documentation](modeling_realm.py_docs.md)

### `flattened_inputs`

Occurrences: 4

Context: ...inputs' shape to (-1, input_shape[-1])"""         flattened_inputs = []         for tensor in inputs:             if...

[View in documentation](modeling_realm.py_docs.md)

### `flattened_token_type_ids`

Occurrences: 4

Context: ...  (flattened_input_ids, flattened_attention_mask, flattened_token_type_ids) = self._flatten_inputs(             candidate_in...

[View in documentation](modeling_realm.py_docs.md)

### `forward`

Occurrences: 21

Context: ...=torch.long), persistent=False         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_realm.py_docs.md)

### `from`

Occurrences: 22

Context: ... License. """PyTorch REALM model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_realm.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  REALM_IN...

[View in documentation](modeling_realm.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_realm.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          # If a 2D o...

[View in documentation](modeling_realm.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ... a consistency.         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_realm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_realm import RealmConfig   logger = logging.get_logger(__name__) _EMBEDDER_CHECKPOINT_FOR_DOC = "google/...

[View in documentation](modeling_realm.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...realm.embeddings.word_embeddings = value      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_realm.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_realm.py_docs.md)

### `gold_ends`

Occurrences: 3

Context: ...es(candidate_starts, candidate_ends, gold_starts, gold_ends):                 """Compute correct span."""    ...

[View in documentation](modeling_realm.py_docs.md)

### `gold_starts`

Occurrences: 3

Context: ...rect_candidates(candidate_starts, candidate_ends, gold_starts, gold_ends):                 """Compute correct s...

[View in documentation](modeling_realm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_realm.py_docs.md)

### `has_answers`

Occurrences: 13

Context: ...eturned when `start_positions`, `end_positions`, `has_answers` are provided):             Total loss.         r...

[View in documentation](modeling_realm.py_docs.md)

### `heads_to_prune`

Occurrences: 3

Context: ...rd_embeddings = value      def _prune_heads(self, heads_to_prune):         """         Prunes heads of the model. ...

[View in documentation](modeling_realm.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_realm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_realm.py_docs.md)

### `hidden_size`

Occurrences: 31

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_realm.py_docs.md)

### `hidden_states`

Occurrences: 83

Context: ... 2, 1, 3)      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_realm.py_docs.md)

### `ignored_index`

Occurrences: 3

Context: ...    # `-1` is reserved for no answer.             ignored_index = sequence_output.size(1)             start_posit...

[View in documentation](modeling_realm.py_docs.md)

### `index_select`

Occurrences: 7

Context: ...evals, num_spans]             start_masks = torch.index_select(masks, dim=-1, index=starts)             end_mask...

[View in documentation](modeling_realm.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...lueError("You have to specify either input_ids or input_embeds.")          if candidate_input_ids is None and ca...

[View in documentation](modeling_realm.py_docs.md)

### `input_ids`

Occurrences: 42

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_realm.py_docs.md)

### `input_shape`

Occurrences: 14

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_realm.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_realm.py_docs.md)

### `input_texts`

Occurrences: 2

Context: ... # batch_size = 2, num_candidates = 2         >>> input_texts = ["How are you?", "What is the item in the pictu...

[View in documentation](modeling_realm.py_docs.md)

### `inputs_embeds`

Occurrences: 29

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_realm.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_realm.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_realm.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_realm.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_realm.py_docs.md)

### `is_correct`

Occurrences: 2

Context: ...d), 1)              def marginal_log_loss(logits, is_correct):                 """Loss based on the negative m...

[View in documentation](modeling_realm.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...der's padding tokens are not attended to.         is_cross_attention = encoder_hidden_states is not None          if i...

[View in documentation](modeling_realm.py_docs.md)

### `is_decoder`

Occurrences: 12

Context: ...ings - 1, self.attention_head_size)          self.is_decoder = config.is_decoder      def transpose_for_scores...

[View in documentation](modeling_realm.py_docs.md)

### `is_gold_end`

Occurrences: 2

Context: ...old_starts, -1)                 )                 is_gold_end = torch.eq(                     torch.unsqueeze(t...

[View in documentation](modeling_realm.py_docs.md)

### `is_gold_start`

Occurrences: 2

Context: ...ize, num_answers, num_candidates]                 is_gold_start = torch.eq(                     torch.unsqueeze(t...

[View in documentation](modeling_realm.py_docs.md)

### `joint_gold_log_prob`

Occurrences: 2

Context: ..._size, num_candidates, joint_seq_len]             joint_gold_log_prob = candidate_log_prob + masked_lm_log_prob        ...

[View in documentation](modeling_realm.py_docs.md)

### `joint_output`

Occurrences: 2

Context: ...m_candidates, joint_seq_len, hidden_size]         joint_output = joint_outputs[0]         # [batch_size * num_ca...

[View in documentation](modeling_realm.py_docs.md)

### `joint_outputs`

Occurrences: 5

Context: ...attention_mask, token_type_ids         )          joint_outputs = self.realm(             flattened_input_ids,   ...

[View in documentation](modeling_realm.py_docs.md)

### `joint_seq_len`

Occurrences: 8

Context: ...       )          # [batch_size * num_candidates, joint_seq_len, hidden_size]         joint_output = joint_output...

[View in documentation](modeling_realm.py_docs.md)

### `key_layer`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_layer = past_key_values[0]             value_layer = pa...

[View in documentation](modeling_realm.py_docs.md)

### `key_length`

Occurrences: 3

Context: ...= "relative_key_query":             query_length, key_length = query_layer.shape[2], key_layer.shape[2]       ...

[View in documentation](modeling_realm.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=next_d...

[View in documentation](modeling_realm.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ..._cache = () if use_cache else None         for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_realm.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_realm.py_docs.md)

### `layer_normalization`

Occurrences: 2

Context: ...n.Linear(config.span_hidden_size, 1)         self.layer_normalization = nn.LayerNorm(config.span_hidden_size, eps=confi...

[View in documentation](modeling_realm.py_docs.md)

### `layer_num`

Occurrences: 1

Context: ...unes heads of the model. heads_to_prune: dict of {layer_num: list of heads to prune in this layer} See base  ...

[View in documentation](modeling_realm.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...key_value + cross_attn_present_key_value          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_realm.py_docs.md)

### `layer_outputs`

Occurrences: 5

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_realm.py_docs.md)

### `log_denominator`

Occurrences: 2

Context: ...ect, dtype=logits.dtype), dim=-1)                 log_denominator = torch.logsumexp(logits, dim=-1)                ...

[View in documentation](modeling_realm.py_docs.md)

### `log_numerator`

Occurrences: 2

Context: ...(dtype).min                  # []                 log_numerator = torch.logsumexp(logits + mask_to_score(is_corre...

[View in documentation](modeling_realm.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...             candidate_log_prob = candidate_score.log_softmax(-1).unsqueeze(-1)             # [batch_size, num_...

[View in documentation](modeling_realm.py_docs.md)

### `logical_and`

Occurrences: 1

Context: ...andidates]                 return torch.any(torch.logical_and(is_gold_start, is_gold_end), 1)              def ...

[View in documentation](modeling_realm.py_docs.md)

### `logical_and_`

Occurrences: 1

Context: ....reader.device)         block_mask.logical_not_().logical_and_(concat_inputs.token_type_ids.type(torch.bool))   ...

[View in documentation](modeling_realm.py_docs.md)

### `logical_not_`

Occurrences: 1

Context: ....to(device=self.reader.device)         block_mask.logical_not_().logical_and_(concat_inputs.token_type_ids.type(...

[View in documentation](modeling_realm.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...    # Compute marginal log-likelihood             loss_fct = CrossEntropyLoss(reduction="none")  # -100 inde...

[View in documentation](modeling_realm.py_docs.md)

### `marginal_gold_log_probs`

Occurrences: 2

Context: ...        # [batch_size, joint_seq_len]             marginal_gold_log_probs = joint_gold_log_prob.logsumexp(1)             # ...

[View in documentation](modeling_realm.py_docs.md)

### `marginal_log_loss`

Occurrences: 3

Context: ...(is_gold_start, is_gold_end), 1)              def marginal_log_loss(logits, is_correct):                 """Loss base...

[View in documentation](modeling_realm.py_docs.md)

### `mask_to_score`

Occurrences: 4

Context: ...     return starts, ends, span_masks          def mask_to_score(mask, dtype=torch.float32):             return (1...

[View in documentation](modeling_realm.py_docs.md)

### `masked_lm_log_prob`

Occurrences: 2

Context: ..._size, num_candidates, joint_seq_len]             masked_lm_log_prob = -loss_fct(mlm_logits, mlm_targets).view(       ...

[View in documentation](modeling_realm.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...       candidate_score = relevance_score          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_realm.py_docs.md)

### `math`

Occurrences: 2

Context: ...r the License. """PyTorch REALM model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_realm.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...kenizer.batch_encode_candidates(candidates_texts, max_length=10, return_tensors="pt")          >>> outputs = m...

[View in documentation](modeling_realm.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_realm.py_docs.md)

### `max_sequence_len`

Occurrences: 6

Context: ...s:                 masks: <bool> [num_retrievals, max_sequence_len]              Returns:                 starts: <i...

[View in documentation](modeling_realm.py_docs.md)

### `max_span_width`

Occurrences: 3

Context: ...ans_given_width(w + 1) for w in range(self.config.max_span_width)))              # [num_spans]             starts ...

[View in documentation](modeling_realm.py_docs.md)

### `mixed_query_layer`

Occurrences: 2

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         mixed_query_layer = self.query(hidden_states)          # If this is...

[View in documentation](modeling_realm.py_docs.md)

### `mlm_logits`

Occurrences: 2

Context: ...ndidates * joint_seq_len, vocab_size]             mlm_logits = prediction_scores.view(-1, self.config.vocab_si...

[View in documentation](modeling_realm.py_docs.md)

### `mlm_mask`

Occurrences: 8

Context: ...abels: Optional[torch.LongTensor] = None,         mlm_mask: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_realm.py_docs.md)

### `mlm_targets`

Occurrences: 2

Context: ...ize * num_candidates * joint_seq_len]             mlm_targets = labels.tile(1, self.config.num_candidates).view...

[View in documentation](modeling_realm.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ACT2FN from ....cache_utils import Cache from ....modeling_layers import GradientCheckpointingLayer from ....modeli...

[View in documentation](modeling_realm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...layers import GradientCheckpointingLayer from ....modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_realm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...,     MaskedLMOutput,     ModelOutput, ) from ....modeling_utils import PreTrainedModel from ....pytorch_utils imp...

[View in documentation](modeling_realm.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_realm.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_realm.py_docs.md)

### `new_empty`

Occurrences: 1

Context: ...         "block_emb",             torch.zeros(()).new_empty(                 size=(config.num_block_records, ...

[View in documentation](modeling_realm.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...s(self, x: torch.Tensor) -> torch.Tensor:         new_x_shape = x.size()[:-1] + (self.num_attention_heads, self...

[View in documentation](modeling_realm.py_docs.md)

### `next_decoder_cache`

Occurrences: 4

Context: ...     )                 use_cache = False          next_decoder_cache = () if use_cache else None         for i, layer_...

[View in documentation](modeling_realm.py_docs.md)

### `num_answers`

Occurrences: 2

Context: ...ect span."""                 # [reader_beam_size, num_answers, num_candidates]                 is_gold_start = ...

[View in documentation](modeling_realm.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_realm.py_docs.md)

### `num_block_records`

Occurrences: 1

Context: ...zeros(()).new_empty(                 size=(config.num_block_records, config.retriever_proj_size),                 dty...

[View in documentation](modeling_realm.py_docs.md)

### `num_candidates`

Occurrences: 38

Context: ...`torch.FloatTensor` of shape `(batch_size, config.num_candidates)`):             The relevance score of document c...

[View in documentation](modeling_realm.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,             sequence_length)`. ...

[View in documentation](modeling_realm.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...uleList([RealmLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_realm.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels          self.realm = RealmBe...

[View in documentation](modeling_realm.py_docs.md)

### `num_retrievals`

Occurrences: 3

Context: ...             Args:                 masks: <bool> [num_retrievals, max_sequence_len]              Returns:         ...

[View in documentation](modeling_realm.py_docs.md)

### `num_spans`

Occurrences: 5

Context: ...        Returns:                 starts: <int32> [num_spans] ends: <int32> [num_spans] span_masks: <int32> [n...

[View in documentation](modeling_realm.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...lm_mask is None:                 mlm_mask = torch.ones_like(labels, dtype=torch.float32)             else:   ...

[View in documentation](modeling_realm.py_docs.md)

### `output_attentions`

Occurrences: 39

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_realm.py_docs.md)

### `output_hidden_states`

Occurrences: 30

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_realm.py_docs.md)

### `output_type`

Occurrences: 5

Context: ...sequence_length"))     @replace_return_docstrings(output_type=RealmEmbedderOutput, config_class=_CONFIG_FOR_DOC...

[View in documentation](modeling_realm.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_realm.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_realm.py_docs.md)

### `past_key_values`

Occurrences: 31

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_realm.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if input...

[View in documentation](modeling_realm.py_docs.md)

### `pooled_output`

Occurrences: 7

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_realm.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             past_key_values=encode...

[View in documentation](modeling_realm.py_docs.md)

### `position_embedding_type`

Occurrences: 17

Context: ... memory and exported when serialized         self.position_embedding_type = getattr(config, "position_embedding_type", "abs...

[View in documentation](modeling_realm.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_realm.py_docs.md)

### `position_ids`

Occurrences: 27

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_realm.py_docs.md)

### `position_ids_l`

Occurrences: 3

Context: ...hape[2]             if use_cache:                 position_ids_l = torch.tensor(key_length - 1, dtype=torch.long, ...

[View in documentation](modeling_realm.py_docs.md)

### `position_ids_r`

Occurrences: 2

Context: ...ice=hidden_states.device).view(-1, 1)             position_ids_r = torch.arange(key_length, dtype=torch.long, devi...

[View in documentation](modeling_realm.py_docs.md)

### `positional_embedding`

Occurrences: 6

Context: ...ce = position_ids_l - position_ids_r              positional_embedding = self.distance_embedding(distance + self.max_pos...

[View in documentation](modeling_realm.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...tialized here to keep a consistency.         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_realm.py_docs.md)

### `predicted_answer`

Occurrences: 1

Context: ...er_ids=answer_ids, return_dict=False)         >>> predicted_answer = tokenizer.decode(predicted_answer_ids)         ...

[View in documentation](modeling_realm.py_docs.md)

### `predicted_answer_ids`

Occurrences: 8

Context: ...tput (`dict`):             Reader output.         predicted_answer_ids (`torch.LongTensor` of shape `(answer_sequence_le...

[View in documentation](modeling_realm.py_docs.md)

### `predicted_block`

Occurrences: 2

Context: ...             return_dict=True,         )          predicted_block = concat_inputs.input_ids[reader_output.block_idx...

[View in documentation](modeling_realm.py_docs.md)

### `predicted_block_index`

Occurrences: 3

Context: ...r_logits += retriever_logits         # []         predicted_block_index = torch.argmax(torch.max(reader_logits, dim=1).va...

[View in documentation](modeling_realm.py_docs.md)

### `predicted_candidate`

Occurrences: 5

Context: ...eader_logits, dim=1).values)         # []         predicted_candidate = torch.argmax(torch.max(reader_logits, dim=0).va...

[View in documentation](modeling_realm.py_docs.md)

### `predicted_end`

Occurrences: 3

Context: ... index=predicted_candidate)         # [1]         predicted_end = torch.index_select(candidate_ends, dim=0, index...

[View in documentation](modeling_realm.py_docs.md)

### `predicted_start`

Occurrences: 3

Context: ...ader_logits, dim=0).values)         # [1]         predicted_start = torch.index_select(candidate_starts, dim=0, ind...

[View in documentation](modeling_realm.py_docs.md)

### `prediction_scores`

Occurrences: 6

Context: ...      def forward(self, sequence_output):         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_realm.py_docs.md)

### `present_key_value`

Occurrences: 5

Context: ...utputs = self_attention_outputs[1:-1]             present_key_value = self_attention_outputs[-1]         else:       ...

[View in documentation](modeling_realm.py_docs.md)

### `projected_score`

Occurrences: 8

Context: ...s of [`RealmEmbedder`] models.      Args:         projected_score (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_realm.py_docs.md)

### `projection_size`

Occurrences: 2

Context: ...on_mask, return_dict=True         )         # [1, projection_size]         question_projection = question_outputs[0...

[View in documentation](modeling_realm.py_docs.md)

### `prune_heads`

Occurrences: 1

Context: ...:             self.encoder.layer[layer].attention.prune_heads(heads)      def forward(         self,         in...

[View in documentation](modeling_realm.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ......modeling_utils import PreTrainedModel from ....pytorch_utils import apply_chunking_to_forward from ....utils i...

[View in documentation](modeling_realm.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ... self.cls = RealmOnlyMLMHead(config)         self.qa_outputs = RealmReaderProjection(config)          self.pos...

[View in documentation](modeling_realm.py_docs.md)

### `query_embedder`

Occurrences: 6

Context: ...RealmPreTrainedModel):     r"""     Args:         query_embedder ([`RealmEmbedder`]):             Embedder for inp...

[View in documentation](modeling_realm.py_docs.md)

### `query_layer`

Occurrences: 6

Context: ...se_for_scores(self.value(hidden_states))          query_layer = self.transpose_for_scores(mixed_query_layer)   ...

[View in documentation](modeling_realm.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...bedding_type == "relative_key_query":             query_length, key_length = query_layer.shape[2], key_layer.sha...

[View in documentation](modeling_realm.py_docs.md)

### `query_outputs`

Occurrences: 2

Context: ..._input_ids or candidate_inputs_embeds.")          query_outputs = self.query_embedder(             input_ids,    ...

[View in documentation](modeling_realm.py_docs.md)

### `query_score`

Occurrences: 7

Context: ... of document candidates (before softmax).         query_score (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_realm.py_docs.md)

### `question_ids`

Occurrences: 2

Context: ... pioneer in modern computer science?"         >>> question_ids = tokenizer([question], return_tensors="pt")     ...

[View in documentation](modeling_realm.py_docs.md)

### `question_outputs`

Occurrences: 2

Context: ...he batch_size of the inputs must be 1.")          question_outputs = self.embedder(             input_ids=input_ids,...

[View in documentation](modeling_realm.py_docs.md)

### `question_projection`

Occurrences: 3

Context: ...         )         # [1, projection_size]         question_projection = question_outputs[0]          # CPU computation ...

[View in documentation](modeling_realm.py_docs.md)

### `reader_beam_size`

Occurrences: 21

Context: ...der_correct (`torch.BoolTensor` of shape `(config.reader_beam_size, num_candidates)`, *optional*):             Wheth...

[View in documentation](modeling_realm.py_docs.md)

### `reader_correct`

Occurrences: 9

Context: ...or not an evidence block contains answer.         reader_correct (`torch.BoolTensor` of shape `(config.reader_beam...

[View in documentation](modeling_realm.py_docs.md)

### `reader_layer_norm_eps`

Occurrences: 1

Context: ... nn.LayerNorm(config.span_hidden_size, eps=config.reader_layer_norm_eps)         self.relu = nn.ReLU()      def forward(s...

[View in documentation](modeling_realm.py_docs.md)

### `reader_logits`

Occurrences: 9

Context: ...     # [reader_beam_size, num_candidates]         reader_logits = self.dense_output(candidate_hidden).squeeze(-1)...

[View in documentation](modeling_realm.py_docs.md)

### `reader_loss`

Occurrences: 9

Context: ...re provided):             Retriever loss.         reader_loss (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_realm.py_docs.md)

### `reader_output`

Occurrences: 11

Context: ... of [`RealmForOpenQA`] models.      Args:         reader_output (`dict`):             Reader output.         pred...

[View in documentation](modeling_realm.py_docs.md)

### `reader_seq_len`

Occurrences: 1

Context: ...(), input_ids, answer_ids, max_length=self.config.reader_seq_len         )          concat_inputs = concat_inputs....

[View in documentation](modeling_realm.py_docs.md)

### `realm_outputs`

Occurrences: 5

Context: ...ot None else self.config.use_return_dict          realm_outputs = self.realm(             input_ids,             ...

[View in documentation](modeling_realm.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...osition_embedding_type", "absolute")         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_realm.py_docs.md)

### `relative_key`

Occurrences: 3

Context: ...    )         if self.position_embedding_type == "relative_key" or self.position_embedding_type == "relative_key...

[View in documentation](modeling_realm.py_docs.md)

### `relative_key_query`

Occurrences: 3

Context: ...relative_key" or self.position_embedding_type == "relative_key_query":             self.max_position_embeddings = conf...

[View in documentation](modeling_realm.py_docs.md)

### `relative_position_scores`

Occurrences: 2

Context: ...embedding_type == "relative_key":                 relative_position_scores = torch.einsum("bhld,lrd->bhlr", query_layer, pos...

[View in documentation](modeling_realm.py_docs.md)

### `relative_position_scores_key`

Occurrences: 2

Context: ...uery_layer, positional_embedding)                 relative_position_scores_key = torch.einsum("bhrd,lrd->bhlr", key_layer, posit...

[View in documentation](modeling_realm.py_docs.md)

### `relative_position_scores_query`

Occurrences: 2

Context: ...ing_type == "relative_key_query":                 relative_position_scores_query = torch.einsum("bhld,lrd->bhlr", query_layer, pos...

[View in documentation](modeling_realm.py_docs.md)

### `relevance_score`

Occurrences: 20

Context: ...uts of [`RealmScorer`] models.      Args:         relevance_score (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_realm.py_docs.md)

### `replace_return_docstrings`

Occurrences: 6

Context: ..., add_start_docstrings_to_model_forward, logging, replace_return_docstrings from .configuration_realm import RealmConfig   lo...

[View in documentation](modeling_realm.py_docs.md)

### `retrieved_block_emb`

Occurrences: 2

Context: ...  # [searcher_beam_size, projection_size]         retrieved_block_emb = torch.index_select(self.block_emb, dim=0, index...

[View in documentation](modeling_realm.py_docs.md)

### `retrieved_block_ids`

Occurrences: 5

Context: ...ce))         # [1, searcher_beam_size]         _, retrieved_block_ids = torch.topk(batch_scores, k=self.searcher_beam_s...

[View in documentation](modeling_realm.py_docs.md)

### `retrieved_logits`

Occurrences: 2

Context: ...r.device)          # [searcher_beam_size]         retrieved_logits = torch.einsum(             "D,BD->B", question_p...

[View in documentation](modeling_realm.py_docs.md)

### `retriever_correct`

Occurrences: 9

Context: ...` are provided):             Reader loss.         retriever_correct (`torch.BoolTensor` of shape `(config.searcher_be...

[View in documentation](modeling_realm.py_docs.md)

### `retriever_logits`

Occurrences: 2

Context: ...      )         # [searcher_beam_size, 1]         retriever_logits = torch.unsqueeze(relevance_score[0 : self.config...

[View in documentation](modeling_realm.py_docs.md)

### `retriever_loss`

Occurrences: 9

Context: ...s` are provided):             Total loss.         retriever_loss (`torch.FloatTensor` of shape `(1,)`, *optional*,...

[View in documentation](modeling_realm.py_docs.md)

### `retriever_proj_size`

Occurrences: 11

Context: ...`torch.FloatTensor` of shape `(batch_size, config.retriever_proj_size)`):              Projected score.         hidden_...

[View in documentation](modeling_realm.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...     return_token_type_ids=False,         ...     return_attention_mask=False,         ... ).input_ids          >>> reade...

[View in documentation](modeling_realm.py_docs.md)

### `return_dict`

Occurrences: 49

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple[torc...

[View in documentation](modeling_realm.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_realm.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ......     add_special_tokens=False,         ...     return_token_type_ids=False,         ...     return_attention_mask=Fals...

[View in documentation](modeling_realm.py_docs.md)

### `searcher_beam_size`

Occurrences: 14

Context: ...ver_correct (`torch.BoolTensor` of shape `(config.searcher_beam_size,)`, *optional*):             Whether or not an ev...

[View in documentation](modeling_realm.py_docs.md)

### `self_attention_outputs`

Occurrences: 5

Context: ... if past_key_values is not None else None         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_realm.py_docs.md)

### `self_attn_past_key_values`

Occurrences: 2

Context: ...ched key/values tuple is at positions 1,2         self_attn_past_key_values = past_key_values[:2] if past_key_values is not N...

[View in documentation](modeling_realm.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...l] = False,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_realm.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = RealmAttention(confi...

[View in documentation](modeling_realm.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_realm.py_docs.md)

### `sequence_length`

Occurrences: 20

Context: ...of each layer) of             shape `(batch_size, sequence_length, hidden_size)`.              Hidden-states of the...

[View in documentation](modeling_realm.py_docs.md)

### `sequence_output`

Occurrences: 9

Context: ...lmLMPredictionHead(config)      def forward(self, sequence_output):         prediction_scores = self.predictions(se...

[View in documentation](modeling_realm.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_realm.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_realm.py_docs.md)

### `span_candidates`

Occurrences: 2

Context: ...ard(self, hidden_states, block_mask):         def span_candidates(masks):             """             Generate span...

[View in documentation](modeling_realm.py_docs.md)

### `span_hidden_size`

Occurrences: 7

Context: ...termediate = nn.Linear(config.hidden_size, config.span_hidden_size * 2)         self.dense_output = nn.Linear(config...

[View in documentation](modeling_realm.py_docs.md)

### `span_masks`

Occurrences: 3

Context: ...ts: <int32> [num_spans] ends: <int32> [num_spans] span_masks: <int32> [num_retrievals, num_spans]             ...

[View in documentation](modeling_realm.py_docs.md)

### `special_tokens_mask`

Occurrences: 1

Context: ...reader.device)         block_mask = concat_inputs.special_tokens_mask.type(torch.bool).to(device=self.reader.device)   ...

[View in documentation](modeling_realm.py_docs.md)

### `start_masks`

Occurrences: 2

Context: ...        # [num_retrievals, num_spans]             start_masks = torch.index_select(masks, dim=-1, index=starts)...

[View in documentation](modeling_realm.py_docs.md)

### `start_pos`

Occurrences: 8

Context: ...hich the predicted answer is most likely.         start_pos (`torch.IntTensor` of shape `()`):             Pr...

[View in documentation](modeling_realm.py_docs.md)

### `start_positions`

Occurrences: 10

Context: ...nsor` of shape `(1,)`, *optional*, returned when `start_positions`, `end_positions`, `has_answers` are provided):  ...

[View in documentation](modeling_realm.py_docs.md)

### `start_projection`

Occurrences: 2

Context: ...size, max_sequence_len, span_hidden_size]         start_projection, end_projection = hidden_states.chunk(2, dim=-1) ...

[View in documentation](modeling_realm.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_realm.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_realm.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_realm.py_docs.md)

### `token_type_ids`

Occurrences: 41

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_realm.py_docs.md)

### `torch`

Occurrences: 228

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_realm.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ....activations imp...

[View in documentation](modeling_realm.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ..._ends, dim=0, index=predicted_candidate)          total_loss = None         retriever_loss = None         read...

[View in documentation](modeling_realm.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_realm.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, RealmEmbedder         >>> i...

[View in documentation](modeling_realm.py_docs.md)

### `transpose_for_scores`

Occurrences: 8

Context: ...     self.is_decoder = config.is_decoder      def transpose_for_scores(self, x: torch.Tensor) -> torch.Tensor:         n...

[View in documentation](modeling_realm.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_realm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_realm.py_docs.md)

### `use_cache`

Occurrences: 17

Context: ....transpose_for_scores(mixed_query_layer)          use_cache = past_key_values is not None         if self.is_...

[View in documentation](modeling_realm.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.config.is_decoder:             u...

[View in documentation](modeling_realm.py_docs.md)

### `value_layer`

Occurrences: 8

Context: ...       key_layer = past_key_values[0]             value_layer = past_key_values[1]             attention_mask =...

[View in documentation](modeling_realm.py_docs.md)

### `value_states`

Occurrences: 5

Context: ....Tensor, torch.Tensor) of all cross attention key/value_states.             # Further calls to cross_attention l...

[View in documentation](modeling_realm.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_realm.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_realm.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_realm.py_docs.md)

### `with`

Occurrences: 10

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_realm.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_realm.py_docs.md)

### `word_embeddings`

Occurrences: 10

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_realm.py_docs.md)

