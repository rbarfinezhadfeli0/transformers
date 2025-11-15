# Keywords: modeling_longformer.py

**File**: `src/transformers/models/longformer/modeling_longformer.py`
**Keywords extracted**: 303

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN, gelu from ...modeling_layers import GradientChec...

[View in documentation](modeling_longformer.py_docs.md)

### `AutoTokenizer`

Occurrences: 7

Context: ...    >>> from transformers import LongformerModel, AutoTokenizer          >>> model = LongformerModel.from_pretrai...

[View in documentation](modeling_longformer.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_longformer.py_docs.md)

### `BertEmbeddings`

Occurrences: 1

Context: ...gformerEmbeddings(nn.Module):     """     Same as BertEmbeddings with a tiny tweak for positional embeddings index...

[View in documentation](modeling_longformer.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class LongformerIntermediate(nn.Module):     def ...

[View in documentation](modeling_longformer.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput class LongformerOutput(nn.Module):     def __init...

[View in documentation](modeling_longformer.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler class LongformerPooler(nn.Module):     def __init...

[View in documentation](modeling_longformer.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput class LongformerSelfOutput(nn.Module):     def __...

[View in documentation](modeling_longformer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN, gelu...

[View in documentation](modeling_longformer.py_docs.md)

### `FloatTensor`

Occurrences: 80

Context: ...delOutput):     r"""     attentions (`tuple(torch.FloatTensor)`, *optional*, returned when `output_attentions=T...

[View in documentation](modeling_longformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...mport ACT2FN, gelu from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_longformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ight 2020 The Allen Institute for AI team and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_longformer.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_longformer.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...er tokens attend to them).         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerAttention`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class LongformerAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerBaseModelOutput`

Occurrences: 2

Context: ...tes, local and global attentions.     """ ) class LongformerBaseModelOutput(ModelOutput):     r"""     attentions (`tuple(tor...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerBaseModelOutputWithPooling`

Occurrences: 3

Context: ...ooling of the last hidden states.     """ ) class LongformerBaseModelOutputWithPooling(ModelOutput):     r"""     pooler_output (`torch....

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerClassificationHead`

Occurrences: 2

Context: ...dd_pooling_layer=False)         self.classifier = LongformerClassificationHead(config)          # Initialize weights and apply f...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerConfig`

Occurrences: 2

Context: ...ng, logging from .configuration_longformer import LongformerConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerEmbeddings`

Occurrences: 2

Context: ... incremental_indices.long() + padding_idx   class LongformerEmbeddings(nn.Module):     """     Same as BertEmbeddings wi...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerEncoder`

Occurrences: 2

Context: ... attn_output)         return layer_output   class LongformerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerForMaskedLM`

Occurrences: 4

Context: ...bal_attentions,         )   @auto_docstring class LongformerForMaskedLM(LongformerPreTrainedModel):     _tied_weights_key...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerForMultipleChoice`

Occurrences: 2

Context: ...bal_attentions,         )   @auto_docstring class LongformerForMultipleChoice(LongformerPreTrainedModel):     def __init__(self...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerForQuestionAnswering`

Occurrences: 4

Context: ...es)         return output   @auto_docstring class LongformerForQuestionAnswering(LongformerPreTrainedModel):     def __init__(self...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class LongformerForSequenceClassification(LongformerPreTrainedModel):     def __init__(self...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerForTokenClassification`

Occurrences: 2

Context: ...bal_attentions,         )   @auto_docstring class LongformerForTokenClassification(LongformerPreTrainedModel):     def __init__(self...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerIntermediate`

Occurrences: 2

Context: ....models.bert.modeling_bert.BertIntermediate class LongformerIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerLMHead`

Occurrences: 2

Context: ...erta.RobertaLMHead with Roberta->Longformer class LongformerLMHead(nn.Module):     """Longformer Head for masked lan...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class LongformerLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerMaskedLMOutput`

Occurrences: 3

Context: ...r masked language models outputs.     """ ) class LongformerMaskedLMOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerModel`

Occurrences: 11

Context: ...adding to         *attention_window* happens in [`LongformerModel.forward`] to avoid redoing the padding on each la...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerMultipleChoiceModelOutput`

Occurrences: 3

Context: ...ultiple choice Longformer models.     """ ) class LongformerMultipleChoiceModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerOutput`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertOutput class LongformerOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerPooler`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertPooler class LongformerPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerPreTrainedModel`

Occurrences: 8

Context: ...oder(x)          return x   @auto_docstring class LongformerPreTrainedModel(PreTrainedModel):     config: LongformerConfig   ...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerQuestionAnsweringModelOutput`

Occurrences: 3

Context: ...tion answering Longformer models.     """ ) class LongformerQuestionAnsweringModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerSelfAttention`

Occurrences: 6

Context: ...tion_ids.unsqueeze(0).expand(input_shape)   class LongformerSelfAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerSelfOutput`

Occurrences: 2

