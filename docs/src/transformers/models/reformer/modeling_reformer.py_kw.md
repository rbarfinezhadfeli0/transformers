# Keywords: modeling_reformer.py

**File**: `src/transformers/models/reformer/modeling_reformer.py`
**Keywords extracted**: 394

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...generation import GenerationMixin from .....

[View in documentation](modeling_reformer.py_docs.md)

### `AttentionOutput`

Occurrences: 3

Context: ...ionOutput", ["hidden_states", "attention_probs"]) AttentionOutput = namedtuple("AttentionOutput", ["hidden_states",...

[View in documentation](modeling_reformer.py_docs.md)

### `AutoTokenizer`

Occurrences: 9

Context: ...gth.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_reformer.py_docs.md)

### `AxialPositionEmbeddings`

Occurrences: 3

Context: ...es from ['lsh', 'local'] only."         )   class AxialPositionEmbeddings(nn.Module):     """     Constructs axial position...

[View in documentation](modeling_reformer.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...rad.function import Function from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_reformer.py_docs.md)

### `BatchSize`

Occurrences: 1

Context: ...buckets, dim=-1)          # bucket_idx has shape: BatchSize x NumAttnHeads x NumHashes x SequenceLength      ...

[View in documentation](modeling_reformer.py_docs.md)

### `CausalLMOutput`

Occurrences: 2

Context: ...t GenerationMixin from ...modeling_outputs import CausalLMOutput, MaskedLMOutput, QuestionAnsweringModelOutput, Se...

[View in documentation](modeling_reformer.py_docs.md)

### `ChunkReformerFeedForward`

Occurrences: 2

Context: ...lf.training)         return hidden_states   class ChunkReformerFeedForward(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_reformer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ... Function from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_reformer.py_docs.md)

### `EfficientAttentionMixin`

Occurrences: 3

Context: ...tion_embeddings         return embeddings   class EfficientAttentionMixin:     """     A few utilities for nn.Modules in Re...

[View in documentation](modeling_reformer.py_docs.md)

### `FloatTensor`

Occurrences: 19

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, num_predict, hidden_size)...

[View in documentation](modeling_reformer.py_docs.md)

### `Function`

Occurrences: 3

Context: ...rch import nn from torch.autograd.function import Function from torch.nn import BCEWithLogitsLoss, CrossEntr...

[View in documentation](modeling_reformer.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...tivations import ACT2FN from ...generation import GenerationMixin from ...modeling_outputs import CausalLMOutput, M...

[View in documentation](modeling_reformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2020 The Trax Authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modeling_reformer.py_docs.md)

### `Iterable`

Occurrences: 2

Context: ...ons import namedtuple from collections.abc import Iterable from dataclasses import dataclass from functools ...

[View in documentation](modeling_reformer.py_docs.md)

### `LSHSelfAttention`

Occurrences: 5

Context: ...of [3, 4], but is: {len(vectors.shape)}")   class LSHSelfAttention(nn.Module, EfficientAttentionMixin):     def __in...

[View in documentation](modeling_reformer.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ... config.attn_layers          self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_reformer.py_docs.md)

### `LocalSelfAttention`

Occurrences: 4

Context: ...grad_out_vectors, grad_logits, None, None   class LocalSelfAttention(nn.Module, EfficientAttentionMixin):     def __in...

[View in documentation](modeling_reformer.py_docs.md)

### `LocalSelfAttentionOutput`

Occurrences: 3

Context: ... ["hidden_states", "attention_probs", "buckets"]) LocalSelfAttentionOutput = namedtuple("LocalSelfAttentionOutput", ["hidden...

[View in documentation](modeling_reformer.py_docs.md)

### `LongTensor`

Occurrences: 17

Context: ...ngth`.     past_buckets_states (`list[tuple(torch.LongTensor, torch.FloatTensor)]`, *optional*, returned when ...

[View in documentation](modeling_reformer.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...ls import (     DUMMY_INPUTS,     DUMMY_MASK,     ModelOutput,     auto_docstring,     logging, ) from .configu...

[View in documentation](modeling_reformer.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...fig.hidden_dropout_prob          self.layers = nn.ModuleList([ReformerLayer(config, i) for i in range(config.n...

[View in documentation](modeling_reformer.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ....local_attn_chunk_length)     else:         raise NotImplementedError(             f"Only attn layer types 'lsh' and 'l...

[View in documentation](modeling_reformer.py_docs.md)

### `NumAttn`

Occurrences: 3

Context: ...er)          # get logits and dots         # (BS, NumAttn, NumHash x NumChunk, Chunk_L x Hidden),(BS, NumAt...

[View in documentation](modeling_reformer.py_docs.md)

### `NumAttnHeads`

Occurrences: 1

Context: ...=-1)          # bucket_idx has shape: BatchSize x NumAttnHeads x NumHashes x SequenceLength         assert bucke...

[View in documentation](modeling_reformer.py_docs.md)

### `NumChunk`

Occurrences: 3

Context: ...logits and dots         # (BS, NumAttn, NumHash x NumChunk, Chunk_L x Hidden),(BS, NumAttn, NumHash x NumChu...

[View in documentation](modeling_reformer.py_docs.md)

### `NumHash`

Occurrences: 3

Context: ...    # get logits and dots         # (BS, NumAttn, NumHash x NumChunk, Chunk_L x Hidden),(BS, NumAttn, NumHa...

[View in documentation](modeling_reformer.py_docs.md)

### `NumHashes`

Occurrences: 1

Context: ... bucket_idx has shape: BatchSize x NumAttnHeads x NumHashes x SequenceLength         assert bucket_idx.shape ...

[View in documentation](modeling_reformer.py_docs.md)

### `ParameterList`

Occurrences: 1

Context: ..._mult_chunk_len(config)         self.weights = nn.ParameterList()          if sum(self.axial_pos_embds_dim) != co...

[View in documentation](modeling_reformer.py_docs.md)

### `PositionEmbeddings`

Occurrences: 2

Context: ...     )          return position_encodings   class PositionEmbeddings(nn.Module):     """Constructs conventional positi...

