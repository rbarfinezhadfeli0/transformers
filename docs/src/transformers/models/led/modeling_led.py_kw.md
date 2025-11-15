# Keywords: modeling_led.py

**File**: `src/transformers/models/led/modeling_led.py`
**Keywords extracted**: 371

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_led.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_led.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_led.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_led.py_docs.md)

### `Cache`

Occurrences: 21

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_led.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modeling_led.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_led.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_led.py_docs.md)

### `FloatTensor`

Occurrences: 89

Context: ..."         Args:             hidden_states (`torch.FloatTensor`): input to the layer of shape *(batch, seq_len, ...

[View in documentation](modeling_led.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...         " sequence classification.",             FutureWarning,         )         super().__init__(config, **kwa...

[View in documentation](modeling_led.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import _create_4...

[View in documentation](modeling_led.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...sal_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_led.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...z Beltagy, Matthew E. Peters, Arman Cohan and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_led.py_docs.md)

### `LEDClassificationHead`

Occurrences: 2

Context: ...past_key_values,)          return outputs   class LEDClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_led.py_docs.md)

### `LEDConfig`

Occurrences: 11

Context: ...docstring, logging from .configuration_led import LEDConfig   logger = logging.get_logger(__name__)   def shi...

[View in documentation](modeling_led.py_docs.md)

### `LEDDecoder`

Occurrences: 2

Context: ...tentions=all_global_attentions,         )   class LEDDecoder(LEDPreTrainedModel):     """     Transformer deco...

[View in documentation](modeling_led.py_docs.md)

### `LEDDecoderAttention`

Occurrences: 3

Context: ... self_outputs[1:]          return outputs   class LEDDecoderAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_led.py_docs.md)

### `LEDDecoderLayer`

Occurrences: 3

Context: ...eturn (hidden_states,) + attn_outputs[1:]   class LEDDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_led.py_docs.md)

### `LEDEncoder`

Occurrences: 6

Context: ...ngformer.LongformerSelfAttention with Longformer->LEDEncoder class LEDEncoderSelfAttention(nn.Module):     def...

[View in documentation](modeling_led.py_docs.md)

### `LEDEncoderAttention`

Occurrences: 2

Context: ...urn global_attn_output, global_attn_probs   class LEDEncoderAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_led.py_docs.md)

### `LEDEncoderBaseModelOutput`

Occurrences: 5

Context: ...BaseModelOutput with Longformer->LEDEncoder class LEDEncoderBaseModelOutput(ModelOutput):     r"""     attentions (`tuple(tor...

[View in documentation](modeling_led.py_docs.md)

### `LEDEncoderLayer`

Occurrences: 3

Context: ...t, attn_weights_reshaped, past_key_values   class LEDEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_led.py_docs.md)

### `LEDEncoderSelfAttention`

Occurrences: 3

Context: ...erSelfAttention with Longformer->LEDEncoder class LEDEncoderSelfAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_led.py_docs.md)

### `LEDForConditionalGeneration`

Occurrences: 6

Context: ...d. Can be used for summarization.     """ ) class LEDForConditionalGeneration(LEDPreTrainedModel, GenerationMixin):     base_mo...

[View in documentation](modeling_led.py_docs.md)

### `LEDForQuestionAnswering`

Occurrences: 2

Context: ...bal_attentions,         )   @auto_docstring class LEDForQuestionAnswering(LEDPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_led.py_docs.md)

### `LEDForSequenceClassification`

Occurrences: 3

Context: ... output) e.g. for GLUE     tasks.     """ ) class LEDForSequenceClassification(LEDPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_led.py_docs.md)

### `LEDLearnedPositionalEmbedding`

Occurrences: 3

Context: ..._mask      return expanded_attention_mask   class LEDLearnedPositionalEmbedding(nn.Embedding):     """     This module learns pos...

[View in documentation](modeling_led.py_docs.md)

### `LEDModel`

Occurrences: 5

Context: ...oss_attentions,         )   @auto_docstring class LEDModel(LEDPreTrainedModel):     _tied_weights_keys = {  ...

[View in documentation](modeling_led.py_docs.md)

### `LEDPreTrainedModel`

Occurrences: 8

Context: ...     return hidden_states   @auto_docstring class LEDPreTrainedModel(PreTrainedModel):     config: LEDConfig     base_...

[View in documentation](modeling_led.py_docs.md)

### `LEDSeq2SeqLMOutput`

Occurrences: 3

Context: ...sequence language models outputs.     """ ) class LEDSeq2SeqLMOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_led.py_docs.md)

### `LEDSeq2SeqModelOutput`

Occurrences: 3

Context: ...speed up sequential     decoding.     """ ) class LEDSeq2SeqModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_led.py_docs.md)

### `LEDSeq2SeqQuestionAnsweringModelOutput`

Occurrences: 3

Context: ...quence question answering models.     """ ) class LEDSeq2SeqQuestionAnsweringModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_led.py_docs.md)

### `LEDSeq2SeqSequenceClassifierOutput`

Occurrences: 3

Context: ...e sentence classification models.     """ ) class LEDSeq2SeqSequenceClassifierOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_led.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_led.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ... layer_id)         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_led.py_docs.md)

### `LedTokenizer`

Occurrences: 4

Context: ...ary.              Indices can be obtained using [`LedTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_led.py_docs.md)

### `LongTensor`

Occurrences: 29

Context: ... r"""         Args:             input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_led.py_docs.md)

### `LongformerBaseModelOutput`

Occurrences: 1

Context: ...ransformers.models.longformer.modeling_longformer.LongformerBaseModelOutput with Longformer->LEDEncoder class LEDEncoderBaseM...

[View in documentation](modeling_led.py_docs.md)

### `LongformerSelfAttention`

Occurrences: 1

Context: ...ransformers.models.longformer.modeling_longformer.LongformerSelfAttention with Longformer->LEDEncoder class LEDEncoderSelfA...

[View in documentation](modeling_led.py_docs.md)

### `ModelOutput`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_led ...

[View in documentation](modeling_led.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...    embed_dim,         )         self.layers = nn.ModuleList([LEDEncoderLayer(config, i) for i in range(config...

[View in documentation](modeling_led.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... and inputs_embeds is not None:             raise NotImplementedError(                 f"Passing input embeddings is cu...

[View in documentation](modeling_led.py_docs.md)

### `Optional`

Occurrences: 125

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_led.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tAndCrossAttentions from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_led.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 12

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_led.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch LED model."""  import math import warnings from d...

[View in documentation](modeling_led.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_led.py_docs.md)

### `ValueError`

Occurrences: 15

Context: ...en_id      if pad_token_id is None:         raise ValueError("config.pad_token_id has to be defined.")     # r...

[View in documentation](modeling_led.py_docs.md)

### `__init__`

Occurrences: 26

Context: ...ings up to a fixed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):  ...

[View in documentation](modeling_led.py_docs.md)

### `_chunk`

Occurrences: 3