Context: ...rs.models.bert.modeling_bert.BertSelfOutput class LongformerSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerSequenceClassifierOutput`

Occurrences: 3

Context: ...f sentence classification models.     """ ) class LongformerSequenceClassifierOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_longformer.py_docs.md)

### `LongformerTokenClassifierOutput`

Occurrences: 3

Context: ...s of token classification models.     """ ) class LongformerTokenClassifierOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_longformer.py_docs.md)

### `ModelOutput`

Occurrences: 8

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_long...

[View in documentation](modeling_longformer.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([LongformerLayer(config, layer_id=i) for i in ran...

[View in documentation](modeling_longformer.py_docs.md)

### `Optional`

Occurrences: 94

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_longformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_longformer.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_longformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Longformer model."""  import math from dataclasse...

[View in documentation](modeling_longformer.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...position_id = pad_token_id as in modeling_roberta.RobertaEmbeddings                 position_ids = nn.functional.pad(...

[View in documentation](modeling_longformer.py_docs.md)

### `RobertaModel`

Occurrences: 1

Context: ...Model):     """     This class copied code from [`RobertaModel`] and overwrote standard self-attention with long...

[View in documentation](modeling_longformer.py_docs.md)

### `SoftMax`

Occurrences: 4

Context: ...ing head (scores for each vocabulary token before SoftMax).     attentions (`tuple(torch.FloatTensor)`, *op...

[View in documentation](modeling_longformer.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...onfig.num_attention_heads != 0:             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_longformer.py_docs.md)

### `__init__`

Occurrences: 34

Context: ... positional embeddings indexing.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_longformer.py_docs.md)

### `_chunk`

Occurrences: 3

Context: ... chunked_hidden_states      @staticmethod     def _chunk(hidden_states, window_overlap, onnx_export: bool ...

[View in documentation](modeling_longformer.py_docs.md)

### `_compute_attn_output_with_global_indices`

Occurrences: 2

Context: ...bal and local attn             attn_output = self._compute_attn_output_with_global_indices(                 value_vectors=value_vectors,    ...

[View in documentation](modeling_longformer.py_docs.md)

### `_compute_global_attention_mask`

Occurrences: 3

Context: ...ken_indices.view(batch_size, 3, 2)[:, 0, 1]   def _compute_global_attention_mask(input_ids, sep_token_id, before_sep_token=True): ...

[View in documentation](modeling_longformer.py_docs.md)

### `_compute_global_attn_output_from_hidden`

Occurrences: 2

Context: ...     global_attn_output, global_attn_probs = self._compute_global_attn_output_from_hidden(                 hidden_states=hidden_states,    ...

[View in documentation](modeling_longformer.py_docs.md)

### `_concat_with_global_key_attn_probs`

Occurrences: 2

Context: ...al key              global_key_attn_scores = self._concat_with_global_key_attn_probs(                 query_vectors=query_vectors,    ...

[View in documentation](modeling_longformer.py_docs.md)

### `_get_global_attn_indices`

Occurrences: 2

Context: ...ndex_no_global_attn_nonzero,             ) = self._get_global_attn_indices(is_index_global_attn)             # calculate glo...

[View in documentation](modeling_longformer.py_docs.md)

### `_get_question_end_index`

Occurrences: 2

Context: ...ional[tuple[torch.FloatTensor, ...]] = None   def _get_question_end_index(input_ids, sep_token_id):     """     Computes th...

[View in documentation](modeling_longformer.py_docs.md)

### `_mask_invalid_locations`

Occurrences: 2

Context: ...urn overlapping_chunks      @staticmethod     def _mask_invalid_locations(input_tensor, affected_seq_len) -> torch.Tensor: ...

[View in documentation](modeling_longformer.py_docs.md)

### `_merge_to_attention_mask`

Occurrences: 2

Context: ...en_type_ids, position_ids, inputs_embeds      def _merge_to_attention_mask(self, attention_mask: torch.Tensor, global_attent...

[View in documentation](modeling_longformer.py_docs.md)

### `_pad_and_diagonalize`

Occurrences: 2

Context: ...n hidden_states_padded      @staticmethod     def _pad_and_diagonalize(chunked_hidden_states):         """         shift...

[View in documentation](modeling_longformer.py_docs.md)

### `_pad_and_transpose_last_two_dims`

Occurrences: 2

Context: ...tentions) else outputs      @staticmethod     def _pad_and_transpose_last_two_dims(hidden_states_padded, padding):         """pads r...

[View in documentation](modeling_longformer.py_docs.md)

### `_pad_to_window_size`

Occurrences: 2

Context: ... self.embeddings.word_embeddings = value      def _pad_to_window_size(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_longformer.py_docs.md)

### `_sliding_chunks_matmul_attn_probs_value`

Occurrences: 3

Context: ...te local attn only             attn_output = self._sliding_chunks_matmul_attn_probs_value(                 attn_probs, value_vectors, self....

[View in documentation](modeling_longformer.py_docs.md)

### `_sliding_chunks_query_key_matmul`

Occurrences: 4

Context: ..._dim).transpose(0, 1)          attn_scores = self._sliding_chunks_query_key_matmul(             query_vectors, key_vectors, self.one...

[View in documentation](modeling_longformer.py_docs.md)

### `add_pooling_layer`

Occurrences: 7

Context: ...ficient.      """      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_longformer.py_docs.md)

### `affected_seq_len`

Occurrences: 11

Context: ...hod     def _mask_invalid_locations(input_tensor, affected_seq_len) -> torch.Tensor:         beginning_mask_2d = inp...

[View in documentation](modeling_longformer.py_docs.md)

### `all_attentions`

Occurrences: 7

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None  # All local ...

[View in documentation](modeling_longformer.py_docs.md)

### `all_global_attentions`

Occurrences: 5

Context: ...ntions else None  # All local attentions.         all_global_attentions = () if (output_attentions and is_global_attn) el...

[View in documentation](modeling_longformer.py_docs.md)

### `all_hidden_states`

Occurrences: 9

Context: ...index_global_attn.flatten().any().item()          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_longformer.py_docs.md)

### `all_tokens`

Occurrences: 2

Context: ...  >>> end_logits = outputs.end_logits         >>> all_tokens = tokenizer.convert_ids_to_tokens(input_ids[0].to...

[View in documentation](modeling_longformer.py_docs.md)

### `answer_tokens`

Occurrences: 2

Context: ...ids_to_tokens(input_ids[0].tolist())          >>> answer_tokens = all_tokens[torch.argmax(start_logits) : torch.a...

[View in documentation](modeling_longformer.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_longformer.py_docs.md)

### `as_strided`

Occurrences: 4

Context: ..._states.size(2),             )             # use `as_strided` to make the chunks overlap with an overlap size ...

[View in documentation](modeling_longformer.py_docs.md)

### `as_tuple`

Occurrences: 3

Context: ...lobal_attn_nonzero = is_index_global_attn.nonzero(as_tuple=True)          # helper variable         is_local...

[View in documentation](modeling_longformer.py_docs.md)

### `attention_mask`

Occurrences: 70

Context: ...sk with True in locations of global attention     attention_mask = torch.arange(input_ids.shape[1], device=input_i...

[View in documentation](modeling_longformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...e, self.embed_dim)          self.dropout = config.attention_probs_dropout_prob          self.layer_id = layer_id         attenti...

[View in documentation](modeling_longformer.py_docs.md)

### `attention_window`

Occurrences: 75

Context: ...tch_size, num_heads, sequence_length, x +         attention_window + 1)`, where `x` is the number of tokens with glo...

