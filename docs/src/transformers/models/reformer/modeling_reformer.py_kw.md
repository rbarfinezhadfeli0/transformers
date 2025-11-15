# Keyword Map for `src/transformers/models/reformer/modeling_reformer.py`

## File Path and Links

- **Original File**: `../../src/transformers/models/reformer/modeling_reformer.py`
- **Documentation**: [`modeling_reformer.py_docs.md`](./modeling_reformer.py_docs.md)
- **Parent Folder**: `src/transformers/models/reformer`

## Keywords

This file contains 105 identified keywords and concepts:


### .

- **`...`**: Python module import: ...
  - [View in documentation](./modeling_reformer.py_docs.md#...)
- **`...activations`**: Python module import: ...activations
  - [View in documentation](./modeling_reformer.py_docs.md#...activations)
- **`...generation`**: Python module import: ...generation
  - [View in documentation](./modeling_reformer.py_docs.md#...generation)
- **`...modeling_outputs`**: Python module import: ...modeling_outputs
  - [View in documentation](./modeling_reformer.py_docs.md#...modeling_outputs)
- **`...modeling_utils`**: Python module import: ...modeling_utils
  - [View in documentation](./modeling_reformer.py_docs.md#...modeling_utils)
- **`...pytorch_utils`**: Python module import: ...pytorch_utils
  - [View in documentation](./modeling_reformer.py_docs.md#...pytorch_utils)
- **`...utils`**: Python module import: ...utils
  - [View in documentation](./modeling_reformer.py_docs.md#...utils)
- **`.configuration_reformer`**: Python module import: .configuration_reformer
  - [View in documentation](./modeling_reformer.py_docs.md#.configuration_reformer)

### _

- **`__init__`**: Python function: __init__
  - [View in documentation](./modeling_reformer.py_docs.md#__init__)
- **`__len__`**: Python function: __len__
  - [View in documentation](./modeling_reformer.py_docs.md#__len__)
- **`_attend`**: Python function: _attend
  - [View in documentation](./modeling_reformer.py_docs.md#_attend)
- **`_compute_attn_mask`**: Python function: _compute_attn_mask
  - [View in documentation](./modeling_reformer.py_docs.md#_compute_attn_mask)
- **`_expand_to_indices_in_relevant_chunk`**: Python function: _expand_to_indices_in_relevant_chunk
  - [View in documentation](./modeling_reformer.py_docs.md#_expand_to_indices_in_relevant_chunk)
- **`_gather_by_expansion`**: Python function: _gather_by_expansion
  - [View in documentation](./modeling_reformer.py_docs.md#_gather_by_expansion)
- **`_get_least_common_mult_chunk_len`**: Python function: _get_least_common_mult_chunk_len
  - [View in documentation](./modeling_reformer.py_docs.md#_get_least_common_mult_chunk_len)
- **`_get_min_chunk_len`**: Python function: _get_min_chunk_len
  - [View in documentation](./modeling_reformer.py_docs.md#_get_min_chunk_len)
- **`_get_relevant_hid_states_and_buckets`**: Python function: _get_relevant_hid_states_and_buckets
  - [View in documentation](./modeling_reformer.py_docs.md#_get_relevant_hid_states_and_buckets)
- **`_get_sorted_bucket_idx_and_undo_sorted_bucket_idx`**: Python function: _get_sorted_bucket_idx_and_undo_sorted_bucket_idx
  - [View in documentation](./modeling_reformer.py_docs.md#_get_sorted_bucket_idx_and_undo_sorted_bucket_idx)
- **`_hash_vectors`**: Python function: _hash_vectors
  - [View in documentation](./modeling_reformer.py_docs.md#_hash_vectors)
- **`_init_attention_seed`**: Python function: _init_attention_seed
  - [View in documentation](./modeling_reformer.py_docs.md#_init_attention_seed)
- **`_init_feed_forward_seed`**: Python function: _init_feed_forward_seed
  - [View in documentation](./modeling_reformer.py_docs.md#_init_feed_forward_seed)
- **`_init_weights`**: Python function: _init_weights
  - [View in documentation](./modeling_reformer.py_docs.md#_init_weights)
- **`_len_and_dim_norm`**: Python function: _len_and_dim_norm
  - [View in documentation](./modeling_reformer.py_docs.md#_len_and_dim_norm)
- **`_len_norm`**: Python function: _len_norm
  - [View in documentation](./modeling_reformer.py_docs.md#_len_norm)
- **`_look_adjacent`**: Python function: _look_adjacent
  - [View in documentation](./modeling_reformer.py_docs.md#_look_adjacent)
- **`_merge_hidden_size_dims`**: Python function: _merge_hidden_size_dims
  - [View in documentation](./modeling_reformer.py_docs.md#_merge_hidden_size_dims)
- **`_pad_to_mult_of_chunk_length`**: Python function: _pad_to_mult_of_chunk_length
  - [View in documentation](./modeling_reformer.py_docs.md#_pad_to_mult_of_chunk_length)
- **`_query_per_attn_head`**: Python function: _query_per_attn_head
  - [View in documentation](./modeling_reformer.py_docs.md#_query_per_attn_head)
- **`_retrieve_relevant_hidden_states`**: Python function: _retrieve_relevant_hidden_states
  - [View in documentation](./modeling_reformer.py_docs.md#_retrieve_relevant_hidden_states)
- **`_ReversibleFunction`**: Python class: _ReversibleFunction
  - [View in documentation](./modeling_reformer.py_docs.md#_reversiblefunction)
- **`_set_num_buckets`**: Python function: _set_num_buckets
  - [View in documentation](./modeling_reformer.py_docs.md#_set_num_buckets)
- **`_split_hidden_size_dim`**: Python function: _split_hidden_size_dim
  - [View in documentation](./modeling_reformer.py_docs.md#_split_hidden_size_dim)
- **`_split_seq_length_dim_to`**: Python function: _split_seq_length_dim_to
  - [View in documentation](./modeling_reformer.py_docs.md#_split_seq_length_dim_to)
- **`_stable_argsort`**: Python function: _stable_argsort
  - [View in documentation](./modeling_reformer.py_docs.md#_stable_argsort)
- **`_value_per_attn_head`**: Python function: _value_per_attn_head
  - [View in documentation](./modeling_reformer.py_docs.md#_value_per_attn_head)

### A

- **`ACT2FN`**: Python module import: ACT2FN
  - [View in documentation](./modeling_reformer.py_docs.md#act2fn)
- **`Any`**: Python module import: Any
  - [View in documentation](./modeling_reformer.py_docs.md#any)
- **`apply_chunking_to_forward`**: Python module import: apply_chunking_to_forward
  - [View in documentation](./modeling_reformer.py_docs.md#apply_chunking_to_forward)
- **`AutoTokenizer`**: Python module import: AutoTokenizer
  - [View in documentation](./modeling_reformer.py_docs.md#autotokenizer)
- **`AxialPositionEmbeddings`**: Python class: AxialPositionEmbeddings
  - [View in documentation](./modeling_reformer.py_docs.md#axialpositionembeddings)

### B

- **`backward`**: Python function: backward
  - [View in documentation](./modeling_reformer.py_docs.md#backward)
- **`backward_pass`**: Python function: backward_pass
  - [View in documentation](./modeling_reformer.py_docs.md#backward_pass)
- **`BCEWithLogitsLoss`**: Python module import: BCEWithLogitsLoss
  - [View in documentation](./modeling_reformer.py_docs.md#bcewithlogitsloss)

### C

- **`CausalLMOutput`**: Python module import: CausalLMOutput
  - [View in documentation](./modeling_reformer.py_docs.md#causallmoutput)
- **`ChunkReformerFeedForward`**: Python class: ChunkReformerFeedForward
  - [View in documentation](./modeling_reformer.py_docs.md#chunkreformerfeedforward)
- **`collections`**: Python module import: collections
  - [View in documentation](./modeling_reformer.py_docs.md#collections)
- **`collections.abc`**: Python module import: collections.abc
  - [View in documentation](./modeling_reformer.py_docs.md#collections.abc)

### D

- **`dataclass`**: Python module import: dataclass
  - [View in documentation](./modeling_reformer.py_docs.md#dataclass)
- **`dataclasses`**: Python module import: dataclasses
  - [View in documentation](./modeling_reformer.py_docs.md#dataclasses)
- **`dummy_inputs`**: Python function: dummy_inputs
  - [View in documentation](./modeling_reformer.py_docs.md#dummy_inputs)

### E

- **`EfficientAttentionMixin`**: Python class: EfficientAttentionMixin
  - [View in documentation](./modeling_reformer.py_docs.md#efficientattentionmixin)

### F

- **`forward`**: Python function: forward
  - [View in documentation](./modeling_reformer.py_docs.md#forward)
- **`forward_chunk`**: Python function: forward_chunk
  - [View in documentation](./modeling_reformer.py_docs.md#forward_chunk)
- **`from`**: Python class: from
  - [View in documentation](./modeling_reformer.py_docs.md#from)
- **`Function`**: Python module import: Function
  - [View in documentation](./modeling_reformer.py_docs.md#function)
- **`functools`**: Python module import: functools
  - [View in documentation](./modeling_reformer.py_docs.md#functools)

### G

- **`GenerationMixin`**: Python module import: GenerationMixin
  - [View in documentation](./modeling_reformer.py_docs.md#generationmixin)
- **`get_input_embeddings`**: Python function: get_input_embeddings
  - [View in documentation](./modeling_reformer.py_docs.md#get_input_embeddings)
- **`get_output_embeddings`**: Python function: get_output_embeddings
  - [View in documentation](./modeling_reformer.py_docs.md#get_output_embeddings)
- **`get_seq_length`**: Python function: get_seq_length
  - [View in documentation](./modeling_reformer.py_docs.md#get_seq_length)
- **`get_start_idx`**: Python function: get_start_idx
  - [View in documentation](./modeling_reformer.py_docs.md#get_start_idx)

### I

- **`initialization`**: Python module import: initialization
  - [View in documentation](./modeling_reformer.py_docs.md#initialization)
- **`Iterable`**: Python module import: Iterable
  - [View in documentation](./modeling_reformer.py_docs.md#iterable)

### L

- **`LocalSelfAttention`**: Python class: LocalSelfAttention
  - [View in documentation](./modeling_reformer.py_docs.md#localselfattention)
- **`LSHSelfAttention`**: Python class: LSHSelfAttention
  - [View in documentation](./modeling_reformer.py_docs.md#lshselfattention)

### M

- **`mul`**: Python module import: mul
  - [View in documentation](./modeling_reformer.py_docs.md#mul)

### N

- **`namedtuple`**: Python module import: namedtuple
  - [View in documentation](./modeling_reformer.py_docs.md#namedtuple)
- **`nn`**: Python module import: nn
  - [View in documentation](./modeling_reformer.py_docs.md#nn)
- **`numpy`**: Python module import: numpy
  - [View in documentation](./modeling_reformer.py_docs.md#numpy)

### O

- **`operator`**: Python module import: operator
  - [View in documentation](./modeling_reformer.py_docs.md#operator)

### P

- **`PositionEmbeddings`**: Python class: PositionEmbeddings
  - [View in documentation](./modeling_reformer.py_docs.md#positionembeddings)
- **`prepare_inputs_for_generation`**: Python function: prepare_inputs_for_generation
  - [View in documentation](./modeling_reformer.py_docs.md#prepare_inputs_for_generation)
- **`PreTrainedModel`**: Python module import: PreTrainedModel
  - [View in documentation](./modeling_reformer.py_docs.md#pretrainedmodel)

### R

- **`reduce`**: Python module import: reduce
  - [View in documentation](./modeling_reformer.py_docs.md#reduce)
- **`ReformerAttention`**: Python class: ReformerAttention
  - [View in documentation](./modeling_reformer.py_docs.md#reformerattention)
- **`ReformerClassificationHead`**: Python class: ReformerClassificationHead
  - [View in documentation](./modeling_reformer.py_docs.md#reformerclassificationhead)
- **`ReformerConfig`**: Python module import: ReformerConfig
  - [View in documentation](./modeling_reformer.py_docs.md#reformerconfig)
- **`ReformerDynamicCache`**: Python class: ReformerDynamicCache
  - [View in documentation](./modeling_reformer.py_docs.md#reformerdynamiccache)
- **`ReformerEmbeddings`**: Python class: ReformerEmbeddings
  - [View in documentation](./modeling_reformer.py_docs.md#reformerembeddings)
- **`ReformerEncoder`**: Python class: ReformerEncoder
  - [View in documentation](./modeling_reformer.py_docs.md#reformerencoder)
- **`ReformerFeedForwardDense`**: Python class: ReformerFeedForwardDense
  - [View in documentation](./modeling_reformer.py_docs.md#reformerfeedforwarddense)
- **`ReformerFeedForwardOutput`**: Python class: ReformerFeedForwardOutput
  - [View in documentation](./modeling_reformer.py_docs.md#reformerfeedforwardoutput)
- **`ReformerForMaskedLM`**: Python class: ReformerForMaskedLM
  - [View in documentation](./modeling_reformer.py_docs.md#reformerformaskedlm)
- **`ReformerForQuestionAnswering`**: Python class: ReformerForQuestionAnswering
  - [View in documentation](./modeling_reformer.py_docs.md#reformerforquestionanswering)
- **`ReformerForSequenceClassification`**: Python class: ReformerForSequenceClassification
  - [View in documentation](./modeling_reformer.py_docs.md#reformerforsequenceclassification)
- **`ReformerLayer`**: Python class: ReformerLayer
  - [View in documentation](./modeling_reformer.py_docs.md#reformerlayer)
- **`ReformerModel`**: Python class: ReformerModel
  - [View in documentation](./modeling_reformer.py_docs.md#reformermodel)
- **`ReformerModelOutput`**: Python class: ReformerModelOutput
  - [View in documentation](./modeling_reformer.py_docs.md#reformermodeloutput)
- **`ReformerModelWithLMHead`**: Python class: ReformerModelWithLMHead
  - [View in documentation](./modeling_reformer.py_docs.md#reformermodelwithlmhead)
- **`ReformerModelWithLMHeadOutput`**: Python class: ReformerModelWithLMHeadOutput
  - [View in documentation](./modeling_reformer.py_docs.md#reformermodelwithlmheadoutput)
- **`ReformerOnlyLMHead`**: Python class: ReformerOnlyLMHead
  - [View in documentation](./modeling_reformer.py_docs.md#reformeronlylmhead)
- **`ReformerPreTrainedModel`**: Python class: ReformerPreTrainedModel
  - [View in documentation](./modeling_reformer.py_docs.md#reformerpretrainedmodel)
- **`ReformerSelfOutput`**: Python class: ReformerSelfOutput
  - [View in documentation](./modeling_reformer.py_docs.md#reformerselfoutput)
- **`reorder_cache`**: Python function: reorder_cache
  - [View in documentation](./modeling_reformer.py_docs.md#reorder_cache)
- **`ReverseSort`**: Python class: ReverseSort
  - [View in documentation](./modeling_reformer.py_docs.md#reversesort)

### S

- **`set_input_embeddings`**: Python function: set_input_embeddings
  - [View in documentation](./modeling_reformer.py_docs.md#set_input_embeddings)
- **`set_output_embeddings`**: Python function: set_output_embeddings
  - [View in documentation](./modeling_reformer.py_docs.md#set_output_embeddings)
- **`sys`**: Python module import: sys
  - [View in documentation](./modeling_reformer.py_docs.md#sys)

### T

- **`torch`**: Python module import: torch
  - [View in documentation](./modeling_reformer.py_docs.md#torch)
- **`torch.autograd.function`**: Python module import: torch.autograd.function
  - [View in documentation](./modeling_reformer.py_docs.md#torch.autograd.function)
- **`torch.nn`**: Python module import: torch.nn
  - [View in documentation](./modeling_reformer.py_docs.md#torch.nn)
- **`transformers`**: Python module import: transformers
  - [View in documentation](./modeling_reformer.py_docs.md#transformers)
- **`typing`**: Python module import: typing
  - [View in documentation](./modeling_reformer.py_docs.md#typing)

### U

- **`update`**: Python function: update
  - [View in documentation](./modeling_reformer.py_docs.md#update)
- **`URL`**: Referenced URL: http://www.apache.org/licenses/LICENSE-2.0
  - [View in documentation](./modeling_reformer.py_docs.md#url)


## File Type Keywords

- **Extension**: `.py`
- **Category**: Python Source Code
- **Location**: `src/transformers/models/reformer`

## Keyword → Section Map

Links to relevant sections in the documentation:

- [File Metadata](./modeling_reformer.py_docs.md#file-metadata)
- [Original Source](./modeling_reformer.py_docs.md#original-source)
- [High-Level Overview](./modeling_reformer.py_docs.md#high-level-overview)
- [Detailed Walkthrough](./modeling_reformer.py_docs.md#detailed-walkthrough)
- [Design & Architecture](./modeling_reformer.py_docs.md#design--architecture)
- [Performance & Complexity](./modeling_reformer.py_docs.md#performance--complexity)
- [Security & Safety](./modeling_reformer.py_docs.md#security--safety-considerations)
- [Testing & Usage](./modeling_reformer.py_docs.md#testing--usage-notes)

---

*This keyword index was automatically generated as part of a comprehensive repository documentation system.*