Context: ... chunked_hidden_states      @staticmethod     def _chunk(hidden_states, window_overlap, onnx_export: bool ...

[View in documentation](modeling_led.py_docs.md)

### `_compute_attn_output_with_global_indices`

Occurrences: 2

Context: ...bal and local attn             attn_output = self._compute_attn_output_with_global_indices(                 value_vectors=value_vectors,    ...

[View in documentation](modeling_led.py_docs.md)

### `_compute_global_attn_output_from_hidden`

Occurrences: 2

Context: ...     global_attn_output, global_attn_probs = self._compute_global_attn_output_from_hidden(                 hidden_states=hidden_states,    ...

[View in documentation](modeling_led.py_docs.md)

### `_concat_with_global_key_attn_probs`

Occurrences: 2

Context: ...al key              global_key_attn_scores = self._concat_with_global_key_attn_probs(                 query_vectors=query_vectors,    ...

[View in documentation](modeling_led.py_docs.md)

### `_create_4d_causal_attention_mask`

Occurrences: 2

Context: ...tionMixin from ...modeling_attn_mask_utils import _create_4d_causal_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_led.py_docs.md)

### `_get_global_attn_indices`

Occurrences: 2

Context: ...ndex_no_global_attn_nonzero,             ) = self._get_global_attn_indices(is_index_global_attn)             # calculate glo...

[View in documentation](modeling_led.py_docs.md)

### `_mask_invalid_locations`

Occurrences: 2

Context: ...urn overlapping_chunks      @staticmethod     def _mask_invalid_locations(input_tensor, affected_seq_len) -> torch.Tensor: ...

[View in documentation](modeling_led.py_docs.md)

### `_merge_to_attention_mask`

Occurrences: 2

Context: ...inal processing         self.post_init()      def _merge_to_attention_mask(self, attention_mask: torch.Tensor, global_attent...

[View in documentation](modeling_led.py_docs.md)

### `_pad_and_diagonalize`

Occurrences: 2

Context: ...n hidden_states_padded      @staticmethod     def _pad_and_diagonalize(chunked_hidden_states):         """         shift...

[View in documentation](modeling_led.py_docs.md)

### `_pad_and_transpose_last_two_dims`

Occurrences: 2

Context: ...tentions) else outputs      @staticmethod     def _pad_and_transpose_last_two_dims(hidden_states_padded, padding):         """pads r...

[View in documentation](modeling_led.py_docs.md)

### `_pad_to_window_size`

Occurrences: 2

Context: ...n_mask + 1         return attention_mask      def _pad_to_window_size(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_led.py_docs.md)

### `_prepare_4d_attention_mask_inverted`

Occurrences: 4

Context: ...pad_token_id)      return shifted_input_ids   def _prepare_4d_attention_mask_inverted(mask: torch.Tensor, dtype: torch.dtype, tgt_len: ...

[View in documentation](modeling_led.py_docs.md)

### `_resize_final_logits_bias`

Occurrences: 2

Context: ..., pad_to_multiple_of, mean_resizing)         self._resize_final_logits_bias(new_embeddings.weight.shape[0])         return ne...

[View in documentation](modeling_led.py_docs.md)

### `_sliding_chunks_matmul_attn_probs_value`

Occurrences: 3

Context: ...te local attn only             attn_output = self._sliding_chunks_matmul_attn_probs_value(                 attn_probs, value_vectors, self....

[View in documentation](modeling_led.py_docs.md)

### `_sliding_chunks_query_key_matmul`

Occurrences: 4

Context: ..._dim).transpose(0, 1)          attn_scores = self._sliding_chunks_query_key_matmul(             query_vectors, key_vectors, self.one...

[View in documentation](modeling_led.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_led.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_led.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_led.py_docs.md)

### `affected_seq_len`

Occurrences: 11

Context: ...hod     def _mask_invalid_locations(input_tensor, affected_seq_len) -> torch.Tensor:         beginning_mask_2d = inp...

[View in documentation](modeling_led.py_docs.md)

### `all_attentions`

Occurrences: 7

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         all_g...

[View in documentation](modeling_led.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_led.py_docs.md)

### `all_global_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_global_attentions = () if (output_attentions and is_global_attn) el...

[View in documentation](modeling_led.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...=self.training)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_led.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_led.py_docs.md)

### `as_strided`

Occurrences: 4

Context: ..._states.size(2),             )             # use `as_strided` to make the chunks overlap with an overlap size ...

[View in documentation](modeling_led.py_docs.md)

### `as_tuple`

Occurrences: 3

Context: ...lobal_attn_nonzero = is_index_global_attn.nonzero(as_tuple=True)          # helper variable         is_local...

[View in documentation](modeling_led.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             is_decoder=True,             layer_i...

[View in documentation](modeling_led.py_docs.md)

### `attention_mask`

Occurrences: 72

Context: ...t_len: Optional[int] = None):     """     Expands attention_mask from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, s...

[View in documentation](modeling_led.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...e, self.embed_dim)          self.dropout = config.attention_probs_dropout_prob          self.layer_id = layer_id         attenti...

[View in documentation](modeling_led.py_docs.md)

### `attention_window`

Occurrences: 39

Context: ...ut_prob          self.layer_id = layer_id         attention_window = config.attention_window[self.layer_id]         ...

[View in documentation](modeling_led.py_docs.md)

### `attention_window_len`

Occurrences: 2

Context: ...s x seq_len x num_attn_heads x (num_global_attn + attention_window_len + 1) => bzs x num_attn_heads x seq_len x (num_glo...

[View in documentation](modeling_led.py_docs.md)

### `attn_output`

Occurrences: 18

Context: ... compute sum of global and local attn             attn_output = self._compute_attn_output_with_global_indices( ...

[View in documentation](modeling_led.py_docs.md)

### `attn_output_only_global`

Occurrences: 2

Context: ...        # compute attn output only global         attn_output_only_global = torch.matmul(             attn_probs_only_globa...

[View in documentation](modeling_led.py_docs.md)

### `attn_output_without_global`

Occurrences: 2

Context: ...        # compute attn output with global         attn_output_without_global = self._sliding_chunks_matmul_attn_probs_value(  ...

[View in documentation](modeling_led.py_docs.md)

### `attn_outputs`

Occurrences: 3

Context: ...     """         residual = hidden_states         attn_outputs = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_led.py_docs.md)

### `attn_probs`

Occurrences: 25