[View in documentation](modeling_longformer.py_docs.md)

### `attention_window_len`

Occurrences: 2

Context: ...s x seq_len x num_attn_heads x (num_global_attn + attention_window_len + 1) => bzs x num_attn_heads x seq_len x (num_glo...

[View in documentation](modeling_longformer.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ... compute sum of global and local attn             attn_output = self._compute_attn_output_with_global_indices( ...

[View in documentation](modeling_longformer.py_docs.md)

### `attn_output_only_global`

Occurrences: 2

Context: ...        # compute attn output only global         attn_output_only_global = torch.matmul(             attn_probs_only_globa...

[View in documentation](modeling_longformer.py_docs.md)

### `attn_output_without_global`

Occurrences: 2

Context: ...        # compute attn output with global         attn_output_without_global = self._sliding_chunks_matmul_attn_probs_value(  ...

[View in documentation](modeling_longformer.py_docs.md)

### `attn_probs`

Occurrences: 23

Context: ...y             del global_key_attn_scores          attn_probs = nn.functional.softmax(             attn_scores,...

[View in documentation](modeling_longformer.py_docs.md)

### `attn_probs_from_global_key`

Occurrences: 8

Context: ..., num_heads, max_num_global_attn_indices)         attn_probs_from_global_key = torch.einsum("blhd,bshd->blhs", (query_vectors,...

[View in documentation](modeling_longformer.py_docs.md)

### `attn_probs_only_global`

Occurrences: 2

Context: ...    # cut local attn probs to global only         attn_probs_only_global = attn_probs.narrow(-1, 0, max_num_global_attn_in...

[View in documentation](modeling_longformer.py_docs.md)

### `attn_probs_without_global`

Occurrences: 2

Context: ...spose(1, 2)          # reshape attn probs         attn_probs_without_global = attn_probs.narrow(             -1, max_num_glob...

[View in documentation](modeling_longformer.py_docs.md)

### `attn_scores`

Occurrences: 9

Context: ...um_heads, self.head_dim).transpose(0, 1)          attn_scores = self._sliding_chunks_query_key_matmul(         ...

[View in documentation](modeling_longformer.py_docs.md)

### `auto_docstring`

Occurrences: 21

Context: ...king_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_longformer import Lo...

[View in documentation](modeling_longformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: LongformerConfig     base_model_prefix = "longformer"     supports_gradient_checkpointin...

[View in documentation](modeling_longformer.py_docs.md)

### `batch_size`

Occurrences: 87

Context: ...orch.FloatTensor` (one for each layer) of shape `(batch_size, num_heads, sequence_length, x +         attentio...

[View in documentation](modeling_longformer.py_docs.md)

### `before_sep_token`

Occurrences: 4

Context: ...te_global_attention_mask(input_ids, sep_token_id, before_sep_token=True):     """     Computes global attention mask...

[View in documentation](modeling_longformer.py_docs.md)

### `beginning_input`

Occurrences: 4

Context: ...g_mask = beginning_mask.flip(dims=(1, 3))         beginning_input = input_tensor[:, :affected_seq_len, :, : affecte...

[View in documentation](modeling_longformer.py_docs.md)

### `beginning_mask`

Occurrences: 5

Context: ...fected_seq_len + 1).tril().flip(dims=[0])         beginning_mask = beginning_mask_2d[None, :, None, :]         end...

[View in documentation](modeling_longformer.py_docs.md)

### `chunk_size`

Occurrences: 7

Context: ...with an overlap size = window_overlap             chunk_size = list(hidden_states.size())             chunk_si...

[View in documentation](modeling_longformer.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...lf.output = LongformerOutput(config)         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_longformer.py_docs.md)

### `chunk_stride`

Occurrences: 4

Context: ...hunk_size[1] = chunk_size[1] * 2 - 1              chunk_stride = list(hidden_states.stride())             chunk_...

[View in documentation](modeling_longformer.py_docs.md)

### `chunked_attn_probs`

Occurrences: 4

Context: ...len into chunks of size 2 window overlap          chunked_attn_probs = attn_probs.transpose(1, 2).reshape(            ...

[View in documentation](modeling_longformer.py_docs.md)

### `chunked_hidden_states`

Occurrences: 14

Context: ...d      @staticmethod     def _pad_and_diagonalize(chunked_hidden_states):         """         shift every row 1 step righ...

[View in documentation](modeling_longformer.py_docs.md)

### `chunked_value`

Occurrences: 2

Context: ...       chunked_value_stride[2],         )         chunked_value = padded_value.as_strided(size=chunked_value_size...

[View in documentation](modeling_longformer.py_docs.md)

### `chunked_value_size`

Occurrences: 2

Context: ...lap and an overlap of size window overlap         chunked_value_size = (batch_size * num_heads, chunks_count + 1, 3 * ...

[View in documentation](modeling_longformer.py_docs.md)

### `chunked_value_stride`

Occurrences: 7

Context: ..._count + 1, 3 * window_overlap, head_dim)         chunked_value_stride = padded_value.stride()         chunked_value_str...

[View in documentation](modeling_longformer.py_docs.md)

### `chunks_count`

Occurrences: 4

Context: ...       assert query.size() == key.size()          chunks_count = torch.div(seq_len, window_overlap, rounding_mod...

[View in documentation](modeling_longformer.py_docs.md)

### `configuration_longformer`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_longformer import LongformerConfig   logger = logging.get_lo...

[View in documentation](modeling_longformer.py_docs.md)

### `convert_ids_to_tokens`

Occurrences: 1

Context: ...uts.end_logits         >>> all_tokens = tokenizer.convert_ids_to_tokens(input_ids[0].tolist())          >>> answer_tokens...

[View in documentation](modeling_longformer.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...wer = tokenizer.decode(         ...     tokenizer.convert_tokens_to_ids(answer_tokens)         ... )  # remove space prep...

[View in documentation](modeling_longformer.py_docs.md)

### `copied`

Occurrences: 1

Context: ...ongformerPreTrainedModel):     """     This class copied code from [`RobertaModel`] and overwrote standard...

[View in documentation](modeling_longformer.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...).to(torch.bool)      return attention_mask   def create_position_ids_from_input_ids(input_ids, padding_idx):     """     Replace non-...

[View in documentation](modeling_longformer.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds)          if input_ids is not None:...

[View in documentation](modeling_longformer.py_docs.md)

### `custom_intro`

Occurrences: 8

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for Longformer's outputs, with...

[View in documentation](modeling_longformer.py_docs.md)

### `dataclass`

Occurrences: 8

Context: ...er model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_longformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ..."""PyTorch Longformer model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_longformer.py_docs.md)

### `diagonal_attention_scores`

Occurrences: 9

Context: ..._overlap columns for the upper triangle.          diagonal_attention_scores = diagonal_chunked_attention_scores.new_zeros(   ...

[View in documentation](modeling_longformer.py_docs.md)

### `diagonal_chunked_attention_scores`

Occurrences: 9

Context: ...hunks x 2window_overlap x 2window_overlap         diagonal_chunked_attention_scores = torch.einsum("bcxd,bcyd->bcxy", (query, key))  ...

[View in documentation](modeling_longformer.py_docs.md)

### `diagonal_mask`

Occurrences: 2

Context: ...os everywhere and -inf inplace of padding         diagonal_mask = self._sliding_chunks_query_key_matmul(         ...

[View in documentation](modeling_longformer.py_docs.md)

### `each`

Occurrences: 24

Context: ...`):         Tuple of `torch.FloatTensor` (one for each layer) of shape `(batch_size, num_heads, sequence...

[View in documentation](modeling_longformer.py_docs.md)

### `embed_dim`

Occurrences: 15

Context: ...n_size / config.num_attention_heads)         self.embed_dim = config.hidden_size          self.query = nn.Lin...

[View in documentation](modeling_longformer.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...shape)[             :, 0, 0, :         ]          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_longformer.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...s, inputs_embeds=inputs_embeds         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_longformer.py_docs.md)

### `end_logits`

Occurrences: 11

Context: ...rt_logits: Optional[torch.FloatTensor] = None     end_logits: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_longformer.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_longformer.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_longformer.py_docs.md)

### `ending_input`

Occurrences: 4

Context: ...e(beginning_mask.bool(), beginning_input)         ending_input = input_tensor[:, -affected_seq_len:, :, -(affect...

[View in documentation](modeling_longformer.py_docs.md)

### `ending_mask`

Occurrences: 4

Context: ...ask = beginning_mask_2d[None, :, None, :]         ending_mask = beginning_mask.flip(dims=(1, 3))         beginn...

[View in documentation](modeling_longformer.py_docs.md)

### `every`

Occurrences: 37

Context: ...ntion heads. Those are the attention weights from every token in the sequence to every token with        ...

[View in documentation](modeling_longformer.py_docs.md)

### `expand_as`

Occurrences: 3

Context: ...is True:         attention_mask = (attention_mask.expand_as(input_ids) < question_end_index).to(torch.bool)  ...

[View in documentation](modeling_longformer.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_longformer.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ng symbols     are ignored. This is modified from fairseq's `utils.make_positions`.      Args:         x: t...

[View in documentation](modeling_longformer.py_docs.md)

### `ff_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.ff_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_longformer.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_longformer.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...) if token_type_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modeling_longformer.py_docs.md)

### `flat_global_attention_mask`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_global_attention_mask = (             global_attention_mask.view(-1, gl...

[View in documentation](modeling_longformer.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... ],                 dim=1,             )          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modeling_longformer.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ... not None             else None         )         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modeling_longformer.py_docs.md)

### `flat_position_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_position_ids = position_ids.view(-1, position_ids.size(-1)) if...

[View in documentation](modeling_longformer.py_docs.md)

### `flat_token_type_ids`

Occurrences: 2

Context: ...1)) if position_ids is not None else None         flat_token_type_ids = token_type_ids.view(-1, token_type_ids.size(-1)...

[View in documentation](modeling_longformer.py_docs.md)

### `float_mask`

Occurrences: 4

Context: ...t to fp32/fp16 then replace 1's with -inf         float_mask = remove_from_windowed_attention_mask.type_as(que...

[View in documentation](modeling_longformer.py_docs.md)

### `forward`

Occurrences: 23

Context: ...er to set `global_attention_mask` manually in the forward function to avoid this error."     )     return s...

[View in documentation](modeling_longformer.py_docs.md)

### `from`

Occurrences: 56

Context: ...nse. """PyTorch Longformer model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_longformer.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...utoTokenizer          >>> model = LongformerModel.from_pretrained("allenai/longformer-base-4096")         >>> token...

[View in documentation](modeling_longformer.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_longformer.py_docs.md)

### `full_like`

Occurrences: 2

Context: ...ected_seq_len, :, : affected_seq_len + 1] = torch.full_like(             beginning_input, -float("inf")      ...

[View in documentation](modeling_longformer.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)[             :, 0, 0...

[View in documentation](modeling_longformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_longformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...former import LongformerConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_longformer.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.lm_head.decoder      d...

[View in documentation](modeling_longformer.py_docs.md)

### `global`

Occurrences: 116

Context: ... outputs, with potential hidden states, local and global attentions.     """ ) class LongformerBaseModelOu...

[View in documentation](modeling_longformer.py_docs.md)

### `global_attention_mask`

Occurrences: 45

Context: ...ering. You"         " might also consider to set `global_attention_mask` manually in the forward function to avoid this e...

[View in documentation](modeling_longformer.py_docs.md)

### `global_attentions`

Occurrences: 34

Context: ...to 0, the values should be         accessed from `global_attentions`.     global_attentions (`tuple(torch.FloatTensor...

[View in documentation](modeling_longformer.py_docs.md)

### `global_attn_hidden_states`

Occurrences: 3

Context: ...]          # prepare global hidden states         global_attn_hidden_states = hidden_states.new_zeros(max_num_global_attn_ind...

[View in documentation](modeling_longformer.py_docs.md)

### `global_attn_output`

Occurrences: 9

Context: ...omputation         if is_global_attn:             global_attn_output, global_attn_probs = self._compute_global_attn_ou...

[View in documentation](modeling_longformer.py_docs.md)

### `global_attn_probs`

Occurrences: 8

Context: ...f is_global_attn:             global_attn_output, global_attn_probs = self._compute_global_attn_output_from_hidden(  ...

[View in documentation](modeling_longformer.py_docs.md)

### `global_attn_probs_float`

Occurrences: 2

Context: ...len)          # compute global attn probs         global_attn_probs_float = nn.functional.softmax(             global_attn_...

[View in documentation](modeling_longformer.py_docs.md)

### `global_attn_scores`

Occurrences: 19

Context: ... head_dim)          # compute attn scores         global_attn_scores = torch.bmm(global_query_vectors_only_global, glo...

[View in documentation](modeling_longformer.py_docs.md)

### `global_key_attn_scores`

Occurrences: 3

Context: ...te global attn probs from global key              global_key_attn_scores = self._concat_with_global_key_attn_probs(       ...

[View in documentation](modeling_longformer.py_docs.md)

### `global_key_vectors`

Occurrences: 4

Context: ...f.query_global(global_attn_hidden_states)         global_key_vectors = self.key_global(hidden_states)         global_v...

[View in documentation](modeling_longformer.py_docs.md)

### `global_query_vectors_only_global`

Occurrences: 5

Context: ...    ]          # global key, query, value         global_query_vectors_only_global = self.query_global(global_attn_hidden_states)   ...

[View in documentation](modeling_longformer.py_docs.md)

### `global_value_vectors`

Occurrences: 4

Context: ..._vectors = self.key_global(hidden_states)         global_value_vectors = self.value_global(hidden_states)          # nor...

[View in documentation](modeling_longformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_longformer.py_docs.md)

### `head_dim`

Occurrences: 27

Context: ...m_heads = config.num_attention_heads         self.head_dim = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_longformer.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_longformer.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...     total_num_heads, num_chunks, window_overlap, hidden_dim = chunked_hidden_states.size()         chunked_hi...

[View in documentation](modeling_longformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          self.padding_idx = config.pad_token_id ...

[View in documentation](modeling_longformer.py_docs.md)

### `hidden_size`

Occurrences: 34

Context: ...utput (`torch.FloatTensor` of shape `(batch_size, hidden_size)`):         Last layer hidden-state of the first ...

[View in documentation](modeling_longformer.py_docs.md)

### `hidden_states`

Occurrences: 106

Context: ..."""      last_hidden_state: torch.FloatTensor     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_longformer.py_docs.md)

### `hidden_states_padded`

Occurrences: 9

Context: ...icmethod     def _pad_and_transpose_last_two_dims(hidden_states_padded, padding):         """pads rows and then flips ro...

[View in documentation](modeling_longformer.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_longformer.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_longformer.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...A.     mask = input_ids.ne(padding_idx).int()     incremental_indices = torch.cumsum(mask, dim=1).type_as(mask) * mask ...

[View in documentation](modeling_longformer.py_docs.md)

### `input_ids`

Occurrences: 83

Context: ... the second dimension of the input tensors. (see *input_ids* above).          Classification scores (before S...

[View in documentation](modeling_longformer.py_docs.md)

### `input_ids_padding`

Occurrences: 2

Context: ...    if inputs_embeds is not None:                 input_ids_padding = inputs_embeds.new_full(                     (ba...

[View in documentation](modeling_longformer.py_docs.md)

### `input_shape`

Occurrences: 13

Context: ...s)          if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_longformer.py_docs.md)

### `input_tensor`

Occurrences: 10

Context: ...    @staticmethod     def _mask_invalid_locations(input_tensor, affected_seq_len) -> torch.Tensor:         begin...

[View in documentation](modeling_longformer.py_docs.md)

### `inputs_embeds`

Occurrences: 50

Context: ...ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):         if position_ids is None:          ...

[View in documentation](modeling_longformer.py_docs.md)

### `inputs_embeds_padding`

Occurrences: 2

Context: ...ype=torch.long,                 )                 inputs_embeds_padding = self.embeddings(input_ids_padding)             ...

[View in documentation](modeling_longformer.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_longformer.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...uts      def ff_chunk(self, attn_output):         intermediate_output = self.intermediate(attn_output)         layer_ou...

[View in documentation](modeling_longformer.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_longformer.py_docs.md)

### `is_global_attn`

Occurrences: 17

Context: ...=None,         is_index_global_attn=None,         is_global_attn=None,         output_attentions=False,     ):    ...

[View in documentation](modeling_longformer.py_docs.md)

### `is_index_global_attn`

Occurrences: 16

Context: ..._mask=None,         is_index_masked=None,         is_index_global_attn=None,         is_global_attn=None,         output...

[View in documentation](modeling_longformer.py_docs.md)

### `is_index_global_attn_nonzero`

Occurrences: 17

Context: ...     max_num_global_attn_indices,                 is_index_global_attn_nonzero,                 is_local_index_global_attn_nonze...

[View in documentation](modeling_longformer.py_docs.md)

### `is_index_masked`

Occurrences: 15

Context: ...dden_states,         attention_mask=None,         is_index_masked=None,         is_index_global_attn=None,         ...

[View in documentation](modeling_longformer.py_docs.md)

### `is_local_index_global_attn`

Occurrences: 3

Context: ...as_tuple=True)          # helper variable         is_local_index_global_attn = torch.arange(             max_num_global_attn_i...

[View in documentation](modeling_longformer.py_docs.md)

### `is_local_index_global_attn_nonzero`

Occurrences: 18

Context: ...    is_index_global_attn_nonzero,                 is_local_index_global_attn_nonzero,                 is_local_index_no_global_attn_no...

[View in documentation](modeling_longformer.py_docs.md)

### `is_local_index_no_global_attn_nonzero`

Occurrences: 13

Context: ..._local_index_global_attn_nonzero,                 is_local_index_no_global_attn_nonzero,             ) = self._get_global_attn_indices(is...

[View in documentation](modeling_longformer.py_docs.md)

### `key_global`

Occurrences: 2

Context: ...(config.hidden_size, self.embed_dim)         self.key_global = nn.Linear(config.hidden_size, self.embed_dim)  ...

[View in documentation](modeling_longformer.py_docs.md)

### `key_vectors`

Occurrences: 10

Context: ...query_vectors = self.query(hidden_states)         key_vectors = self.key(hidden_states)         value_vectors =...

[View in documentation](modeling_longformer.py_docs.md)

### `key_vectors_only_global`

Occurrences: 3

Context: ...         # create only global key vectors         key_vectors_only_global = key_vectors.new_zeros(             batch_size, ...

[View in documentation](modeling_longformer.py_docs.md)

### `last_hidden_state`

Occurrences: 5

Context: ...every token         in the sequence.     """      last_hidden_state: torch.FloatTensor     hidden_states: Optional[tu...

[View in documentation](modeling_longformer.py_docs.md)

### `layer_id`

Occurrences: 11

Context: ...ention(nn.Module):     def __init__(self, config, layer_id):         super().__init__()         if config.hi...

[View in documentation](modeling_longformer.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...s and is_global_attn) else None          for idx, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_longformer.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_longformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_longformer.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...         outputs = self_attn_outputs[1:]          layer_output = apply_chunking_to_forward(             self.ff_...

[View in documentation](modeling_longformer.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_longformer.py_docs.md)

### `lm_head`

Occurrences: 7

Context: ...rainedModel):     _tied_weights_keys = {         "lm_head.decoder.weight": "longformer.embeddings.word_embe...

[View in documentation](modeling_longformer.py_docs.md)

### `local_attn_probs`

Occurrences: 2

Context: ...n_window_size * 2 + 1,         ], (             f"local_attn_probs should be of size ({batch_size}, {seq_len}, {self...

[View in documentation](modeling_longformer.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()              labels = labels...

[View in documentation](modeling_longformer.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.      Args:         x: torch.Tensor x:      Retu...

[View in documentation](modeling_longformer.py_docs.md)

### `mask_token_id`

Occurrences: 1

Context: ...    >>> masked_index = (input_ids[0] == tokenizer.mask_token_id).nonzero().item()         >>> probs = logits[0, m...

[View in documentation](modeling_longformer.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ...om_windowed_attention_mask.type_as(query_vectors).masked_fill(             remove_from_windowed_attention_mask,...

[View in documentation](modeling_longformer.py_docs.md)

### `masked_index`

Occurrences: 2

Context: ...>>> logits = model(input_ids).logits          >>> masked_index = (input_ids[0] == tokenizer.mask_token_id).nonze...

[View in documentation](modeling_longformer.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...n_scores = self.lm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_longformer.py_docs.md)

### `math`

Occurrences: 3

Context: ... License. """PyTorch Longformer model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_longformer.py_docs.md)

### `max_num_global_attn_indices`

Occurrences: 30

Context: ...ough out forward fn             (                 max_num_global_attn_indices,                 is_index_global_attn_nonzero,   ...

[View in documentation](modeling_longformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...ion_embeddings = nn.Embedding(             config.max_position_embeddings, config.hidden_size, padding_idx=self.padding_idx...

[View in documentation](modeling_longformer.py_docs.md)

### `modeling_bert`

Occurrences: 4

Context: ...tn_probs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class LongformerSelfOutput(nn.Modu...

[View in documentation](modeling_longformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...  from ...activations import ACT2FN, gelu from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_longformer.py_docs.md)

### `modeling_roberta`

Occurrences: 2

Context: ...utput   # Copied from transformers.models.roberta.modeling_roberta.RobertaLMHead with Roberta->Longformer class Long...

[View in documentation](modeling_longformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_longformer.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_longformer.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modeling_longformer.py_docs.md)

### `new_full`

Occurrences: 1

Context: ...                input_ids_padding = inputs_embeds.new_full(                     (batch_size, padding_len),  ...

[View in documentation](modeling_longformer.py_docs.md)

### `new_ones`

Occurrences: 2

Context: ...g_chunks_query_key_matmul(             float_mask.new_ones(size=float_mask.size()), float_mask, self.one_sid...

[View in documentation](modeling_longformer.py_docs.md)

### `new_zeros`

Occurrences: 4

Context: ...ention_scores = diagonal_chunked_attention_scores.new_zeros(             (batch_size * num_heads, chunks_coun...

[View in documentation](modeling_longformer.py_docs.md)

### `nonzero_global_attn_output`

Occurrences: 2

Context: ... get only non zero global attn output             nonzero_global_attn_output = global_attn_output[                 is_local_in...

[View in documentation](modeling_longformer.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0:             raise ValueError(              ...

[View in documentation](modeling_longformer.py_docs.md)

### `num_attn_heads`

Occurrences: 4

Context: ...put_attentions:                 # bzs x seq_len x num_attn_heads x (num_global_attn + attention_window_len + 1) =>...

[View in documentation](modeling_longformer.py_docs.md)

### `num_choices`

Occurrences: 12

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_choices)`):         *num_choices* is the second dimension...

[View in documentation](modeling_longformer.py_docs.md)

### `num_chunks`

Occurrences: 6

Context: ...72, 0.2629 ]         """         total_num_heads, num_chunks, window_overlap, hidden_dim = chunked_hidden_stat...

[View in documentation](modeling_longformer.py_docs.md)

### `num_global_attn`

Occurrences: 4

Context: ...              # bzs x seq_len x num_attn_heads x (num_global_attn + attention_window_len + 1) => bzs x num_attn_hea...

[View in documentation](modeling_longformer.py_docs.md)

### `num_global_attn_indices`

Occurrences: 3

Context: ...forward pass"""         # helper variable         num_global_attn_indices = is_index_global_attn.long().sum(dim=1)         ...

[View in documentation](modeling_longformer.py_docs.md)

### `num_heads`

Occurrences: 56

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length, x +         attention_window + ...

[View in documentation](modeling_longformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...erLayer(config, layer_id=i) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_longformer.py_docs.md)

### `num_labels`

Occurrences: 22

Context: ...:         Classification (or regression if config.num_labels==1) loss.     logits (`torch.FloatTensor` of shap...

[View in documentation](modeling_longformer.py_docs.md)

### `num_rows`

Occurrences: 1

Context: ...       0.2629,         ]         window_overlap = num_rows = 4         ```                       (pad & diag...

[View in documentation](modeling_longformer.py_docs.md)

### `one_sided_attn_window_size`

Occurrences: 7

Context: ...Given {attention_window}"         )          self.one_sided_attn_window_size = attention_window // 2          self.config = co...

[View in documentation](modeling_longformer.py_docs.md)

### `onnx_export`

Occurrences: 4

Context: ...hod     def _chunk(hidden_states, window_overlap, onnx_export: bool = False):         """convert into overlappi...

[View in documentation](modeling_longformer.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ....Dropout(config.hidden_dropout_prob)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_longformer.py_docs.md)

### `output_attentions`

Occurrences: 66

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_longformer.py_docs.md)

### `output_hidden_states`

Occurrences: 27

Context: ...g_len=0,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         i...

[View in documentation](modeling_longformer.py_docs.md)

### `overlapping_chunks`

Occurrences: 3

Context: ...        hidden_states.size(2),         ]          overlapping_chunks = torch.empty(chunk_size, device=hidden_states.de...

[View in documentation](modeling_longformer.py_docs.md)

### `pad_token_id`

Occurrences: 9

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embeddin...

[View in documentation](modeling_longformer.py_docs.md)

### `padded_value`

Occurrences: 4

Context: ...nce and another window overlap at the end         padded_value = nn.functional.pad(value, (0, 0, window_overlap,...

[View in documentation](modeling_longformer.py_docs.md)

### `padding_idx`

Occurrences: 11

Context: ...def create_position_ids_from_input_ids(input_ids, padding_idx):     """     Replace non-padding symbols with th...

[View in documentation](modeling_longformer.py_docs.md)

### `padding_len`

Occurrences: 16

Context: ...dden_states,         attention_mask=None,         padding_len=0,         output_attentions=False,         outpu...

[View in documentation](modeling_longformer.py_docs.md)

### `pooled_output`

Occurrences: 12

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_longformer.py_docs.md)

### `pooler_output`

Occurrences: 4

Context: ...ModelOutputWithPooling(ModelOutput):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_longformer.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...lf.padding_idx = config.pad_token_id         self.position_embeddings = nn.Embedding(             config.max_position_e...

[View in documentation](modeling_longformer.py_docs.md)

### `position_id`

Occurrences: 1

Context: ...ition_ids is not None:                 # pad with position_id = pad_token_id as in modeling_roberta.RobertaEmbe...

[View in documentation](modeling_longformer.py_docs.md)

### `position_ids`

Occurrences: 37

Context: ...orward(self, input_ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):         if position_id...

[View in documentation](modeling_longformer.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_longformer.py_docs.md)

### `prediction_scores`

Occurrences: 5

Context: ...   )         sequence_output = outputs[0]         prediction_scores = self.lm_head(sequence_output)          masked_l...

[View in documentation](modeling_longformer.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...els.to(logits.device)              if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_longformer.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_longformer.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_longformer.py_docs.md)

### `query_global`

Occurrences: 2

Context: ...ers for tokens with global attention         self.query_global = nn.Linear(config.hidden_size, self.embed_dim)  ...

[View in documentation](modeling_longformer.py_docs.md)

### `query_vectors`

Occurrences: 11

Context: ...se(0, 1)          # project hidden states         query_vectors = self.query(hidden_states)         key_vectors =...

[View in documentation](modeling_longformer.py_docs.md)

### `question_end_index`

Occurrences: 5

Context: ...     True` else after `sep_token_id`.     """     question_end_index = _get_question_end_index(input_ids, sep_token_id...

[View in documentation](modeling_longformer.py_docs.md)

### `remove_from_windowed_attention_mask`

Occurrences: 3

Context: ...      # values to pad for attention probs         remove_from_windowed_attention_mask = (attention_mask != 0)[:, :, None, None]        ...

[View in documentation](modeling_longformer.py_docs.md)

### `reshaped_logits`

Occurrences: 5

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_longformer.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         is_index_masked = attention_...

[View in documentation](modeling_longformer.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...   ... )         >>> input_ids = tokenizer([TXT], return_tensors="pt")["input_ids"]         >>> logits = model(inp...

[View in documentation](modeling_longformer.py_docs.md)

### `rounding_mode`

Occurrences: 5

Context: ....div(hidden_states.size(1), (window_overlap * 2), rounding_mode="trunc"),                 window_overlap * 2,    ...

[View in documentation](modeling_longformer.py_docs.md)

### `selected_attn_probs`

Occurrences: 1

Context: ...        # attn = torch.einsum('blhs,bshd->blhd', (selected_attn_probs, selected_v))         # compute attn output only ...

[View in documentation](modeling_longformer.py_docs.md)

### `selected_v`

Occurrences: 1

Context: ...h.einsum('blhs,bshd->blhd', (selected_attn_probs, selected_v))         # compute attn output only global      ...

[View in documentation](modeling_longformer.py_docs.md)

### `self_attn_outputs`

Occurrences: 3

Context: ...,         output_attentions=False,     ):         self_attn_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_longformer.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...,         output_attentions=False,     ):         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_longformer.py_docs.md)

### `sep_token_id`

Occurrences: 11

Context: ...] = None   def _get_question_end_index(input_ids, sep_token_id):     """     Computes the index of the first occ...

[View in documentation](modeling_longformer.py_docs.md)

### `sep_token_indices`

Occurrences: 4

Context: ... first occurrence of `sep_token_id`.     """      sep_token_indices = (input_ids == sep_token_id).nonzero()     batch...

[View in documentation](modeling_longformer.py_docs.md)

### `seq_len`

Occurrences: 40

Context: ...alue_vectors = self.value(hidden_states)          seq_len, batch_size, embed_dim = hidden_states.size()    ...

[View in documentation](modeling_longformer.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1      def forward(         self,         hidde...

[View in documentation](modeling_longformer.py_docs.md)

### `sequence_length`

Occurrences: 30

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length, x +         attention_window + 1)`, where `x` is...

[View in documentation](modeling_longformer.py_docs.md)

### `sequence_output`

Occurrences: 15

Context: ...attention_mask=global_attention_mask)         >>> sequence_output = outputs.last_hidden_state         >>> pooled_ou...

[View in documentation](modeling_longformer.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_longformer.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...lf):         return self.lm_head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decod...

[View in documentation](modeling_longformer.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_longformer.py_docs.md)

### `start_logits`

Occurrences: 12

Context: ...     loss: Optional[torch.FloatTensor] = None     start_logits: Optional[torch.FloatTensor] = None     end_logit...

[View in documentation](modeling_longformer.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_longformer.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_longformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...erConfig     base_model_prefix = "longformer"     supports_gradient_checkpointing = True     _no_split_modules = ["LongformerSelfAt...

[View in documentation](modeling_longformer.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_longformer.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_longformer.py_docs.md)

### `token_type_id`

Occurrences: 1

Context: ..._type_ids, (0, padding_len), value=0)  # pad with token_type_id = 0          return padding_len, input_ids, atten...

[View in documentation](modeling_longformer.py_docs.md)

### `token_type_ids`

Occurrences: 34

Context: ...         )      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):    ...

[View in documentation](modeling_longformer.py_docs.md)

### `torch`

Occurrences: 212

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_longformer.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_longformer.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_longformer.py_docs.md)

### `total_num_heads`

Occurrences: 6

Context: ...14, -1.1600, 0.5372, 0.2629 ]         """         total_num_heads, num_chunks, window_overlap, hidden_dim = chunked...

[View in documentation](modeling_longformer.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...al_attn_output, global_attn_probs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class Lo...

[View in documentation](modeling_longformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utputs[1:]         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class LongformerIntermediate(nn.Module):     def ...

[View in documentation](modeling_longformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput class LongformerOutput(nn.Module):     def __init...

[View in documentation](modeling_longformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...=all_global_attentions,         )   # Copied from transformers.models.bert.modeling_bert.BertPooler class LongformerPooler(nn.Module):     def __init...

[View in documentation](modeling_longformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...al_attn_output, global_attn_probs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class LongformerSelfOutput(nn.Module):     def __...

[View in documentation](modeling_longformer.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaLMHead`

Occurrences: 1

Context: ...put)         return pooled_output   # Copied from transformers.models.roberta.modeling_roberta.RobertaLMHead with Roberta->Longformer class LongformerLMHead(n...

[View in documentation](modeling_longformer.py_docs.md)

### `type_as`

Occurrences: 4

Context: ...  incremental_indices = torch.cumsum(mask, dim=1).type_as(mask) * mask     return incremental_indices.long(...

[View in documentation](modeling_longformer.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_longformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_longformer.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_longformer.py_docs.md)

### `value_global`

Occurrences: 2

Context: ...(config.hidden_size, self.embed_dim)         self.value_global = nn.Linear(config.hidden_size, self.embed_dim)  ...

[View in documentation](modeling_longformer.py_docs.md)

### `value_vectors`

Occurrences: 10

Context: ...    key_vectors = self.key(hidden_states)         value_vectors = self.value(hidden_states)          seq_len, bat...

[View in documentation](modeling_longformer.py_docs.md)

### `value_vectors_only_global`

Occurrences: 3

Context: ...      # get value vectors for global only         value_vectors_only_global = value_vectors.new_zeros(             batch_size...

[View in documentation](modeling_longformer.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_longformer.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_longformer.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...ll         if padding_len > 0:             logger.warning_once(                 f"Input ids are automatically pa...

[View in documentation](modeling_longformer.py_docs.md)

### `window_overlap`

Occurrences: 66

Context: ...    0.5372,             0.2629,         ]         window_overlap = num_rows = 4         ```                       ...

[View in documentation](modeling_longformer.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_longformer.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...en...")             global_attention_mask = torch.zeros_like(input_ids)             # global attention on cls ...

[View in documentation](modeling_longformer.py_docs.md)