[View in documentation](modeling_reformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...nceClassifierOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_reformer.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 10

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_reformer.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch REFORMER model."""  import sys from collections i...

[View in documentation](modeling_reformer.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...ng_outputs import CausalLMOutput, MaskedLMOutput, QuestionAnsweringModelOutput, SequenceClassifierOutput from ...modeling_utils ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerAttention`

Occurrences: 3

Context: ...lf.training)         return hidden_states   class ReformerAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerBackwardOutput`

Occurrences: 4

Context: ...s", "attn_output", "attention_probs", "buckets"]) ReformerBackwardOutput = namedtuple(     "ReformerBackwardOutput", ["att...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerClassificationHead`

Occurrences: 2

Context: ...= ReformerModel(config)         self.classifier = ReformerClassificationHead(config)         if config.is_decoder is True:    ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerConfig`

Occurrences: 7

Context: ...   logging, ) from .configuration_reformer import ReformerConfig   logger = logging.get_logger(__name__)   # Defin...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerDynamicCache`

Occurrences: 5

Context: ...ll_attentions", "past_buckets_states"], )   class ReformerDynamicCache:     """     A dynamic cache that stores past buc...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerEmbeddings`

Occurrences: 2

Context: ...ining)         return position_embeddings   class ReformerEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerEncoder`

Occurrences: 2

Context: ... None, None, None, None, None, None, None   class ReformerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerEncoderOutput`

Occurrences: 3

Context: ...tes", "grad_attn_output", "grad_hidden_states"] ) ReformerEncoderOutput = namedtuple(     "ReformerEncoderOutput",     ["...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerFeedForwardDense`

Occurrences: 2

Context: ...s,             buckets=buckets,         )   class ReformerFeedForwardDense(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerFeedForwardOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class ReformerFeedForwardOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerForMaskedLM`

Occurrences: 5

Context: ...      return model_inputs   @auto_docstring class ReformerForMaskedLM(ReformerPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerForQuestionAnswering`

Occurrences: 2

Context: ...     return hidden_states   @auto_docstring class ReformerForQuestionAnswering(ReformerPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerForSequenceClassification`

Occurrences: 5

Context: ...oled output) e.g. for GLUE tasks.     """ ) class ReformerForSequenceClassification(ReformerPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerLayer`

Occurrences: 3

Context: ...        return self.output(hidden_states)   class ReformerLayer(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerLocalAttn`

Occurrences: 1

Context: ...], buckets], dim=-1)         else:             # `ReformerLocalAttn` passes `None` to buckets as the module uses no b...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerModel`

Occurrences: 9

Context: ...lf.training, (             "If you want to train `ReformerModel` and its variations, make sure to use `model.trai...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerModelOutput`

Occurrences: 3

Context: ...Output type of [`ReformerModel`].     """ ) class ReformerModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerModelWithLMHead`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`ReformerModelWithLMHead`].     """ ) class ReformerModelWithLMHeadOutput(...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerModelWithLMHeadOutput`

Occurrences: 2

Context: ...e of [`ReformerModelWithLMHead`].     """ ) class ReformerModelWithLMHeadOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerOnlyLMHead`

Occurrences: 3

Context: ...past_buckets_states=next_cache,         )   class ReformerOnlyLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerOutput`

Occurrences: 3

Context: ... ["hidden_states", "attention_probs", "buckets"]) ReformerOutput = namedtuple("ReformerOutput", ["hidden_states", ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerPreTrainedModel`

Occurrences: 7

Context: ...     return hidden_states   @auto_docstring class ReformerPreTrainedModel(PreTrainedModel):     config: ReformerConfig     ...

[View in documentation](modeling_reformer.py_docs.md)

### `ReformerSelfOutput`

Occurrences: 2

Context: ...revious_hidden_states[:, start_position:]   class ReformerSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_reformer.py_docs.md)

### `ResNet`

Occurrences: 1

Context: ...he()          # concat same tensor for reversible ResNet         hidden_states = torch.cat([hidden_states,...

[View in documentation](modeling_reformer.py_docs.md)

### `ResNets`

Occurrences: 1

Context: ...    # Implements the backward pass for reversible ResNets.         # A good blog post on how this works can...

[View in documentation](modeling_reformer.py_docs.md)

### `RevNet`

Occurrences: 3

Context: ...ts.hidden_states              # Implementation of RevNet (see Fig. 6 in https://towardsdatascience.com/ill...

[View in documentation](modeling_reformer.py_docs.md)

### `ReverseSort`

Occurrences: 2

Context: ...orrect ordering             out_vectors, logits = ReverseSort.apply(out_vectors, logits, sorted_bucket_idx, und...

[View in documentation](modeling_reformer.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...ut, MaskedLMOutput, QuestionAnsweringModelOutput, SequenceClassifierOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_reformer.py_docs.md)

### `SequenceLength`

Occurrences: 1

Context: ...has shape: BatchSize x NumAttnHeads x NumHashes x SequenceLength         assert bucket_idx.shape == (             ...

[View in documentation](modeling_reformer.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).          `num_predict` corresponds to `target_m...

[View in documentation](modeling_reformer.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...bds_dim) != config.hidden_size:             raise ValueError(                 f"Make sure that config.axial_po...

[View in documentation](modeling_reformer.py_docs.md)

### `_ReversibleFunction`

Occurrences: 2

Context: ...dden_states=grad_hidden_states,         )   class _ReversibleFunction(Function):     """     To prevent PyTorch from pe...

[View in documentation](modeling_reformer.py_docs.md)

### `__init__`

Occurrences: 39

Context: ...t buckets instead of key/values.     """      def __init__(self, _distributed_cache_data: Optional[Iterable]...

[View in documentation](modeling_reformer.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...        self.states_cache.append(states)      def __len__(self):         """         Support for backwards-...

[View in documentation](modeling_reformer.py_docs.md)

### `_attend`

Occurrences: 2

Context: ...      out_vectors, logits, attention_probs = self._attend(             query_vectors=query_vectors,        ...

[View in documentation](modeling_reformer.py_docs.md)

### `_compute_attn_mask`

Occurrences: 4

Context: ...        if not use_cache:             mask = self._compute_attn_mask(                 query_bucket_idx,               ...

[View in documentation](modeling_reformer.py_docs.md)

### `_expand_to_indices_in_relevant_chunk`

Occurrences: 2

Context: ...s chunks         relevant_bucket_idx_chunk = self._expand_to_indices_in_relevant_chunk(relevant_bucket_idx, sequence_length)         rel...

[View in documentation](modeling_reformer.py_docs.md)

### `_gather_by_expansion`

Occurrences: 3

Context: ...shed buckets             query_key_vectors = self._gather_by_expansion(query_key_vectors, sorted_bucket_idx_per_hash, nu...

[View in documentation](modeling_reformer.py_docs.md)

### `_get_least_common_mult_chunk_len`

Occurrences: 3

Context: ...eturn torch.argsort(scaled_vector, dim=dim)   def _get_least_common_mult_chunk_len(config):     attn_types = config.attn_layers     ...

[View in documentation](modeling_reformer.py_docs.md)

### `_get_min_chunk_len`

Occurrences: 2

Context: ...ypes from ['lsh', 'local'] only."         )   def _get_min_chunk_len(config):     attn_types = config.attn_layers     ...

[View in documentation](modeling_reformer.py_docs.md)

### `_get_relevant_hid_states_and_buckets`

Occurrences: 2

Context: ..._hidden_states, sorted_bucket_idx, buckets = self._get_relevant_hid_states_and_buckets(                     query_vectors=query_vectors,...

[View in documentation](modeling_reformer.py_docs.md)

### `_get_sorted_bucket_idx_and_undo_sorted_bucket_idx`

Occurrences: 2

Context: ... sorted_bucket_idx, undo_sorted_bucket_idx = self._get_sorted_bucket_idx_and_undo_sorted_bucket_idx(                 sequence_length, buckets, num_ha...

[View in documentation](modeling_reformer.py_docs.md)

### `_hash_vectors`

Occurrences: 4

Context: ... >= self.chunk_length:             buckets = self._hash_vectors(query_key_vectors, num_hashes, attention_mask)   ...

[View in documentation](modeling_reformer.py_docs.md)

### `_init_attention_seed`

Occurrences: 2

Context: ...rward = ChunkReformerFeedForward(config)      def _init_attention_seed(self):         """         This function sets a n...

[View in documentation](modeling_reformer.py_docs.md)

### `_init_feed_forward_seed`

Occurrences: 2

Context: ...  torch.manual_seed(self.attention_seed)      def _init_feed_forward_seed(self):         """         This function sets a n...

[View in documentation](modeling_reformer.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...return dummy_inputs      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_reformer.py_docs.md)

### `_len_and_dim_norm`

Occurrences: 2

Context: ...f.attention_head_size)         key_vectors = self._len_and_dim_norm(query_key_vectors, sqrt_num)          # set query...

[View in documentation](modeling_reformer.py_docs.md)

### `_len_norm`

Occurrences: 2

Context: ... normalization         """         vectors = self._len_norm(vectors)         vectors = vectors / sqrt_num    ...

[View in documentation](modeling_reformer.py_docs.md)

### `_look_adjacent`

Occurrences: 8

Context: ...Reformer, to be used as a mixin.     """      def _look_adjacent(self, vectors, num_chunks_before, num_chunks_afte...

[View in documentation](modeling_reformer.py_docs.md)

### `_merge_hidden_size_dims`

Occurrences: 3

Context: ..._shape)         return x.transpose(2, 1)      def _merge_hidden_size_dims(self, x, num_attn_heads, attn_head_size):        ...

[View in documentation](modeling_reformer.py_docs.md)

### `_pad_to_mult_of_chunk_length`

Occurrences: 2

Context: ... attention_mask, position_ids, input_shape = self._pad_to_mult_of_chunk_length(                 input_ids,                 input...

[View in documentation](modeling_reformer.py_docs.md)

### `_query_per_attn_head`

Occurrences: 2

Context: ...      )                  query_key_vectors = self._query_per_attn_head(key_value_hidden_states)                 value_ve...

[View in documentation](modeling_reformer.py_docs.md)

### `_retrieve_relevant_hidden_states`

Occurrences: 2

Context: ...     )             key_value_hidden_states = self._retrieve_relevant_hidden_states(                 past_states, self.chunk_length, ...

[View in documentation](modeling_reformer.py_docs.md)

### `_set_num_buckets`

Occurrences: 2

Context: ...if self.num_buckets is None:                 self._set_num_buckets(sequence_length)              # use cached bucket...

[View in documentation](modeling_reformer.py_docs.md)

### `_split_hidden_size_dim`

Occurrences: 7

Context: ...         return torch.cat(slices, dim=3)      def _split_hidden_size_dim(self, x, num_attn_heads, attn_head_size):        ...

[View in documentation](modeling_reformer.py_docs.md)

### `_split_seq_length_dim_to`

Occurrences: 14

Context: ...], -1, num_attn_heads * attn_head_size))      def _split_seq_length_dim_to(self, vectors, dim_factor_1, dim_factor_2, num_at...

[View in documentation](modeling_reformer.py_docs.md)

### `_stable_argsort`

Occurrences: 3

Context: ...r_idx].index_select(0, beam_idx.to(device))   def _stable_argsort(vector, dim):     # this function scales the vect...

[View in documentation](modeling_reformer.py_docs.md)

### `_value_per_attn_head`

Occurrences: 2

Context: ...dden_states)                 value_vectors = self._value_per_attn_head(key_value_hidden_states)                  # split...

[View in documentation](modeling_reformer.py_docs.md)

### `act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_reformer.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...       >>> # add mask_token         >>> tokenizer.add_special_tokens({"mask_token": "[MASK]"})  # doctest: +IGNORE_RES...

[View in documentation](modeling_reformer.py_docs.md)

### `all_attentions`

Occurrences: 8

Context: ...put",     ["hidden_states", "all_hidden_states", "all_attentions", "past_buckets_states"], )   class ReformerDynam...

[View in documentation](modeling_reformer.py_docs.md)

### `all_buckets`

Occurrences: 11

Context: ...states,         output_attentions,     ):         all_buckets = ()          # split duplicated tensor         h...

[View in documentation](modeling_reformer.py_docs.md)

### `all_head_size`

Occurrences: 9

Context: ...ad_size = config.attention_head_size         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_reformer.py_docs.md)

### `all_hidden_states`

Occurrences: 9

Context: ...  "ReformerEncoderOutput",     ["hidden_states", "all_hidden_states", "all_attentions", "past_buckets_states"], )   c...

[View in documentation](modeling_reformer.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 3

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import (     DUMMY_INPUTS,     DUMM...

[View in documentation](modeling_reformer.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ....input_ids == tokenizer.mask_token_id)[0].nonzero(as_tuple=True)[0]          >>> predicted_token_id = logits...

[View in documentation](modeling_reformer.py_docs.md)

### `attending`

Occurrences: 1

Context: ...dify the masking         # to forbid a token from attending to itself, except in situations         # where a...

[View in documentation](modeling_reformer.py_docs.md)

### `attention_head_size`

Occurrences: 44

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = config.attention_head_size         self.all_hea...

[View in documentation](modeling_reformer.py_docs.md)

### `attention_mask`

Occurrences: 99

Context: ...ard(         self,         hidden_states,         attention_mask=None,         num_hashes=None,         buckets=No...

[View in documentation](modeling_reformer.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...  # compute attention feed forward output         attention_output = self.output(self_attention_outputs.hidden_state...

[View in documentation](modeling_reformer.py_docs.md)

### `attention_probs`

Occurrences: 25

Context: ...uple("LSHSelfAttentionOutput", ["hidden_states", "attention_probs", "buckets"]) LocalSelfAttentionOutput = namedtup...

[View in documentation](modeling_reformer.py_docs.md)

### `attention_seed`

Occurrences: 5

Context: ...# seed for forward and backward pass         self.attention_seed = None         self.feed_forward_seed = None     ...

[View in documentation](modeling_reformer.py_docs.md)

### `attn_head_size`

Occurrences: 9

Context: ...f _split_hidden_size_dim(self, x, num_attn_heads, attn_head_size):         """         splits hidden_size dim into...

[View in documentation](modeling_reformer.py_docs.md)

### `attn_layers`

Occurrences: 20

Context: ...n_mult_chunk_len(config):     attn_types = config.attn_layers     attn_types_set = set(attn_types)     if len(a...

[View in documentation](modeling_reformer.py_docs.md)

### `attn_mask`

Occurrences: 2

Context: ...standard_self_attention:                 # expand attn_mask to fit with key_value_bucket_idx shape           ...

[View in documentation](modeling_reformer.py_docs.md)

### `attn_output`

Occurrences: 22

Context: ...= namedtuple("ReformerOutput", ["hidden_states", "attn_output", "attention_probs", "buckets"]) ReformerBackward...

[View in documentation](modeling_reformer.py_docs.md)

### `attn_outputs`

Occurrences: 4

Context: ...         self._init_attention_seed()              attn_outputs = self.attention(                 hidden_states=h...

[View in documentation](modeling_reformer.py_docs.md)

### `attn_types`

Occurrences: 8

Context: ...def _get_least_common_mult_chunk_len(config):     attn_types = config.attn_layers     attn_types_set = set(att...

[View in documentation](modeling_reformer.py_docs.md)

### `attn_types_set`

Occurrences: 10

Context: ...(config):     attn_types = config.attn_layers     attn_types_set = set(attn_types)     if len(attn_types_set) == 1...

[View in documentation](modeling_reformer.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...UMMY_INPUTS,     DUMMY_MASK,     ModelOutput,     auto_docstring,     logging, ) from .configuration_reformer impo...

[View in documentation](modeling_reformer.py_docs.md)

### `ax_shape`

Occurrences: 5

Context: ...             # create expanded shapes             ax_shape = [1] * len(self.axial_pos_shape)             ax_...

[View in documentation](modeling_reformer.py_docs.md)

### `axial_norm_std`

Occurrences: 1

Context: ...             init.normal_(weight, std=self.config.axial_norm_std)   @dataclass @auto_docstring(     custom_intro="...

[View in documentation](modeling_reformer.py_docs.md)

### `axial_pos_embd_dim`

Occurrences: 2

Context: ...    )          # create weights         for axis, axial_pos_embd_dim in enumerate(self.axial_pos_embds_dim):          ...

[View in documentation](modeling_reformer.py_docs.md)

### `axial_pos_embds`

Occurrences: 2

Context: ...lueError(                 f"Make sure that config.axial_pos_embds factors: {self.axial_pos_embds_dim} sum to "     ...

[View in documentation](modeling_reformer.py_docs.md)

### `axial_pos_embds_dim`

Occurrences: 5

Context: ...l_pos_shape = config.axial_pos_shape         self.axial_pos_embds_dim = config.axial_pos_embds_dim         self.dropout...

[View in documentation](modeling_reformer.py_docs.md)

### `axial_pos_shape`

Occurrences: 15

Context: ... config):         super().__init__()         self.axial_pos_shape = config.axial_pos_shape         self.axial_pos_e...

[View in documentation](modeling_reformer.py_docs.md)

### `backward`

Occurrences: 14

Context: ...ordering has to be restored. Since customized     backward function is used for Reformer, the gradients of t...

[View in documentation](modeling_reformer.py_docs.md)

### `backward_pass`

Occurrences: 2

Context: ... buckets=attn_outputs.buckets,         )      def backward_pass(         self,         next_attn_output,         ...

[View in documentation](modeling_reformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: ReformerConfig     base_model_prefix = "reformer"      @property     def dummy_inputs(...

[View in documentation](modeling_reformer.py_docs.md)

### `batch_size`

Occurrences: 48

Context: ...     # broadcast weights to correct shape         batch_size = position_ids.shape[0]         sequence_length =...

[View in documentation](modeling_reformer.py_docs.md)

### `beam_idx`

Occurrences: 3

Context: ...es_cache[0].shape[1]      def reorder_cache(self, beam_idx):         for layer_idx in range(len(self)):     ...

[View in documentation](modeling_reformer.py_docs.md)

### `bit_length`

Occurrences: 1

Context: ..._2 = (2 * (sequence_length // self.chunk_length)).bit_length() - 1         # make sure buckets are power of 2 ...

[View in documentation](modeling_reformer.py_docs.md)

### `broadcasted_weights`

Occurrences: 4

Context: ... sequence_length = position_ids.shape[1]          broadcasted_weights = [             weight.expand((batch_size,) + sel...

[View in documentation](modeling_reformer.py_docs.md)

### `bucket_factor`

Occurrences: 9

Context: ...rotation_size, num_buckets = 0, 1             for bucket_factor in self.num_buckets:                 assert bucke...

[View in documentation](modeling_reformer.py_docs.md)

### `bucket_idx`

Occurrences: 11

Context: ...(-1)], dim=-1)          # hash-based sort         bucket_idx = _stable_argsort(concat_buckets, dim=-1)        ...

[View in documentation](modeling_reformer.py_docs.md)

### `bucket_idx_batch_offset`

Occurrences: 2

Context: ...e=hidden_states.device, dtype=torch.long)         bucket_idx_batch_offset = sequence_length * (             batch_size * to...

[View in documentation](modeling_reformer.py_docs.md)

### `buckets_cache`

Occurrences: 16

Context: ...f how many tokens the cache has seen         self.buckets_cache: list[torch.Tensor] = []         self.states_cach...

[View in documentation](modeling_reformer.py_docs.md)

### `buckets_mask`

Occurrences: 2

Context: ... # assign padding tokens extra bucket             buckets_mask = attention_mask.to(torch.bool)[:, None, None, :]...

[View in documentation](modeling_reformer.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...es: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, Any]] = None,     ) -> tuple[...

[View in documentation](modeling_reformer.py_docs.md)

### `cache_position`

Occurrences: 4

Context: ...e=False,         output_attentions=False,         cache_position=None,         **kwargs,     ):         sequence_l...

[View in documentation](modeling_reformer.py_docs.md)

### `causal_mask`

Occurrences: 6

Context: ...k         if self.is_decoder is True:             causal_mask = torch.ge(query_indices.unsqueeze(-1), key_indic...

[View in documentation](modeling_reformer.py_docs.md)

### `chunk_len`

Occurrences: 3

Context: ...shape [batch_size, num_attention_heads, n_chunks, chunk_len, ...]             num_chunks_before: chunks befor...

[View in documentation](modeling_reformer.py_docs.md)

### `chunk_length`

Occurrences: 41

Context: ...rns:             tensor of shape [num_chunks, N * chunk_length, ...], where N = (1 + num_chunks_before + num_chu...

[View in documentation](modeling_reformer.py_docs.md)

### `chunk_sequence_indices`

Occurrences: 4

Context: ...xpand(indices.shape[0], total_chunk_size)         chunk_sequence_indices = expanded_start_indices + torch.arange(         ...

[View in documentation](modeling_reformer.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_reformer.py_docs.md)

### `chunk_size_lm_head`

Occurrences: 3

Context: ...en_size         self.seq_len_dim = 1         self.chunk_size_lm_head = config.chunk_size_lm_head         self.decoder ...

[View in documentation](modeling_reformer.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...* config.hidden_size, config.hidden_size)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_reformer.py_docs.md)

### `collections`

Occurrences: 2

Context: ...e. """PyTorch REFORMER model."""  import sys from collections import namedtuple from collections.abc import Ite...

[View in documentation](modeling_reformer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...mport sys from collections import namedtuple from collections.abc import Iterable from dataclasses import dataclass...

[View in documentation](modeling_reformer.py_docs.md)

### `concat_buckets`

Occurrences: 2

Context: ...ckets         )          # concat buckets         concat_buckets = torch.cat([past_buckets, query_buckets.unsqueez...

[View in documentation](modeling_reformer.py_docs.md)

### `configuration_reformer`

Occurrences: 1

Context: ...lOutput,     auto_docstring,     logging, ) from .configuration_reformer import ReformerConfig   logger = logging.get_logg...

[View in documentation](modeling_reformer.py_docs.md)

### `cur_product`

Occurrences: 4

Context: ...r them and combine.             buckets, cur_sum, cur_product = None, 0, 1             for bucket_factor in sel...

[View in documentation](modeling_reformer.py_docs.md)

### `cur_sum`

Occurrences: 5

Context: ...uckets for them and combine.             buckets, cur_sum, cur_product = None, 0, 1             for bucket_...

[View in documentation](modeling_reformer.py_docs.md)

### `current_device`

Occurrences: 2

Context: ...        # GPU             device_idx = torch.cuda.current_device()             self.attention_seed = torch.cuda.de...

[View in documentation](modeling_reformer.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...axial_norm_std)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`ReformerModel`].     """...

[View in documentation](modeling_reformer.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Iterable from dataclasses import dataclass from functools import reduce from operator import...

[View in documentation](modeling_reformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...edtuple from collections.abc import Iterable from dataclasses import dataclass from functools import reduce fro...

[View in documentation](modeling_reformer.py_docs.md)

### `default_generators`

Occurrences: 6

Context: ...ator if available         if hasattr(torch.cuda, "default_generators") and len(torch.cuda.default_generators) > 0:    ...

[View in documentation](modeling_reformer.py_docs.md)

### `device_idx`

Occurrences: 4

Context: ...lt_generators) > 0:             # GPU             device_idx = torch.cuda.current_device()             self.at...

[View in documentation](modeling_reformer.py_docs.md)

### `different`

Occurrences: 5

Context: ...ngface.co/papers/1509.02897         # We sample a different random rotation for each round of hashing to     ...

[View in documentation](modeling_reformer.py_docs.md)

### `do_standard_self_attention`

Occurrences: 18

Context: ...e {self.attention_head_size}."         )          do_standard_self_attention = (sequence_length <= self.chunk_length) or (    ...

[View in documentation](modeling_reformer.py_docs.md)

### `dropped_transposed_weights`

Occurrences: 2

Context: ...last two dims (prev dims 1 and 2)                 dropped_transposed_weights = nn.functional.dropout2d(                     tr...

[View in documentation](modeling_reformer.py_docs.md)

### `dropped_weights`

Occurrences: 2

Context: ...g=self.training                 )                 dropped_weights = dropped_transposed_weights.transpose(2, 1)     ...

[View in documentation](modeling_reformer.py_docs.md)

### `dummy_inputs`

Occurrences: 3

Context: ..._model_prefix = "reformer"      @property     def dummy_inputs(self):         input_ids = torch.tensor(DUMMY_INP...

[View in documentation](modeling_reformer.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...f past_buckets_states is not None else 0          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_reformer.py_docs.md)

### `enable_grad`

Occurrences: 2

Context: ...nto training mode."         )          with torch.enable_grad():             next_attn_output.requires_grad = T...

[View in documentation](modeling_reformer.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...dings=start_idx_pos_encodings,         )          encoder_outputs = self.encoder(             hidden_states=embeddi...

[View in documentation](modeling_reformer.py_docs.md)

### `end_dim`

Occurrences: 4

Context: ...uckets = (buckets + offsets).flatten(start_dim=2, end_dim=3)          return offset_buckets      def _get_s...

[View in documentation](modeling_reformer.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_reformer.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_reformer.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_hi...

[View in documentation](modeling_reformer.py_docs.md)

### `exists_cache`

Occurrences: 8

Context: ...and that hidden states are already cached         exists_cache = past_buckets_states is not None and len(past_bu...

[View in documentation](modeling_reformer.py_docs.md)

### `expanded_idxs`

Occurrences: 2

Context: ...ors for all hashes and gather         """         expanded_idxs = idxs.unsqueeze(-1).expand(-1, -1, -1, self.atte...

[View in documentation](modeling_reformer.py_docs.md)

### `expanded_sort_indices`

Occurrences: 2

Context: ...orted_bucket_idx = ctx.sorted_bucket_idx          expanded_sort_indices = sorted_bucket_idx.unsqueeze(-1).expand(grad_out...

[View in documentation](modeling_reformer.py_docs.md)

### `expanded_start_indices`

Occurrences: 2

Context: ...s and add correct chunk offset via arange         expanded_start_indices = start_indices_chunk.unsqueeze(-1).expand(indice...

[View in documentation](modeling_reformer.py_docs.md)

### `expanded_undo_sort_indices`

Occurrences: 2

Context: ... to have correct order for next layer             expanded_undo_sort_indices = undo_sorted_bucket_idx.unsqueeze(-1).expand(out...

[View in documentation](modeling_reformer.py_docs.md)

### `feed_forward`

Occurrences: 3

Context: ...      self.feed_forward_seed = None          self.feed_forward = ChunkReformerFeedForward(config)      def _init...

[View in documentation](modeling_reformer.py_docs.md)

### `feed_forward_seed`

Occurrences: 5

Context: ...s         self.attention_seed = None         self.feed_forward_seed = None          self.feed_forward = ChunkReformer...

[View in documentation](modeling_reformer.py_docs.md)

### `feed_forward_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.feed_forward_size)      def forward(self, hidden_states):         h...

[View in documentation](modeling_reformer.py_docs.md)

### `forward`

Occurrences: 39

Context: ...ch.ones(ax_shape, dtype=torch.float32)))      def forward(self, position_ids):         # broadcast weights ...

[View in documentation](modeling_reformer.py_docs.md)

### `forward_chunk`

Occurrences: 4

Context: ...eturn apply_chunking_to_forward(             self.forward_chunk,             self.chunk_size_feed_forward,       ...

[View in documentation](modeling_reformer.py_docs.md)

### `from`

Occurrences: 30

Context: ...icense. """PyTorch REFORMER model."""  import sys from collections import namedtuple from collections.ab...

[View in documentation](modeling_reformer.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...orMaskedLM          >>> tokenizer = AutoTokenizer.from_pretrained("hf-internal-testing/tiny-random-reformer")      ...

[View in documentation](modeling_reformer.py_docs.md)

### `functools`

Occurrences: 1

Context: ...t Iterable from dataclasses import dataclass from functools import reduce from operator import mul from typin...

[View in documentation](modeling_reformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_reformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...reformer import ReformerConfig   logger = logging.get_logger(__name__)   # Define named tuples for nn.Modules ...

[View in documentation](modeling_reformer.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.lm_head.decoder      d...

[View in documentation](modeling_reformer.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...layer_idx], self.states_cache[layer_idx]      def get_seq_length(self, layer_idx: Optional[int] = 0) -> int:      ...

[View in documentation](modeling_reformer.py_docs.md)

### `get_start_idx`

Occurrences: 2

Context: ...al[int] = 0) -> int:         return None      def get_start_idx(self) -> int:         if len(self) == 0:         ...

[View in documentation](modeling_reformer.py_docs.md)

### `grad_attn_output`

Occurrences: 14

Context: ...ackwardOutput", ["attn_output", "hidden_states", "grad_attn_output", "grad_hidden_states"] ) ReformerEncoderOutput =...

[View in documentation](modeling_reformer.py_docs.md)

### `grad_hidden_states`

Occurrences: 18

Context: ...tn_output", "hidden_states", "grad_attn_output", "grad_hidden_states"] ) ReformerEncoderOutput = namedtuple(     "Refo...

[View in documentation](modeling_reformer.py_docs.md)

### `grad_logits`

Occurrences: 4

Context: ...ticmethod     def backward(ctx, grad_out_vectors, grad_logits):         # get parameters saved in ctx         s...

[View in documentation](modeling_reformer.py_docs.md)

### `grad_out_vectors`

Occurrences: 5

Context: ..., logits      @staticmethod     def backward(ctx, grad_out_vectors, grad_logits):         # get parameters saved in ...

[View in documentation](modeling_reformer.py_docs.md)

### `hash_seed`

Occurrences: 4

Context: ..._after = config.lsh_num_chunks_after         self.hash_seed = config.hash_seed         self.is_decoder = conf...

[View in documentation](modeling_reformer.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...hidden_dropout_prob          if isinstance(config.hidden_act, str):             self.act_fn = ACT2FN[config.hi...

[View in documentation](modeling_reformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 8

Context: ...axial_pos_embds_dim         self.dropout = config.hidden_dropout_prob          self.least_common_mult_chunk_length = _g...

[View in documentation](modeling_reformer.py_docs.md)

### `hidden_size`

Occurrences: 40

Context: ...       if sum(self.axial_pos_embds_dim) != config.hidden_size:             raise ValueError(                 f"...

[View in documentation](modeling_reformer.py_docs.md)

### `hidden_states`

Occurrences: 174

Context: ...onOutput = namedtuple("LSHSelfAttentionOutput", ["hidden_states", "attention_probs", "buckets"]) LocalSelfAttenti...

[View in documentation](modeling_reformer.py_docs.md)

### `hidden_states_and_buckets`

Occurrences: 1

Context: ...ms to be an error when caching"                 " hidden_states_and_buckets."             )             key_value_hidden_stat...

[View in documentation](modeling_reformer.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_reformer.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_reformer.py_docs.md)

### `increase_num_buckets`

Occurrences: 5

Context: ...ectors(self, vectors, num_hashes, attention_mask, increase_num_buckets=False):         batch_size = vectors.shape[0]    ...

[View in documentation](modeling_reformer.py_docs.md)

### `index_select`

Occurrences: 4

Context: ..._cache[layer_idx] = self.buckets_cache[layer_idx].index_select(0, beam_idx.to(device))              if self.stat...

[View in documentation](modeling_reformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_reformer.py_docs.md)

### `input_ids`

Occurrences: 56

Context: ...beddings(config)         )      def forward(self, input_ids=None, position_ids=None, inputs_embeds=None, star...

[View in documentation](modeling_reformer.py_docs.md)

### `input_mask`

Occurrences: 2

Context: ...   input_ids = torch.tensor(DUMMY_INPUTS)         input_mask = torch.tensor(DUMMY_MASK)         dummy_inputs =...

[View in documentation](modeling_reformer.py_docs.md)

### `input_shape`

Occurrences: 29

Context: ...0):         if input_ids is not None:             input_shape = input_ids.size()             device = input_ids...

[View in documentation](modeling_reformer.py_docs.md)

### `inputs_embeds`

Occurrences: 37

Context: ... forward(self, input_ids=None, position_ids=None, inputs_embeds=None, start_idx_pos_encodings=0):         if inpu...

[View in documentation](modeling_reformer.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...ted inputs/outputs          # only last token for inputs_ids if past is defined in kwargs         if past_key_...

[View in documentation](modeling_reformer.py_docs.md)

### `is_decoder`

Occurrences: 11

Context: ...   self.hash_seed = config.hash_seed         self.is_decoder = config.is_decoder         self.max_position_emb...

[View in documentation](modeling_reformer.py_docs.md)

### `key_indices`

Occurrences: 11

Context: ... _compute_attn_mask(         self, query_indices, key_indices, attention_mask, query_key_dot_shape, do_standard...

[View in documentation](modeling_reformer.py_docs.md)

### `key_states`

Occurrences: 2

Context: ...      """         Updates the cache with the new `key_states` and `value_states` for the layer `layer_idx`.   ...

[View in documentation](modeling_reformer.py_docs.md)

### `key_value_bucket_idx`

Occurrences: 10

Context: ...elf.num_attention_heads             )             key_value_bucket_idx = self._look_adjacent(query_bucket_idx, self.num_...

[View in documentation](modeling_reformer.py_docs.md)

### `key_value_hidden_states`

Occurrences: 13

Context: ...    if past_buckets.numel() != 0:                 key_value_hidden_states, sorted_bucket_idx, buckets = self._get_relevant_...

[View in documentation](modeling_reformer.py_docs.md)

### `key_vectors`

Occurrences: 23

Context: ...t_num = np.sqrt(self.attention_head_size)         key_vectors = self._len_and_dim_norm(query_key_vectors, sqrt_...

[View in documentation](modeling_reformer.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...ss ReformerModelOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, num_p...

[View in documentation](modeling_reformer.py_docs.md)

### `layer_id`

Occurrences: 13

Context: ...ention(nn.Module):     def __init__(self, config, layer_id=0):         super().__init__()         self.layer...

[View in documentation](modeling_reformer.py_docs.md)

### `layer_idx`

Occurrences: 41

Context: ...rch.Tensor,         states: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, An...

[View in documentation](modeling_reformer.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...lf.attn_layers = config.attn_layers          self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_reformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)          if len(set(self.attn_layers)) == 1 and ...

[View in documentation](modeling_reformer.py_docs.md)

### `layer_outputs`

Occurrences: 5

Context: ..._hidden_states.append(hidden_states)              layer_outputs = layer(                 prev_attn_output=attn_ou...

[View in documentation](modeling_reformer.py_docs.md)

### `least_common_mult_chunk_length`

Occurrences: 9

Context: ...ropout = config.hidden_dropout_prob          self.least_common_mult_chunk_length = _get_least_common_mult_chunk_len(config)       ...

[View in documentation](modeling_reformer.py_docs.md)

### `lm_head`

Occurrences: 10

Context: ...elf.reformer = ReformerModel(config)         self.lm_head = ReformerOnlyLMHead(config)          # Initializ...

[View in documentation](modeling_reformer.py_docs.md)

### `local_attention_probs_dropout_prob`

Occurrences: 1

Context: ..._size, bias=False)          self.dropout = config.local_attention_probs_dropout_prob          # save mask value here         self.regi...

[View in documentation](modeling_reformer.py_docs.md)

### `local_attn_chunk_length`

Occurrences: 5

Context: ...d attn_types[0] == "local":         return config.local_attn_chunk_length     elif len(attn_types_set) == 2 and attn_types_...

[View in documentation](modeling_reformer.py_docs.md)

### `local_num_chunks_after`

Occurrences: 4

Context: ...nks_before         self.num_chunks_after = config.local_num_chunks_after         self.is_decoder = config.is_decoder      ...

[View in documentation](modeling_reformer.py_docs.md)

### `local_num_chunks_before`

Occurrences: 1

Context: ...nk_length         self.num_chunks_before = config.local_num_chunks_before         self.num_chunks_after = config.local_num_...

[View in documentation](modeling_reformer.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...   labels: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_reformer.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_reformer.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_reformer.py_docs.md)

### `lsh_attention_probs_dropout_prob`

Occurrences: 1

Context: ...er_idx = layer_idx          self.dropout = config.lsh_attention_probs_dropout_prob          self.num_attention_heads = config.num_at...

[View in documentation](modeling_reformer.py_docs.md)

### `lsh_attn_chunk_length`

Occurrences: 5

Context: ...and attn_types[0] == "lsh":         return config.lsh_attn_chunk_length     elif len(attn_types_set) == 1 and attn_types[...

[View in documentation](modeling_reformer.py_docs.md)

### `lsh_num_chunks_after`

Occurrences: 4

Context: ...nks_before         self.num_chunks_after = config.lsh_num_chunks_after         self.hash_seed = config.hash_seed        ...

[View in documentation](modeling_reformer.py_docs.md)

### `lsh_num_chunks_before`

Occurrences: 1

Context: ...m_buckets         self.num_chunks_before = config.lsh_num_chunks_before         self.num_chunks_after = config.lsh_num_ch...

[View in documentation](modeling_reformer.py_docs.md)

### `manual_seed`

Occurrences: 5

Context: ...:             # for determinism             torch.manual_seed(self.hash_seed)          rotations_shape = (self....

[View in documentation](modeling_reformer.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ...testing/tiny-random-reformer")          >>> # add mask_token         >>> tokenizer.add_special_tokens({"mask_t...

[View in documentation](modeling_reformer.py_docs.md)

### `mask_token_id`

Occurrences: 2

Context: ...mask_token_index = (inputs.input_ids == tokenizer.mask_token_id)[0].nonzero(as_tuple=True)[0]          >>> predic...

[View in documentation](modeling_reformer.py_docs.md)

### `mask_token_index`

Occurrences: 2

Context: ...       >>> # retrieve index of [MASK]         >>> mask_token_index = (inputs.input_ids == tokenizer.mask_token_id)[0...

[View in documentation](modeling_reformer.py_docs.md)

### `mask_value`

Occurrences: 6

Context: ...= self.self_mask_value_float16.half()             mask_value = self.mask_value_float16.half()         else:   ...

[View in documentation](modeling_reformer.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...  logits = self.lm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_reformer.py_docs.md)

### `max_bucket`

Occurrences: 2

Context: ...heck if cached buckets include pad bucket         max_bucket = self.num_buckets if isinstance(self.num_buckets...

[View in documentation](modeling_reformer.py_docs.md)

### `max_pos_embeddings`

Occurrences: 1

Context: ...ructs conventional position embeddings of shape `[max_pos_embeddings, hidden_size]`."""      def __init__(self, config...

[View in documentation](modeling_reformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 9

Context: ...prob         self.embedding = nn.Embedding(config.max_position_embeddings, config.hidden_size)      def forward(self, posit...

[View in documentation](modeling_reformer.py_docs.md)

### `max_position_id`

Occurrences: 2

Context: ...# compute how many columns are needed             max_position_id = position_ids.max().item()             required_...

[View in documentation](modeling_reformer.py_docs.md)

### `min_chunk_length`

Occurrences: 2

Context: ..._least_common_mult_chunk_len(self.config)         min_chunk_length = _get_min_chunk_len(self.config)          must_p...

[View in documentation](modeling_reformer.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...           input_ids = input_ids[:, -1:]          model_inputs = {             "input_ids": input_ids,          ...

[View in documentation](modeling_reformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import CausalLMOutput, MaskedLMOutput, QuestionAn...

[View in documentation](modeling_reformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ringModelOutput, SequenceClassifierOutput from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_reformer.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_reformer.py_docs.md)

### `must_pad_to_match_chunk_length`

Occurrences: 3

Context: ...length = _get_min_chunk_len(self.config)          must_pad_to_match_chunk_length = (             input_shape[-1] % least_common_mu...

[View in documentation](modeling_reformer.py_docs.md)

### `n_chunks`

Occurrences: 1

Context: ... array of shape [batch_size, num_attention_heads, n_chunks, chunk_len, ...]             num_chunks_before: c...

[View in documentation](modeling_reformer.py_docs.md)

### `n_layers`

Occurrences: 4

Context: ....LongTensor, torch.FloatTensor` of length `config.n_layers`, with the first element         being the previo...

[View in documentation](modeling_reformer.py_docs.md)

### `namedtuple`

Occurrences: 7

Context: ...MER model."""  import sys from collections import namedtuple from collections.abc import Iterable from datacla...

[View in documentation](modeling_reformer.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ...head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modeling_reformer.py_docs.md)

### `new_num_tokens`

Occurrences: 1

Context: ... matrix         >>> model.resize_token_embeddings(new_num_tokens=model.config.vocab_size + 1)  # doctest: +IGNORE_...

[View in documentation](modeling_reformer.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...cket_idx = (                 key_value_bucket_idx.new_ones(key_value_bucket_idx.shape[:-1] + (1,)) * key_val...

[View in documentation](modeling_reformer.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ..._head_size and num_attn_heads         """         new_x_shape = x.size()[:-1] + (num_attn_heads, attn_head_size...

[View in documentation](modeling_reformer.py_docs.md)

### `next_attn_output`

Occurrences: 8

Context: ...  )      def backward_pass(         self,         next_attn_output,         hidden_states,         grad_attn_output,...

[View in documentation](modeling_reformer.py_docs.md)

### `next_cache`

Occurrences: 2

Context: ... p=self.dropout, training=self.training)          next_cache = past_buckets_states if use_cache else None     ...

[View in documentation](modeling_reformer.py_docs.md)

### `no_grad`

Occurrences: 8

Context: ...     # no gradients are needed         with torch.no_grad():             # hash-based sort             sort...

[View in documentation](modeling_reformer.py_docs.md)

### `norm_x`

Occurrences: 2

Context: ...ance = torch.mean(x**2, -1, keepdim=True)         norm_x = x * torch.rsqrt(variance + epsilon)         ret...

[View in documentation](modeling_reformer.py_docs.md)

### `num_attention_heads`

Occurrences: 44

Context: ...             vectors: array of shape [batch_size, num_attention_heads, n_chunks, chunk_len, ...]             num_chunks...

[View in documentation](modeling_reformer.py_docs.md)

### `num_attn_heads`

Occurrences: 9

Context: ..., dim=3)      def _split_hidden_size_dim(self, x, num_attn_heads, attn_head_size):         """         splits hidd...

[View in documentation](modeling_reformer.py_docs.md)

### `num_bucket`

Occurrences: 1

Context: ...     f"The number of buckets should be even, but `num_bucket`: {bucket_factor}"                 )             ...

[View in documentation](modeling_reformer.py_docs.md)

### `num_buckets`

Occurrences: 42

Context: ... self.num_hashes = config.num_hashes         self.num_buckets = config.num_buckets         self.num_chunks_befo...

[View in documentation](modeling_reformer.py_docs.md)

### `num_buckets_limit`

Occurrences: 2

Context: ...ckets` if `num_buckets` becomes too large         num_buckets_limit = 2 * max(             int((self.max_position_emb...

[View in documentation](modeling_reformer.py_docs.md)

### `num_chunks`

Occurrences: 1

Context: ...on          Returns:             tensor of shape [num_chunks, N * chunk_length, ...], where N = (1 + num_chunk...

[View in documentation](modeling_reformer.py_docs.md)

### `num_chunks_after`

Occurrences: 24

Context: ... _look_adjacent(self, vectors, num_chunks_before, num_chunks_after):         """         Used to implement attention...

[View in documentation](modeling_reformer.py_docs.md)

### `num_chunks_before`

Occurrences: 28

Context: ...n.     """      def _look_adjacent(self, vectors, num_chunks_before, num_chunks_after):         """         Used to i...

[View in documentation](modeling_reformer.py_docs.md)

### `num_hashes`

Occurrences: 88

Context: ...ength = config.lsh_attn_chunk_length         self.num_hashes = config.num_hashes         self.num_buckets = co...

[View in documentation](modeling_reformer.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...ing the previous *buckets* of shape `(batch_size, num_heads, num_hashes, sequence_length)`) and the         s...

[View in documentation](modeling_reformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...t([ReformerLayer(config, i) for i in range(config.num_hidden_layers)])         # Reformer is using Rev Nets, thus las...

[View in documentation](modeling_reformer.py_docs.md)

### `num_labels`

Occurrences: 19

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_reformer.py_docs.md)

### `num_predict`

Occurrences: 6

Context: ...state (`torch.FloatTensor` of shape `(batch_size, num_predict, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_reformer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...l from typing import Any, Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_reformer.py_docs.md)

### `offset_buckets`

Occurrences: 2

Context: ...um_attention_heads) + offsets.shape[-2:])         offset_buckets = (buckets + offsets).flatten(start_dim=2, end_di...

[View in documentation](modeling_reformer.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...cket_idx = (query_key_dots.shape[-1] - 1) * torch.ones_like(query_key_dots)[:, :, :, -1]             key_valu...

[View in documentation](modeling_reformer.py_docs.md)

### `operator`

Occurrences: 1

Context: ...mport dataclass from functools import reduce from operator import mul from typing import Any, Optional, Unio...

[View in documentation](modeling_reformer.py_docs.md)

### `orig_sequence_length`

Occurrences: 17

Context: ...ets_states=None,         use_cache=False,         orig_sequence_length=None,         output_attentions=False,         bu...

[View in documentation](modeling_reformer.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...out = nn.Dropout(classifier_dropout)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_reformer.py_docs.md)

### `out_vectors`

Occurrences: 30

Context: ...ey_vectors          # get attention probs         out_vectors, logits, attention_probs = self._attend(         ...

[View in documentation](modeling_reformer.py_docs.md)

### `output_attentions`

Occurrences: 36

Context: ...ets_states=None,         use_cache=False,         output_attentions=False,         cache_position=None,         **kwa...

[View in documentation](modeling_reformer.py_docs.md)

### `output_hidden_states`

Occurrences: 25

Context: ... use_cache,         orig_sequence_length,         output_hidden_states,         output_attentions,     ):         all_bu...

[View in documentation](modeling_reformer.py_docs.md)

### `pad_attention_mask`

Occurrences: 2

Context: ...       if attention_mask is not None:             pad_attention_mask = torch.zeros(input_shape[0], padding_length, dev...

[View in documentation](modeling_reformer.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ... self.is_decoder = config.is_decoder         self.pad_token_id = config.pad_token_id          self.attention_hea...

[View in documentation](modeling_reformer.py_docs.md)

### `padded_input_ids`

Occurrences: 3

Context: ..._length`: {padded_seq_length}"         )          padded_input_ids = torch.full(             (input_shape[0], paddin...

[View in documentation](modeling_reformer.py_docs.md)

### `padded_inputs_embeds`

Occurrences: 2

Context: ...        if inputs_embeds is not None:             padded_inputs_embeds = self.get_input_embeddings()(padded_input_ids)  ...

[View in documentation](modeling_reformer.py_docs.md)

### `padded_position_ids`

Occurrences: 3

Context: ...     if position_ids is not None:                 padded_position_ids = torch.arange(input_shape[-1], padded_seq_length...

[View in documentation](modeling_reformer.py_docs.md)

### `padded_seq_length`

Occurrences: 4

Context: ...   padding_length=padding_length,                 padded_seq_length=least_common_mult_chunk_length,                 d...

[View in documentation](modeling_reformer.py_docs.md)

### `padding_length`

Occurrences: 10

Context: ...   if must_pad_to_match_chunk_length:             padding_length = least_common_mult_chunk_length - input_shape[-1...

[View in documentation](modeling_reformer.py_docs.md)

### `past_buckets`

Occurrences: 12

Context: ...lf.attention_head_size             )              past_buckets = past_buckets_states.buckets_cache[self.layer_id...

[View in documentation](modeling_reformer.py_docs.md)

### `past_buckets_states`

Occurrences: 58

Context: ..._states", "all_hidden_states", "all_attentions", "past_buckets_states"], )   class ReformerDynamicCache:     """     A ...

[View in documentation](modeling_reformer.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...    """         Support for backwards-compatible `past_key_values` length, e.g. `len(past_key_values)`. This value ...

[View in documentation](modeling_reformer.py_docs.md)

### `past_states`

Occurrences: 9

Context: ..._states.buckets_cache[self.layer_idx]             past_states = past_buckets_states.states_cache[self.layer_idx...

[View in documentation](modeling_reformer.py_docs.md)

### `per_head_query_key`

Occurrences: 2

Context: ...query_per_attn_head(self, hidden_states):         per_head_query_key = self.query_key.weight.reshape(             self...

[View in documentation](modeling_reformer.py_docs.md)

### `per_head_value`

Occurrences: 2

Context: ...value_per_attn_head(self, hidden_states):         per_head_value = self.value.weight.reshape(             self.num...

[View in documentation](modeling_reformer.py_docs.md)

### `performing`

Occurrences: 1

Context: ...on(Function):     """     To prevent PyTorch from performing the usual backpropagation, a customized backward ...

[View in documentation](modeling_reformer.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...ze)      def forward(self, position_ids):         position_embeddings = self.embedding(position_ids)         position_e...

[View in documentation](modeling_reformer.py_docs.md)

### `position_encodings`

Occurrences: 9

Context: ...ansposed_weights.transpose(2, 1)                  position_encodings = torch.reshape(dropped_weights, (batch_size, seq...

[View in documentation](modeling_reformer.py_docs.md)

### `position_ids`

Occurrences: 39

Context: ...pe, dtype=torch.float32)))      def forward(self, position_ids):         # broadcast weights to correct shape   ...

[View in documentation](modeling_reformer.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_reformer.py_docs.md)

### `predicted_class_id`

Occurrences: 2

Context: ...     logits = model(**inputs).logits          >>> predicted_class_id = logits.argmax().item()         >>> label = mode...

[View in documentation](modeling_reformer.py_docs.md)

### `predicted_token`

Occurrences: 1

Context: ...[0, mask_token_index].argmax(axis=-1)         >>> predicted_token = tokenizer.decode(predicted_token_id)         ``...

[View in documentation](modeling_reformer.py_docs.md)

### `predicted_token_id`

Occurrences: 2

Context: ...ken_id)[0].nonzero(as_tuple=True)[0]          >>> predicted_token_id = logits[0, mask_token_index].argmax(axis=-1)    ...

[View in documentation](modeling_reformer.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...s=reformer_outputs.attentions,         )      def prepare_inputs_for_generation(         self, input_ids, past_key_values=None, u...

[View in documentation](modeling_reformer.py_docs.md)

### `prev_attn_output`

Occurrences: 4

Context: ...ard_seed)      def forward(         self,         prev_attn_output,         hidden_states,         attention_mask=No...

[View in documentation](modeling_reformer.py_docs.md)

### `previous_hidden_states`

Occurrences: 3

Context: ...icmethod     def _retrieve_relevant_hidden_states(previous_hidden_states, chunk_length, num_chunks_before):         start_...

[View in documentation](modeling_reformer.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_reformer.py_docs.md)

### `probs_vectors`

Occurrences: 3

Context: ...                 ).unsqueeze(-1)                  probs_vectors = torch.exp(logits - torch.logsumexp(logits, dim=...

[View in documentation](modeling_reformer.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_reformer.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...se we use reversible residual layers         self.qa_outputs = nn.Linear(2 * config.hidden_size, config.num_la...

[View in documentation](modeling_reformer.py_docs.md)

### `query_bucket_idx`

Occurrences: 9

Context: ...   if not do_standard_self_attention:             query_bucket_idx = self._split_seq_length_dim_to(                 ...

[View in documentation](modeling_reformer.py_docs.md)

### `query_buckets`

Occurrences: 3

Context: ...ket - 1          # retrieve query buckets         query_buckets = self._hash_vectors(             query_vectors, ...

[View in documentation](modeling_reformer.py_docs.md)

### `query_indices`

Occurrences: 10

Context: ..._probs      def _compute_attn_mask(         self, query_indices, key_indices, attention_mask, query_key_dot_shape...

[View in documentation](modeling_reformer.py_docs.md)

### `query_key`

Occurrences: 6

Context: ..._size          # projection matrices         self.query_key = nn.Linear(self.hidden_size, self.all_head_size,...

[View in documentation](modeling_reformer.py_docs.md)

### `query_key_dot_shape`

Occurrences: 2

Context: ...self, query_indices, key_indices, attention_mask, query_key_dot_shape, do_standard_self_attention     ):         # atte...

[View in documentation](modeling_reformer.py_docs.md)

### `query_key_dots`

Occurrences: 23

Context: ...unk_L, Chunk_L * (1 + Num_bef + Num_aft))         query_key_dots = torch.matmul(query_vectors, key_vectors.transpo...

[View in documentation](modeling_reformer.py_docs.md)

### `query_key_dots_shape`

Occurrences: 2

Context: ...self, query_indices, key_indices, attention_mask, query_key_dots_shape, do_standard_self_attention     ):         # chun...

[View in documentation](modeling_reformer.py_docs.md)

### `query_key_vectors`

Occurrences: 25

Context: ...=past_buckets,                 )                  query_key_vectors = self._query_per_attn_head(key_value_hidden_stat...

[View in documentation](modeling_reformer.py_docs.md)

### `query_vectors`

Occurrences: 30

Context: ...    )              # get query vector             query_vectors = self.query_key(hidden_states)             query...

[View in documentation](modeling_reformer.py_docs.md)

### `random_rotations`

Occurrences: 2

Context: ...on_head_size x num_hashes x num_buckets/2         random_rotations = torch.randn(rotations_shape, device=vectors.dev...

[View in documentation](modeling_reformer.py_docs.md)

### `reduce`

Occurrences: 5

Context: ...ataclasses import dataclass from functools import reduce from operator import mul from typing import Any, ...

[View in documentation](modeling_reformer.py_docs.md)

### `reformer_outputs`

Occurrences: 16

Context: ...ot None else self.config.use_return_dict          reformer_outputs = self.reformer(             input_ids,          ...

[View in documentation](modeling_reformer.py_docs.md)

### `reformer_pytorch`

Occurrences: 2

Context: ...ithub.com/lucidrains/reformer-pytorch/blob/master/reformer_pytorch/reversible.py          assert self.training, (   ...

[View in documentation](modeling_reformer.py_docs.md)

### `register_buffer`

Occurrences: 6

Context: ...here. Need fp32 and fp16 mask values         self.register_buffer("self_mask_value_float16", torch.tensor(-1e3), pe...

[View in documentation](modeling_reformer.py_docs.md)

### `relevant_bucket_idx`

Occurrences: 2

Context: ...     # find indices of new bucket indices         relevant_bucket_idx = (bucket_idx == (bucket_idx.shape[-1] - 1)).nonz...

[View in documentation](modeling_reformer.py_docs.md)

### `relevant_bucket_idx_chunk`

Occurrences: 11

Context: ...and relevant bucket indices to its chunks         relevant_bucket_idx_chunk = self._expand_to_indices_in_relevant_chunk(relev...

[View in documentation](modeling_reformer.py_docs.md)

### `relevant_bucket_idx_chunk_all_batch`

Occurrences: 2

Context: ...r")         )          # add batch offset         relevant_bucket_idx_chunk_all_batch = relevant_bucket_idx_chunk + bucket_idx_batch_of...

[View in documentation](modeling_reformer.py_docs.md)

### `relevant_hidden_states`

Occurrences: 6

Context: ...      # select all relevant hidden states         relevant_hidden_states = hidden_states.index_select(0, relevant_bucket_i...

[View in documentation](modeling_reformer.py_docs.md)

### `reorder_cache`

Occurrences: 1

Context: ...    return self.states_cache[0].shape[1]      def reorder_cache(self, beam_idx):         for layer_idx in range(l...

[View in documentation](modeling_reformer.py_docs.md)

### `required_pos_encodings_columns`

Occurrences: 2

Context: ...sition_id = position_ids.max().item()             required_pos_encodings_columns = -(-(max_position_id + 1) // self.axial_pos_shap...

[View in documentation](modeling_reformer.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...torch.enable_grad():             next_attn_output.requires_grad = True              # set seed to have correct dr...

[View in documentation](modeling_reformer.py_docs.md)

### `res_hidden_states`

Occurrences: 4

Context: ...ed_forward_seed)             # g(Y_1)             res_hidden_states = self.feed_forward(next_attn_output)            ...

[View in documentation](modeling_reformer.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...resize model's embedding matrix         >>> model.resize_token_embeddings(new_num_tokens=model.config.vocab_size + 1)  # do...

[View in documentation](modeling_reformer.py_docs.md)

### `retain_graph`

Occurrences: 2

Context: ...   res_hidden_states.backward(grad_hidden_states, retain_graph=True)          with torch.no_grad():             ...

[View in documentation](modeling_reformer.py_docs.md)

### `return_dict`

Occurrences: 33

Context: ...output_attentions: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Ref...

[View in documentation](modeling_reformer.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...s = tokenizer("The capital of France is [MASK].", return_tensors="pt")          >>> # resize model's embedding mat...

[View in documentation](modeling_reformer.py_docs.md)

### `rotated_vectors`

Occurrences: 6

Context: ...ds x Num_Hashes x Seq_Len x Num_Buckets/2         rotated_vectors = torch.einsum("bmtd,mdhr->bmhtr", vectors, rando...

[View in documentation](modeling_reformer.py_docs.md)

### `rotated_vectors_factor`

Occurrences: 6

Context: ...ucket_factor in self.num_buckets:                 rotated_vectors_factor = rotated_vectors[..., cur_sum : cur_sum + (bucke...

[View in documentation](modeling_reformer.py_docs.md)

### `rotation_size`

Occurrences: 5

Context: ...s`: {self.num_buckets}"             )             rotation_size = self.num_buckets             num_buckets = self...

[View in documentation](modeling_reformer.py_docs.md)

### `rotations_shape`

Occurrences: 2

Context: ...       torch.manual_seed(self.hash_seed)          rotations_shape = (self.num_attention_heads, vectors.shape[-1], n...

[View in documentation](modeling_reformer.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ....div(offset, relevant_bucket_idx_chunk.shape[-1], rounding_mode="floor")         )          # add batch offset   ...

[View in documentation](modeling_reformer.py_docs.md)

### `save_for_backward`

Occurrences: 1

Context: ...  # attach params to ctx for backward         ctx.save_for_backward(attn_output.detach(), hidden_states.detach())    ...

[View in documentation](modeling_reformer.py_docs.md)

### `saved_tensors`

Occurrences: 1

Context: ...backward         attn_output, hidden_states = ctx.saved_tensors          # create tuple         output = Reformer...

[View in documentation](modeling_reformer.py_docs.md)

### `scale_offset`

Occurrences: 4

Context: ...     # torch.argsort is not stable on its own     scale_offset = torch.arange(vector.shape[dim], device=vector.d...

[View in documentation](modeling_reformer.py_docs.md)

### `scaled_vector`

Occurrences: 2

Context: ...le_offset = scale_offset.expand(vector.shape)     scaled_vector = vector.shape[dim] * vector + (scale_offset % ve...

[View in documentation](modeling_reformer.py_docs.md)

### `self_attention`

Occurrences: 5

Context: ...nd self.attn_layers[0] == "lsh":             self.self_attention = LSHSelfAttention(config, layer_idx=layer_id)   ...

[View in documentation](modeling_reformer.py_docs.md)

### `self_attention_outputs`

Occurrences: 5

Context: ... if buckets not None for LSHSelfAttention         self_attention_outputs = self.self_attention(             hidden_states=...

[View in documentation](modeling_reformer.py_docs.md)

### `self_mask`

Occurrences: 4

Context: ...s (e.g. the first token in a sequence) "          self_mask = torch.ne(query_bucket_idx.unsqueeze(-1), key_va...

[View in documentation](modeling_reformer.py_docs.md)

### `self_mask_value`

Occurrences: 3

Context: ...uery_key_dots.dtype == torch.float16:             self_mask_value = self.self_mask_value_float16.half()            ...

[View in documentation](modeling_reformer.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...ape is `[batch_size, num_attn_heads, num_hashes * seq_len // chunk_length, chunk_length, chunk_length * (1 ...

[View in documentation](modeling_reformer.py_docs.md)

### `seq_len_dim`

Occurrences: 4

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1          self.layer_norm = nn.LayerNorm(confi...

[View in documentation](modeling_reformer.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...           device = inputs_embeds.device          seq_length = input_shape[1]         if position_ids is None:...

[View in documentation](modeling_reformer.py_docs.md)

### `sequence_length`

Occurrences: 61

Context: ...       batch_size = position_ids.shape[0]         sequence_length = position_ids.shape[1]          broadcasted_weig...

[View in documentation](modeling_reformer.py_docs.md)

### `sequence_output`

Occurrences: 11

Context: ...t_attentions=output_attentions,         )         sequence_output = encoder_outputs.hidden_states          # if pad...

[View in documentation](modeling_reformer.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_reformer.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...lf):         return self.lm_head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decod...

[View in documentation](modeling_reformer.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_reformer.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_reformer.py_docs.md)

### `sorted_bucket_idx`

Occurrences: 20

Context: ...() != 0:                 key_value_hidden_states, sorted_bucket_idx, buckets = self._get_relevant_hid_states_and_buck...

[View in documentation](modeling_reformer.py_docs.md)

### `sorted_bucket_idx_per_hash`

Occurrences: 11

Context: ...dx is not longer then sequence length             sorted_bucket_idx_per_hash = sorted_bucket_idx % sequence_length            ...

[View in documentation](modeling_reformer.py_docs.md)

### `split_dim_shape`

Occurrences: 3

Context: ..."""         batch_size = vectors.shape[0]         split_dim_shape = (batch_size, num_attn_heads, dim_factor_1, dim_...

[View in documentation](modeling_reformer.py_docs.md)

### `sqrt_num`

Occurrences: 4

Context: ...           )          # scale key vectors         sqrt_num = np.sqrt(self.attention_head_size)         key_v...

[View in documentation](modeling_reformer.py_docs.md)

### `stack`

Occurrences: 1

Context: ...ayers[::-1]):             # pop last buckets from stack             buckets = all_buckets[-1]            ...

[View in documentation](modeling_reformer.py_docs.md)

### `start_dim`

Occurrences: 4

Context: ...     offset_buckets = (buckets + offsets).flatten(start_dim=2, end_dim=3)          return offset_buckets     ...

[View in documentation](modeling_reformer.py_docs.md)

### `start_idx_pos_encodings`

Occurrences: 6

Context: ..._ids=None, position_ids=None, inputs_embeds=None, start_idx_pos_encodings=0):         if input_ids is not None:            ...

[View in documentation](modeling_reformer.py_docs.md)

### `start_indices_chunk`

Occurrences: 2

Context: ...ndices of where chunk starts and its size         start_indices_chunk = ((indices[:, -1] // self.chunk_length) - self.n...

[View in documentation](modeling_reformer.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_reformer.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_reformer.py_docs.md)

### `start_position`

Occurrences: 2

Context: ...states, chunk_length, num_chunks_before):         start_position = ((previous_hidden_states.shape[1] // chunk_leng...

[View in documentation](modeling_reformer.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...        num_hashes: Optional[int] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_reformer.py_docs.md)

### `states_cache`

Occurrences: 18

Context: ...ckets_cache: list[torch.Tensor] = []         self.states_cache: list[torch.Tensor] = []          if _distributed...

[View in documentation](modeling_reformer.py_docs.md)

### `target_mapping`

Occurrences: 4

Context: ...the model.          `num_predict` corresponds to `target_mapping.shape[1]`. If `target_mapping` is `None`, then `n...

[View in documentation](modeling_reformer.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_reformer.py_docs.md)

### `torch`

Occurrences: 217

Context: ...t Any, Optional, Union  import numpy as np import torch from torch import nn from torch.autograd.function...

[View in documentation](modeling_reformer.py_docs.md)

### `torch.autograd.function`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.autograd.function import Function from torch.nn import BCEWithLogit...

[View in documentation](modeling_reformer.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...from torch.autograd.function import Function from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_reformer.py_docs.md)

### `total_chunk_size`

Occurrences: 5

Context: ...lf.num_chunks_before) * self.chunk_length         total_chunk_size = self.chunk_length * (1 + self.num_chunks_before...

[View in documentation](modeling_reformer.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_reformer.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...`python         >>> import torch         >>> from transformers import AutoTokenizer, ReformerForMaskedLM        ...

[View in documentation](modeling_reformer.py_docs.md)

### `transposed_weights`

Occurrences: 2

Context: ...t 2D correctly drops dims 1 and 2                 transposed_weights = weights.transpose(2, 1)                 # drop ...

[View in documentation](modeling_reformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...tools import reduce from operator import mul from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modeling_reformer.py_docs.md)

### `undo_sorted_bucket_idx`

Occurrences: 8

Context: ...h}"             )              sorted_bucket_idx, undo_sorted_bucket_idx = self._get_sorted_bucket_idx_and_undo_sorted_buc...

[View in documentation](modeling_reformer.py_docs.md)

### `update`

Occurrences: 2

Context: ...""         return len(self.states_cache)      def update(         self,         buckets: torch.Tensor,    ...

[View in documentation](modeling_reformer.py_docs.md)

### `use_cache`

Occurrences: 42

Context: ...s=None,         past_buckets_states=None,         use_cache=False,         output_attentions=False,         c...

[View in documentation](modeling_reformer.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_reformer.py_docs.md)

### `value_states`

Occurrences: 2

Context: ... Updates the cache with the new `key_states` and `value_states` for the layer `layer_idx`.          Parameters: ...

[View in documentation](modeling_reformer.py_docs.md)

### `value_vectors`

Occurrences: 36

Context: ...ttn_head(key_value_hidden_states)                 value_vectors = self._value_per_attn_head(key_value_hidden_stat...

[View in documentation](modeling_reformer.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size)         self.position_embedd...

[View in documentation](modeling_reformer.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_reformer.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...=None,         device=None,     ):         logger.warning_once(             f"Input ids are automatically padded...

[View in documentation](modeling_reformer.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_reformer.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ...ropout = config.hidden_dropout_prob          self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_reformer.py_docs.md)