Context: ...y             del global_key_attn_scores          attn_probs = nn.functional.softmax(             attn_scores,...

[View in documentation](modeling_led.py_docs.md)

### `attn_probs_from_global_key`

Occurrences: 8

Context: ..., num_heads, max_num_global_attn_indices)         attn_probs_from_global_key = torch.einsum("blhd,bshd->blhs", (query_vectors,...

[View in documentation](modeling_led.py_docs.md)

### `attn_probs_only_global`

Occurrences: 2

Context: ...    # cut local attn probs to global only         attn_probs_only_global = attn_probs.narrow(-1, 0, max_num_global_attn_in...

[View in documentation](modeling_led.py_docs.md)

### `attn_probs_without_global`

Occurrences: 2

Context: ...spose(1, 2)          # reshape attn probs         attn_probs_without_global = attn_probs.narrow(             -1, max_num_glob...

[View in documentation](modeling_led.py_docs.md)

### `attn_scores`

Occurrences: 9

Context: ...um_heads, self.head_dim).transpose(0, 1)          attn_scores = self._sliding_chunks_query_key_matmul(         ...

[View in documentation](modeling_led.py_docs.md)

### `attn_weights`

Occurrences: 14

Context: ...pe)          src_len = key_states.size(1)         attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_led.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_led.py_docs.md)

### `auto_docstring`

Occurrences: 15

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_led import LEDConfig...

[View in documentation](modeling_led.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...Model(PreTrainedModel):     config: LEDConfig     base_model_prefix = "led"     supports_gradient_checkpointing = Tru...

[View in documentation](modeling_led.py_docs.md)

### `batch_size`

Occurrences: 85

Context: ...ors = self.value(hidden_states)          seq_len, batch_size, embed_dim = hidden_states.size()         assert ...

[View in documentation](modeling_led.py_docs.md)

### `beginning_input`

Occurrences: 4

Context: ...g_mask = beginning_mask.flip(dims=(1, 3))         beginning_input = input_tensor[:, :affected_seq_len, :, : affecte...

[View in documentation](modeling_led.py_docs.md)

### `beginning_mask`

Occurrences: 5

Context: ...fected_seq_len + 1).tril().flip(dims=[0])         beginning_mask = beginning_mask_2d[None, :, None, :]         end...

[View in documentation](modeling_led.py_docs.md)

### `cache`

Occurrences: 7

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_led.py_docs.md)

### `cache_position`

Occurrences: 19

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_led.py_docs.md)

### `cache_utils`

Occurrences: 6

Context: ...SELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_led.py_docs.md)

### `chunk_size`

Occurrences: 7

Context: ...with an overlap size = window_overlap             chunk_size = list(hidden_states.size())             chunk_si...

[View in documentation](modeling_led.py_docs.md)

### `chunk_stride`

Occurrences: 4

Context: ...hunk_size[1] = chunk_size[1] * 2 - 1              chunk_stride = list(hidden_states.stride())             chunk_...

[View in documentation](modeling_led.py_docs.md)

### `chunked_attn_probs`

Occurrences: 4

Context: ...len into chunks of size 2 window overlap          chunked_attn_probs = attn_probs.transpose(1, 2).reshape(            ...

[View in documentation](modeling_led.py_docs.md)

### `chunked_hidden_states`

Occurrences: 14

Context: ...d      @staticmethod     def _pad_and_diagonalize(chunked_hidden_states):         """         shift every row 1 step righ...

[View in documentation](modeling_led.py_docs.md)

### `chunked_value`

Occurrences: 2

Context: ...       chunked_value_stride[2],         )         chunked_value = padded_value.as_strided(size=chunked_value_size...

[View in documentation](modeling_led.py_docs.md)

### `chunked_value_size`

Occurrences: 2

Context: ...lap and an overlap of size window overlap         chunked_value_size = (batch_size * num_heads, chunks_count + 1, 3 * ...

[View in documentation](modeling_led.py_docs.md)

### `chunked_value_stride`

Occurrences: 7

Context: ..._count + 1, 3 * window_overlap, head_dim)         chunked_value_stride = padded_value.stride()         chunked_value_str...

[View in documentation](modeling_led.py_docs.md)

### `chunks_count`

Occurrences: 4

Context: ...       assert query.size() == key.size()          chunks_count = torch.div(seq_len, window_overlap, rounding_mod...

[View in documentation](modeling_led.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...isnan(hidden_states).any()         ):             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_led.py_docs.md)

### `classification_head`

Occurrences: 2

Context: ...         self.led = LEDModel(config)         self.classification_head = LEDClassificationHead(             config.d_mod...

[View in documentation](modeling_led.py_docs.md)

### `classifier_dropout`

Occurrences: 1

Context: ...            config.num_labels,             config.classifier_dropout,         )          # Initialize weights and appl...

[View in documentation](modeling_led.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ....decode(summary_ids[0], skip_special_tokens=True, clean_up_tokenization_spaces=True))         ```          Example Conditional g...

[View in documentation](modeling_led.py_docs.md)

### `combined_attention_mask`

Occurrences: 6

Context: ...en] -> [bsz, 1, tgt_seq_len, src_seq_len]         combined_attention_mask = None         if input_shape[-1] > 1:           ...

[View in documentation](modeling_led.py_docs.md)

### `configuration_led`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_led import LEDConfig   logger = logging.get_logger(__...

[View in documentation](modeling_led.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_led.py_docs.md)

### `cross_attentions`

Occurrences: 14

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_led.py_docs.md)

### `cross_attn_present_key_value`

Occurrences: 2

Context: ..._states)          # Cross-Attention Block         cross_attn_present_key_value = None         cross_attn_weights = None         ...

[View in documentation](modeling_led.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...      cross_attn_present_key_value = None         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_led.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_led.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_led.py_docs.md)

### `custom_intro`

Occurrences: 7

Context: ...rn dummy_inputs   @dataclass @auto_docstring(     custom_intro="""     Base class for LEDEncoder's outputs, with...

[View in documentation](modeling_led.py_docs.md)

### `d_model`

Occurrences: 12

Context: ...=layer_id)         self.output = nn.Linear(config.d_model, config.d_model)      def forward(         self, ...

[View in documentation](modeling_led.py_docs.md)

### `dataclass`

Occurrences: 6

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_led.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...h LED model."""  import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_led.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_led.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_led.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_led.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_led.py_docs.md)

### `decoder_attention_mask`

Occurrences: 15

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_led.py_docs.md)

### `decoder_attentions`

Occurrences: 11

Context: ...ptional[tuple[torch.FloatTensor, ...]] = None     decoder_attentions: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_led.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_led.py_docs.md)

### `decoder_hidden_states`

Occurrences: 11

Context: ...e     past_key_values: Optional[Cache] = None     decoder_hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_led.py_docs.md)

### `decoder_input_ids`

Occurrences: 35

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_led.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 15

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_led.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_led.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_led.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`LEDDecoderLayer`]     ...

[View in documentation](modeling_led.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_led.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_led.py_docs.md)

### `diagonal_attention_scores`

Occurrences: 9

Context: ..._overlap columns for the upper triangle.          diagonal_attention_scores = diagonal_chunked_attention_scores.new_zeros(   ...

[View in documentation](modeling_led.py_docs.md)

### `diagonal_chunked_attention_scores`

Occurrences: 9

Context: ...hunks x 2window_overlap x 2window_overlap         diagonal_chunked_attention_scores = torch.einsum("bcxd,bcyd->bcxy", (query, key))  ...

[View in documentation](modeling_led.py_docs.md)

### `diagonal_mask`

Occurrences: 2

Context: ...os everywhere and -inf inplace of padding         diagonal_mask = self._sliding_chunks_query_key_matmul(         ...

[View in documentation](modeling_led.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              if self.training an...

[View in documentation](modeling_led.py_docs.md)

### `dummy_inputs`

Occurrences: 3

Context: ...dient_checkpointing = True      @property     def dummy_inputs(self):         pad_token = self.config.pad_token_...

[View in documentation](modeling_led.py_docs.md)

### `each`

Occurrences: 15

Context: ...erModel.forward`] to avoid redoing the padding on each layer.          The *attention_mask* is changed i...

[View in documentation](modeling_led.py_docs.md)

### `embed_dim`

Occurrences: 54

Context: ...n_size / config.num_attention_heads)         self.embed_dim = config.hidden_size          self.query = nn.Lin...

[View in documentation](modeling_led.py_docs.md)

### `embed_pos`

Occurrences: 2

Context: ...index_global_attn.flatten().any().item()          embed_pos = self.embed_positions(input_shape)          hidd...

[View in documentation](modeling_led.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ..._size, embed_dim, self.padding_idx)          self.embed_positions = LEDLearnedPositionalEmbedding(             self...

[View in documentation](modeling_led.py_docs.md)

### `embed_tokens`

Occurrences: 11

Context: ...r`].      Args:         config: LEDConfig         embed_tokens (nn.Embedding): output embedding     """      def...

[View in documentation](modeling_led.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int):         super().__init__(num_embeddings, e...

[View in documentation](modeling_led.py_docs.md)

### `encoder_attention_mask`

Occurrences: 11

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_led.py_docs.md)

### `encoder_attentions`

Occurrences: 11

Context: ...ptional[tuple[torch.FloatTensor, ...]] = None     encoder_attentions: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_led.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = LEDDecoderAttention(             self.embed_dim...

[View in documentation](modeling_led.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_led.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_led.py_docs.md)

### `encoder_global_attentions`

Occurrences: 15

Context: ...lues` input) to speed up sequential decoding.     encoder_global_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_led.py_docs.md)

### `encoder_hidden_states`

Occurrences: 20

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_led.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 11

Context: ...ptional[tuple[torch.FloatTensor, ...]] = None     encoder_last_hidden_state: Optional[torch.FloatTensor] = None     encoder_h...

[View in documentation](modeling_led.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...s and is_global_attn) else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_led.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         self....

[View in documentation](modeling_led.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self-attention layers. Each layer is a     [`LED...

[View in documentation](modeling_led.py_docs.md)

### `encoder_outputs`

Occurrences: 28

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_led.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_led.py_docs.md)

### `encoder_states`

Occurrences: 9

Context: ... p=self.dropout, training=self.training)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_led.py_docs.md)

### `end_logits`

Occurrences: 8

Context: ...rt_logits: Optional[torch.FloatTensor] = None     end_logits: Optional[torch.FloatTensor] = None     past_key_...

[View in documentation](modeling_led.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_led.py_docs.md)

### `end_positions`

Occurrences: 9

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_led.py_docs.md)

### `ending_input`

Occurrences: 4

Context: ...e(beginning_mask.bool(), beginning_input)         ending_input = input_tensor[:, -affected_seq_len:, :, -(affect...

[View in documentation](modeling_led.py_docs.md)

### `ending_mask`

Occurrences: 4

Context: ...ask = beginning_mask_2d[None, :, None, :]         ending_mask = beginning_mask.flip(dims=(1, 3))         beginn...

[View in documentation](modeling_led.py_docs.md)

### `eos_mask`

Occurrences: 3

Context: ...states = outputs[0]  # last hidden state          eos_mask = input_ids.eq(self.config.eos_token_id).to(hidde...

[View in documentation](modeling_led.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...../glossary#input-ids)              LED uses the `eos_token_id` as the starting token for `decoder_input_ids` ge...

[View in documentation](modeling_led.py_docs.md)

### `every`

Occurrences: 14

Context: ...chunked_hidden_states):         """         shift every row 1 step right, converting columns into diagona...

[View in documentation](modeling_led.py_docs.md)

### `expanded_attention_mask`

Occurrences: 4

Context: ...ype)      inverted_mask = 1.0 - expanded_mask     expanded_attention_mask = inverted_mask.masked_fill(inverted_mask.bool(),...

[View in documentation](modeling_led.py_docs.md)

### `expanded_mask`

Occurrences: 2

Context: ... tgt_len if tgt_len is not None else src_len      expanded_mask = mask[:, None, None, :].expand(bsz, 1, tgt_len, ...

[View in documentation](modeling_led.py_docs.md)

### `extra_bias`

Occurrences: 2

Context: ...ias[:, :new_num_tokens]         else:             extra_bias = torch.zeros((1, new_num_tokens - old_num_tokens...

[View in documentation](modeling_led.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_led.py_docs.md)

### `final_logits_bias`

Occurrences: 8

Context: ...x = "led"     _keys_to_ignore_on_load_missing = ["final_logits_bias"]     _tied_weights_keys = {         "lm_head.wei...

[View in documentation](modeling_led.py_docs.md)

### `float_mask`

Occurrences: 4

Context: ...t to fp32/fp16 then replace 1's with -inf         float_mask = remove_from_windowed_attention_mask.type_as(que...

[View in documentation](modeling_led.py_docs.md)

### `forward`

Occurrences: 18

Context: ....__init__(num_embeddings, embedding_dim)      def forward(self, input_ids_shape: torch.Size, past_key_value...

[View in documentation](modeling_led.py_docs.md)

### `from`

Occurrences: 38

Context: ...yTorch LED model."""  import math import warnings from dataclasses import dataclass from typing import O...

[View in documentation](modeling_led.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...          >>> model = LEDForConditionalGeneration.from_pretrained("allenai/led-large-16384-arxiv")         >>> toke...

[View in documentation](modeling_led.py_docs.md)

### `full_like`

Occurrences: 2

Context: ...ected_seq_len, :, : affected_seq_len + 1] = torch.full_like(             beginning_input, -float("inf")      ...

[View in documentation](modeling_led.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...):         return self.led.get_encoder()      def get_decoder(self):         return self.led.get_decoder()     ...

[View in documentation](modeling_led.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ... self.decoder.embed_tokens = self.shared      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_led.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modeling_led.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_led import LEDConfig   logger = logging.get_logger(__name__)   def shift_tokens_right(input_ids: tor...

[View in documentation](modeling_led.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         #...

[View in documentation](modeling_led.py_docs.md)

### `global`

Occurrences: 74

Context: ...     # separate projection layers for tokens with global attention         self.query_global = nn.Linear(c...

[View in documentation](modeling_led.py_docs.md)

### `global_attention_mask`

Occurrences: 32

Context: ...ttention_mask(self, attention_mask: torch.Tensor, global_attention_mask: torch.Tensor):         # longformer self-attenti...

[View in documentation](modeling_led.py_docs.md)

### `global_attentions`

Occurrences: 6

Context: ...to 0, the values should be         accessed from `global_attentions`.     global_attentions (`tuple(torch.FloatTensor...

[View in documentation](modeling_led.py_docs.md)

### `global_attn_hidden_states`

Occurrences: 3

Context: ...]          # prepare global hidden states         global_attn_hidden_states = hidden_states.new_zeros(max_num_global_attn_ind...

[View in documentation](modeling_led.py_docs.md)

### `global_attn_mask`

Occurrences: 1

Context: ...(), torch.finfo(dtype).min)      # make sure that global_attn_mask is positive     expanded_attention_mask = expande...

[View in documentation](modeling_led.py_docs.md)

### `global_attn_output`

Occurrences: 9

Context: ...omputation         if is_global_attn:             global_attn_output, global_attn_probs = self._compute_global_attn_ou...

[View in documentation](modeling_led.py_docs.md)

### `global_attn_probs`

Occurrences: 8

Context: ...f is_global_attn:             global_attn_output, global_attn_probs = self._compute_global_attn_output_from_hidden(  ...

[View in documentation](modeling_led.py_docs.md)

### `global_attn_probs_float`

Occurrences: 2

Context: ...len)          # compute global attn probs         global_attn_probs_float = nn.functional.softmax(             global_attn_...

[View in documentation](modeling_led.py_docs.md)

### `global_attn_scores`

Occurrences: 19

Context: ... head_dim)          # compute attn scores         global_attn_scores = torch.bmm(global_query_vectors_only_global, glo...

[View in documentation](modeling_led.py_docs.md)

### `global_key_attn_scores`

Occurrences: 3

Context: ...te global attn probs from global key              global_key_attn_scores = self._concat_with_global_key_attn_probs(       ...

[View in documentation](modeling_led.py_docs.md)

### `global_key_vectors`

Occurrences: 4

Context: ...f.query_global(global_attn_hidden_states)         global_key_vectors = self.key_global(hidden_states)         global_v...

[View in documentation](modeling_led.py_docs.md)

### `global_query_vectors_only_global`

Occurrences: 5

Context: ...    ]          # global key, query, value         global_query_vectors_only_global = self.query_global(global_attn_hidden_states)   ...

[View in documentation](modeling_led.py_docs.md)

### `global_value_vectors`

Occurrences: 4

Context: ..._vectors = self.key_global(hidden_states)         global_value_vectors = self.value_global(hidden_states)          # nor...

[View in documentation](modeling_led.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...embedding = nn.LayerNorm(embed_dim)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_led.py_docs.md)

### `head_dim`

Occurrences: 37

Context: ...m_heads = config.num_attention_heads         self.head_dim = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_led.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...     total_num_heads, num_chunks, window_overlap, hidden_dim = chunked_hidden_states.size()         chunked_hi...

[View in documentation](modeling_led.py_docs.md)

### `hidden_size`

Occurrences: 16

Context: ...id):         super().__init__()         if config.hidden_size % config.num_attention_heads != 0:             ra...

[View in documentation](modeling_led.py_docs.md)

### `hidden_states`

Occurrences: 159

Context: ... = config      def forward(         self,         hidden_states,         attention_mask=None,         is_index_ma...

[View in documentation](modeling_led.py_docs.md)

### `hidden_states_padded`

Occurrences: 9

Context: ...icmethod     def _pad_and_transpose_last_two_dims(hidden_states_padded, padding):         """pads rows and then flips ro...

[View in documentation](modeling_led.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_led.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_led.py_docs.md)

### `inner_dim`

Occurrences: 3

Context: ...__(         self,         input_dim: int,         inner_dim: int,         num_classes: int,         pooler_dr...

[View in documentation](modeling_led.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ...asks."""      def __init__(         self,         input_dim: int,         inner_dim: int,         num_classes...

[View in documentation](modeling_led.py_docs.md)

### `input_ids`

Occurrences: 62

Context: ...ing.get_logger(__name__)   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_led.py_docs.md)

### `input_ids_padding`

Occurrences: 2

Context: ...    if inputs_embeds is not None:                 input_ids_padding = inputs_embeds.new_full(                     (ba...

[View in documentation](modeling_led.py_docs.md)

### `input_ids_shape`

Occurrences: 3

Context: ...embeddings, embedding_dim)      def forward(self, input_ids_shape: torch.Size, past_key_values_length: int = 0):   ...

[View in documentation](modeling_led.py_docs.md)

### `input_shape`

Occurrences: 15

Context: ...an even value. Given {attention_window}")         input_shape = input_ids.shape if input_ids is not None else i...

[View in documentation](modeling_led.py_docs.md)

### `input_tensor`

Occurrences: 6

Context: ...    @staticmethod     def _mask_invalid_locations(input_tensor, affected_seq_len) -> torch.Tensor:         begin...

[View in documentation](modeling_led.py_docs.md)

### `inputs_embeds`

Occurrences: 52

Context: ...or,         attention_mask: torch.Tensor,         inputs_embeds: torch.Tensor,         pad_token_id: int,     ): ...

[View in documentation](modeling_led.py_docs.md)

### `inputs_embeds_padding`

Occurrences: 2

Context: ...ype=torch.long,                 )                 inputs_embeds_padding = self.embed_tokens(input_ids_padding)           ...

[View in documentation](modeling_led.py_docs.md)

### `inverted_mask`

Occurrences: 4

Context: ...].expand(bsz, 1, tgt_len, src_len).to(dtype)      inverted_mask = 1.0 - expanded_mask     expanded_attention_mask...

[View in documentation](modeling_led.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None         bsz, tgt_l...

[View in documentation](modeling_led.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...,         dropout: Optional[float] = 0.0,         is_decoder: Optional[bool] = False,         bias: Optional[b...

[View in documentation](modeling_led.py_docs.md)

### `is_global_attn`

Occurrences: 16

Context: ...=None,         is_index_global_attn=None,         is_global_attn=None,         output_attentions=False,     ):    ...

[View in documentation](modeling_led.py_docs.md)

### `is_index_global_attn`

Occurrences: 16

Context: ..._mask=None,         is_index_masked=None,         is_index_global_attn=None,         is_global_attn=None,         output...

[View in documentation](modeling_led.py_docs.md)

### `is_index_global_attn_nonzero`

Occurrences: 17

Context: ...     max_num_global_attn_indices,                 is_index_global_attn_nonzero,                 is_local_index_global_attn_nonze...

[View in documentation](modeling_led.py_docs.md)

### `is_index_masked`

Occurrences: 15

Context: ...dden_states,         attention_mask=None,         is_index_masked=None,         is_index_global_attn=None,         ...

[View in documentation](modeling_led.py_docs.md)

### `is_local_index_global_attn`

Occurrences: 3

Context: ...as_tuple=True)          # helper variable         is_local_index_global_attn = torch.arange(             max_num_global_attn_i...

[View in documentation](modeling_led.py_docs.md)

### `is_local_index_global_attn_nonzero`

Occurrences: 18

Context: ...    is_index_global_attn_nonzero,                 is_local_index_global_attn_nonzero,                 is_local_index_no_global_attn_no...

[View in documentation](modeling_led.py_docs.md)

### `is_local_index_no_global_attn_nonzero`

Occurrences: 13

Context: ..._local_index_global_attn_nonzero,                 is_local_index_no_global_attn_nonzero,             ) = self._get_global_attn_indices(is...

[View in documentation](modeling_led.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...elf.q_proj(hidden_states) * self.scaling          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_led.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_led.py_docs.md)

### `key_global`

Occurrences: 2

Context: ...(config.hidden_size, self.embed_dim)         self.key_global = nn.Linear(config.hidden_size, self.embed_dim)  ...

[View in documentation](modeling_led.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_led.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_led.py_docs.md)

### `key_vectors`

Occurrences: 10

Context: ...query_vectors = self.query(hidden_states)         key_vectors = self.key(hidden_states)         value_vectors =...

[View in documentation](modeling_led.py_docs.md)

### `key_vectors_only_global`

Occurrences: 3

Context: ...         # create only global key vectors         key_vectors_only_global = key_vectors.new_zeros(             batch_size, ...

[View in documentation](modeling_led.py_docs.md)

### `kv_cache`

Occurrences: 5

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_led.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...every token         in the sequence.     """      last_hidden_state: torch.FloatTensor     hidden_states: Optional[tu...

[View in documentation](modeling_led.py_docs.md)

### `layer_id`

Occurrences: 11

Context: ...ention(nn.Module):     def __init__(self, config, layer_id):         super().__init__()         if config.hi...

[View in documentation](modeling_led.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ...lse,         bias: Optional[bool] = True,         layer_idx: Optional[bool] = None,     ):         super().__...

[View in documentation](modeling_led.py_docs.md)

### `layer_outputs`

Occurrences: 9

Context: ...elf.layerdrop):  # skip the layer                 layer_outputs = (None, None, None)             else:           ...

[View in documentation](modeling_led.py_docs.md)

### `layernorm_embedding`

Occurrences: 4

Context: ... i in range(config.encoder_layers)])         self.layernorm_embedding = nn.LayerNorm(embed_dim)          self.gradient_...

[View in documentation](modeling_led.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...logits_bias"]     _tied_weights_keys = {         "lm_head.weight": "led.shared.weight",     }      def __in...

[View in documentation](modeling_led.py_docs.md)

### `lm_logits`

Occurrences: 4

Context: ... cache_position=cache_position,         )         lm_logits = self.lm_head(outputs[0]) + self.final_logits_bi...

[View in documentation](modeling_led.py_docs.md)

### `local_attn_probs`

Occurrences: 2

Context: ...n_window_size * 2 + 1,         ], (             f"local_attn_probs should be of size ({batch_size}, {seq_len}, {self...

[View in documentation](modeling_led.py_docs.md)

### `longformer_self_attn`

Occurrences: 2

Context: ...ayer_id):         super().__init__()         self.longformer_self_attn = LEDEncoderSelfAttention(config, layer_id=layer_...

[View in documentation](modeling_led.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_led.py_docs.md)

### `masked_fill`

Occurrences: 4

Context: ..._mask     expanded_attention_mask = inverted_mask.masked_fill(inverted_mask.bool(), torch.finfo(dtype).min)    ...

[View in documentation](modeling_led.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_led.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...ead(outputs[0]) + self.final_logits_bias          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_led.py_docs.md)

### `math`

Occurrences: 3

Context: ...der the License. """PyTorch LED model."""  import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_led.py_docs.md)

### `max_decoder_position_embeddings`

Occurrences: 1

Context: ...ken_id         self.max_target_positions = config.max_decoder_position_embeddings          self.embed_tokens = nn.Embedding(config....

[View in documentation](modeling_led.py_docs.md)

### `max_encoder_position_embeddings`

Occurrences: 1

Context: ...ken_id         self.max_source_positions = config.max_encoder_position_embeddings          if isinstance(config.attention_window, i...

[View in documentation](modeling_led.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...ttention_mask=global_attention_mask, num_beams=3, max_length=32)         >>> print(tokenizer.decode(summary_id...

[View in documentation](modeling_led.py_docs.md)

### `max_num_global_attn_indices`

Occurrences: 30

Context: ...ough out forward fn             (                 max_num_global_attn_indices,                 is_index_global_attn_nonzero,   ...

[View in documentation](modeling_led.py_docs.md)

### `max_source_positions`

Occurrences: 2

Context: ...lf.padding_idx = config.pad_token_id         self.max_source_positions = config.max_encoder_position_embeddings         ...

[View in documentation](modeling_led.py_docs.md)

### `max_target_positions`

Occurrences: 2

Context: ...lf.padding_idx = config.pad_token_id         self.max_target_positions = config.max_decoder_position_embeddings         ...

[View in documentation](modeling_led.py_docs.md)

### `mean_resizing`

Occurrences: 2

Context: ...s: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True     ) -> nn.Embedding:         new_e...

[View in documentation](modeling_led.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import _create_4d_causal_attention_mask from ...m...

[View in documentation](modeling_led.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ...73cad511124e845ca388/src/transformers/models/bart/modeling_bart.py#L1153         if decoder_input_ids is None and...

[View in documentation](modeling_led.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...s import _create_4d_causal_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_led.py_docs.md)

### `modeling_led`

Occurrences: 4

Context: ...ant to change padding behavior, you should read [`modeling_led._prepare_decoder_inputs`] and modify             ...

[View in documentation](modeling_led.py_docs.md)

### `modeling_longformer`

Occurrences: 2

Context: ...s)   # Copied from transformers.models.longformer.modeling_longformer.LongformerSelfAttention with Longformer->LEDEncod...

[View in documentation](modeling_led.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions ...

[View in documentation](modeling_led.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...BaseModelOutputWithPastAndCrossAttentions from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_led.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_led.py_docs.md)

### `new_bias`

Occurrences: 3

Context: ... if new_num_tokens <= old_num_tokens:             new_bias = self.final_logits_bias[:, :new_num_tokens]     ...

[View in documentation](modeling_led.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...izing: bool = True     ) -> nn.Embedding:         new_embeddings = super().resize_token_embeddings(new_num_tokens,...

[View in documentation](modeling_led.py_docs.md)

### `new_full`

Occurrences: 1

Context: ...                input_ids_padding = inputs_embeds.new_full(                     (batch_size, padding_len),  ...

[View in documentation](modeling_led.py_docs.md)

### `new_num_tokens`

Occurrences: 6

Context: ...)      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, m...

[View in documentation](modeling_led.py_docs.md)

### `new_ones`

Occurrences: 2

Context: ...g_chunks_query_key_matmul(             float_mask.new_ones(size=float_mask.size()), float_mask, self.one_sid...

[View in documentation](modeling_led.py_docs.md)

### `new_zeros`

Occurrences: 5

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_led.py_docs.md)

### `nonzero_global_attn_output`

Occurrences: 2

Context: ... get only non zero global attn output             nonzero_global_attn_output = global_attn_output[                 is_local_in...

[View in documentation](modeling_led.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0:             raise ValueError(              ...

[View in documentation](modeling_led.py_docs.md)

### `num_attn_heads`

Occurrences: 4

Context: ...put_attentions:                 # bzs x seq_len x num_attn_heads x (num_global_attn + attention_window_len + 1) =>...

[View in documentation](modeling_led.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...uts, global_attention_mask=global_attention_mask, num_beams=3, max_length=32)         >>> print(tokenizer.dec...

[View in documentation](modeling_led.py_docs.md)

### `num_chunks`

Occurrences: 6

Context: ...72, 0.2629 ]         """         total_num_heads, num_chunks, window_overlap, hidden_dim = chunked_hidden_stat...

[View in documentation](modeling_led.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ...  input_dim: int,         inner_dim: int,         num_classes: int,         pooler_dropout: float,     ):      ...

[View in documentation](modeling_led.py_docs.md)

### `num_embeddings`

Occurrences: 4

Context: ...xed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):         super().__init...

[View in documentation](modeling_led.py_docs.md)

### `num_global_attn`

Occurrences: 4

Context: ...              # bzs x seq_len x num_attn_heads x (num_global_attn + attention_window_len + 1) => bzs x num_attn_hea...

[View in documentation](modeling_led.py_docs.md)

### `num_global_attn_indices`

Occurrences: 3

Context: ...forward pass"""         # helper variable         num_global_attn_indices = is_index_global_attn.long().sum(dim=1)         ...

[View in documentation](modeling_led.py_docs.md)

### `num_heads`

Occurrences: 70

Context: ...num_attention_heads})"             )         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_led.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...ntion_window = [config.attention_window] * config.num_hidden_layers  # one value per layer         else:             ...

[View in documentation](modeling_led.py_docs.md)

### `num_labels`

Occurrences: 14

Context: ...:         Classification (or regression if config.num_labels==1) loss.     logits (`torch.FloatTensor` of shap...

[View in documentation](modeling_led.py_docs.md)

### `num_rows`

Occurrences: 1

Context: ...       0.2629,         ]         window_overlap = num_rows = 4         ```                       (pad & diag...

[View in documentation](modeling_led.py_docs.md)

### `old_num_tokens`

Occurrences: 3

Context: ..._bias(self, new_num_tokens: int) -> None:         old_num_tokens = self.final_logits_bias.shape[-1]         if new...

[View in documentation](modeling_led.py_docs.md)

### `one_sided_attn_window_size`

Occurrences: 7

Context: ...Given {attention_window}"         )          self.one_sided_attn_window_size = attention_window // 2          self.config = co...

[View in documentation](modeling_led.py_docs.md)

### `onnx_export`

Occurrences: 4

Context: ...hod     def _chunk(hidden_states, window_overlap, onnx_export: bool = False):         """convert into overlappi...

[View in documentation](modeling_led.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_led.py_docs.md)

### `output_attentions`

Occurrences: 71

Context: ...l_attn=None,         is_global_attn=None,         output_attentions=False,     ):         """         [`LEDEncoderSel...

[View in documentation](modeling_led.py_docs.md)

### `output_hidden_states`

Occurrences: 37

Context: ...eds=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,     ):         r"...

[View in documentation](modeling_led.py_docs.md)

### `overlapping_chunks`

Occurrences: 3

Context: ...        hidden_states.size(2),         ]          overlapping_chunks = torch.empty(chunk_size, device=hidden_states.de...

[View in documentation](modeling_led.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...en_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True...

[View in documentation](modeling_led.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...    @property     def dummy_inputs(self):         pad_token = self.config.pad_token_id         input_ids = to...

[View in documentation](modeling_led.py_docs.md)

### `pad_token_id`

Occurrences: 17

Context: ...  def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_led.py_docs.md)

### `padded_value`

Occurrences: 4

Context: ...nce and another window overlap at the end         padded_value = nn.functional.pad(value, (0, 0, window_overlap,...

[View in documentation](modeling_led.py_docs.md)

### `padding_idx`

Occurrences: 6

Context: ...          embed_dim = config.d_model         self.padding_idx = config.pad_token_id         self.max_source_pos...

[View in documentation](modeling_led.py_docs.md)

### `padding_len`

Occurrences: 12

Context: ...   batch_size, seq_len = input_shape[:2]          padding_len = (attention_window - seq_len % attention_window)...

[View in documentation](modeling_led.py_docs.md)

### `past_key_values`

Occurrences: 68

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_led.py_docs.md)

### `past_key_values_length`

Occurrences: 7

Context: ...   def forward(self, input_ids_shape: torch.Size, past_key_values_length: int = 0):         """`input_ids_shape` is expect...

[View in documentation](modeling_led.py_docs.md)

### `pooler_dropout`

Occurrences: 2

Context: ...inner_dim: int,         num_classes: int,         pooler_dropout: float,     ):         super().__init__()        ...

[View in documentation](modeling_led.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def _merge_to_attention_mask(self, attenti...

[View in documentation](modeling_led.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...uts.encoder_global_attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return shift...

[View in documentation](modeling_led.py_docs.md)

### `present_key_value`

Occurrences: 1

Context: ...tention         hidden_states, self_attn_weights, present_key_value = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_led.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.config.num_label...

[View in documentation](modeling_led.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...values.is_updated[self.layer_idx] = True          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_led.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_led.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...         self.led = LEDModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_led.py_docs.md)

### `query_global`

Occurrences: 2

Context: ...ers for tokens with global attention         self.query_global = nn.Linear(config.hidden_size, self.embed_dim)  ...

[View in documentation](modeling_led.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...n_states.size()          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_led.py_docs.md)

### `query_vectors`

Occurrences: 11

Context: ...se(0, 1)          # project hidden states         query_vectors = self.query(hidden_states)         key_vectors =...

[View in documentation](modeling_led.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...         self.led = LEDModel(config)         self.register_buffer("final_logits_bias", torch.zeros((1, self.led.sha...

[View in documentation](modeling_led.py_docs.md)

### `remove_from_windowed_attention_mask`

Occurrences: 3

Context: ...      # values to pad for attention probs         remove_from_windowed_attention_mask = (attention_mask != 0)[:, :, None, None]        ...

[View in documentation](modeling_led.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...):         return self.led.get_decoder()      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multip...

[View in documentation](modeling_led.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_led.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...> inputs = tokenizer.encode(ARTICLE_TO_SUMMARIZE, return_tensors="pt")          >>> # Global attention on the firs...

[View in documentation](modeling_led.py_docs.md)

### `rounding_mode`

Occurrences: 5

Context: ....div(hidden_states.size(1), (window_overlap * 2), rounding_mode="trunc"),                 window_overlap * 2,    ...

[View in documentation](modeling_led.py_docs.md)

### `selected_attn_probs`

Occurrences: 1

Context: ...        # attn = torch.einsum('blhs,bshd->blhd', (selected_attn_probs, selected_v))         # compute attn output only ...

[View in documentation](modeling_led.py_docs.md)

### `selected_v`

Occurrences: 1

Context: ...h.einsum('blhs,bshd->blhd', (selected_attn_probs, selected_v))         # compute attn output only global      ...

[View in documentation](modeling_led.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_led.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...     self.embed_dim = config.d_model         self.self_attn = LEDEncoderAttention(config, layer_id)         s...

[View in documentation](modeling_led.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...EDEncoderAttention(config, layer_id)         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_led.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self-Attention         hidden_states, self_attn_weights, present_key_value = self.self_attn(             ...

[View in documentation](modeling_led.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...""Input shape: Batch x Time x Channel"""          self_outputs = self.longformer_self_attn(             hidden_s...

[View in documentation](modeling_led.py_docs.md)

### `sentence_representation`

Occurrences: 2

Context: ...t have the same number of <eos> tokens.")         sentence_representation = hidden_states[eos_mask, :].view(hidden_states.s...

[View in documentation](modeling_led.py_docs.md)

### `seq_len`

Occurrences: 53

Context: ...):     """     Expands attention_mask from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, src_seq_len]`.     ""...

[View in documentation](modeling_led.py_docs.md)

### `sequence_length`

Occurrences: 22

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length, x +         attention_window + 1)`, where `x` is...

[View in documentation](modeling_led.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          logits = self.qa_outputs(se...

[View in documentation](modeling_led.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...ddings(self):         return self.shared      def set_input_embeddings(self, value):         self.shared = value        ...

[View in documentation](modeling_led.py_docs.md)

### `shift_tokens_right`

Occurrences: 4

Context: ...fig   logger = logging.get_logger(__name__)   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decod...

[View in documentation](modeling_led.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_led.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_led.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...       >>> print(tokenizer.decode(summary_ids[0], skip_special_tokens=True, clean_up_tokenization_spaces=True))        ...

[View in documentation](modeling_led.py_docs.md)

### `src_len`

Occurrences: 15

Context: ..., 1, tgt_seq_len, src_seq_len]`.     """     bsz, src_len = mask.size()     tgt_len = tgt_len if tgt_len is...

[View in documentation](modeling_led.py_docs.md)

### `src_seq_len`

Occurrences: 4

Context: ...k from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, src_seq_len]`.     """     bsz, src_len = mask.size()     tgt...

[View in documentation](modeling_led.py_docs.md)

### `start_logits`

Occurrences: 9

Context: ...     loss: Optional[torch.FloatTensor] = None     start_logits: Optional[torch.FloatTensor] = None     end_logit...

[View in documentation](modeling_led.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_led.py_docs.md)

### `start_positions`

Occurrences: 9

Context: ...mask: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_led.py_docs.md)

### `summary_ids`

Occurrences: 2

Context: ...] = 1          >>> # Generate Summary         >>> summary_ids = model.generate(inputs, global_attention_mask=gl...

[View in documentation](modeling_led.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig: LEDConfig     base_model_prefix = "led"     supports_gradient_checkpointing = True      @property     def dummy_inputs(self):...

[View in documentation](modeling_led.py_docs.md)

### `target_sequence_length`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_led.py_docs.md)

### `tgt_len`

Occurrences: 24

Context: ..._inverted(mask: torch.Tensor, dtype: torch.dtype, tgt_len: Optional[int] = None):     """     Expands atten...

[View in documentation](modeling_led.py_docs.md)

### `tgt_seq_len`

Occurrences: 4

Context: ...attention_mask from `[bsz, seq_len]` to `[bsz, 1, tgt_seq_len, src_seq_len]`.     """     bsz, src_len = mask.s...

[View in documentation](modeling_led.py_docs.md)

### `torch`

Occurrences: 219

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_led.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_led.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_led.py_docs.md)

### `total_num_heads`

Occurrences: 6

Context: ...14, -1.1600, 0.5372, 0.2629 ]         """         total_num_heads, num_chunks, window_overlap, hidden_dim = chunked...

[View in documentation](modeling_led.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...return super().forward(positions)   # Copied from transformers.models.longformer.modeling_longformer.LongformerS...

[View in documentation](modeling_led.py_docs.md)

### `transformers.models.longformer.modeling_longformer.LongformerBaseModelOutput`

Occurrences: 1

Context: ...al and global attentions.     """ ) # Copied from transformers.models.longformer.modeling_longformer.LongformerBaseModelOutput with Longformer->LEDEncoder class LEDEncoderBaseM...

[View in documentation](modeling_led.py_docs.md)

### `transformers.models.longformer.modeling_longformer.LongformerSelfAttention`

Occurrences: 1

Context: ...return super().forward(positions)   # Copied from transformers.models.longformer.modeling_longformer.LongformerSelfAttention with Longformer->LEDEncoder class LEDEncoderSelfA...

[View in documentation](modeling_led.py_docs.md)

### `type_as`

Occurrences: 3

Context: ... float_mask = remove_from_windowed_attention_mask.type_as(query_vectors).masked_fill(             remove_fr...

[View in documentation](modeling_led.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_led.py_docs.md)

### `unique_consecutive`

Occurrences: 1

Context: ...d).to(hidden_states.device)          if len(torch.unique_consecutive(eos_mask.sum(1))) > 1:             raise ValueErr...

[View in documentation](modeling_led.py_docs.md)

### `use_cache`

Occurrences: 45

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_led.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # check input_ids and inputs_embeds     ...

[View in documentation](modeling_led.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_led.py_docs.md)

### `value_global`

Occurrences: 2

Context: ...(config.hidden_size, self.embed_dim)         self.value_global = nn.Linear(config.hidden_size, self.embed_dim)  ...

[View in documentation](modeling_led.py_docs.md)

### `value_states`

Occurrences: 11

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_led.py_docs.md)

### `value_vectors`

Occurrences: 10

Context: ...    key_vectors = self.key(hidden_states)         value_vectors = self.value(hidden_states)          seq_len, bat...

[View in documentation](modeling_led.py_docs.md)

### `value_vectors_only_global`

Occurrences: 3

Context: ...      # get value vectors for global only         value_vectors_only_global = value_vectors.new_zeros(             batch_size...

[View in documentation](modeling_led.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_led.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...ow         if padding_len > 0:             logger.warning_once(                 f"Input ids are automatically pa...

[View in documentation](modeling_led.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...nse. """PyTorch LED model."""  import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_led.py_docs.md)

### `window_overlap`

Occurrences: 66

Context: ...    0.5372,             0.2629,         ]         window_overlap = num_rows = 4         ```                       ...

[View in documentation](modeling_led.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: .... 2020)         >>> global_attention_mask = torch.zeros_like(inputs)         >>> global_attention_mask[:, 0] =...

[View in documentation](modeling_led.py_docs.md)

