# Keywords: modeling_canine.py

**File**: `src/transformers/models/canine/modeling_canine.py`
**Keywords extracted**: 267

---

## Keyword Index

### `ACT2FN`

Occurrences: 5

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_canine.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_canine.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_canine.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     ModelOutput,     MultipleChoiceModelOutput, ...

[View in documentation](modeling_canine.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 1

Context: ... of [`CanineModel`]. Based on [`~modeling_outputs.BaseModelOutputWithPooling`], but with slightly     different `hidden_states...

[View in documentation](modeling_canine.py_docs.md)

### `CanineAttention`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class CanineAttention(nn.Module):     """     Additional arguments rela...

[View in documentation](modeling_canine.py_docs.md)

### `CanineConfig`

Occurrences: 2

Context: ...string, logging from .configuration_canine import CanineConfig   logger = logging.get_logger(__name__)   # Suppo...

[View in documentation](modeling_canine.py_docs.md)

### `CanineEmbeddings`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class CanineEmbeddings(nn.Module):     """Construct the character, posit...

[View in documentation](modeling_canine.py_docs.md)

### `CanineEncoder`

Occurrences: 4

Context: ...ntion_output)         return layer_output   class CanineEncoder(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_canine.py_docs.md)

### `CanineForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class CanineForMultipleChoice(CaninePreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_canine.py_docs.md)

### `CanineForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class CanineForQuestionAnswering(CaninePreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_canine.py_docs.md)

### `CanineForSequenceClassification`

Occurrences: 2

Context: ...     output) e.g. for GLUE tasks.     """ ) class CanineForSequenceClassification(CaninePreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_canine.py_docs.md)

### `CanineForTokenClassification`

Occurrences: 4

Context: ...uts.attentions,         )   @auto_docstring class CanineForTokenClassification(CaninePreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_canine.py_docs.md)

### `CanineIntermediate`

Occurrences: 2

Context: ... if we output them         return outputs   class CanineIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_canine.py_docs.md)

### `CanineLMPredictionHead`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class CanineLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_canine.py_docs.md)

### `CanineLayer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class CanineLayer(GradientCheckpointingLayer):     def __init__(   ...

[View in documentation](modeling_canine.py_docs.md)

### `CanineModel`

Occurrences: 8

Context: ...string(     custom_intro="""     Output type of [`CanineModel`]. Based on [`~modeling_outputs.BaseModelOutputWi...

[View in documentation](modeling_canine.py_docs.md)

### `CanineModelOutputWithPooling`

Occurrences: 3

Context: ...shallow     Transformer encoders.     """ ) class CanineModelOutputWithPooling(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_canine.py_docs.md)

### `CanineOnlyMLMHead`

Occurrences: 1

Context: ...dden_states)         return hidden_states   class CanineOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_canine.py_docs.md)

### `CanineOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class CanineOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_canine.py_docs.md)

### `CaninePooler`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class CaninePooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_canine.py_docs.md)

### `CaninePreTrainedModel`

Occurrences: 7

Context: ... return prediction_scores   @auto_docstring class CaninePreTrainedModel(PreTrainedModel):     config: CanineConfig     ba...

[View in documentation](modeling_canine.py_docs.md)

### `CaninePredictionHeadTransform`

Occurrences: 2

Context: ...oled_output)         return pooled_output   class CaninePredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_canine.py_docs.md)

### `CanineSelfAttention`

Occurrences: 2

Context: ... final_char_seq          return query_seq   class CanineSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_canine.py_docs.md)

### `CanineSelfOutput`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class CanineSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_canine.py_docs.md)

### `CharactersToMolecules`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class CharactersToMolecules(nn.Module):     """Convert character sequence to ...

[View in documentation](modeling_canine.py_docs.md)

### `ConvProjection`

Occurrences: 2

Context: ....LayerNorm(result)          return result   class ConvProjection(nn.Module):     """     Project representations f...

[View in documentation](modeling_canine.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 5

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modeling_canine.py_docs.md)

### `FloatTensor`

Occurrences: 49

Context: ...elOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_s...

[View in documentation](modeling_canine.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_canine.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2021 Google AI The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_canine.py_docs.md)

### `LayerNorm`

Occurrences: 18

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_canine.py_docs.md)

### `LongTensor`

Occurrences: 29

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_canine.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     ModelOutput,     MultipleChoiceModelOutput,     QuestionAnswe...

[View in documentation](modeling_canine.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList(             [                 CanineLayer(      ...

[View in documentation](modeling_canine.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...mport (     BaseModelOutput,     ModelOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_canine.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...     # TODO add support for MLM             raise NotImplementedError("CanineForMaskedLM is currently not supported")  ...

[View in documentation](modeling_canine.py_docs.md)

### `Optional`

Occurrences: 68

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_canine.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_canine.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_canine.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch CANINE model."""  import copy import math from da...

[View in documentation](modeling_canine.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...  ModelOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_canine.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_canine.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_canine.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...  if num_hashes > len(_PRIMES):             raise ValueError(f"`num_hashes` must be <= {len(_PRIMES)}")       ...

[View in documentation](modeling_canine.py_docs.md)

### `__init__`

Occurrences: 38

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_canine.py_docs.md)

### `_create_3d_attention_mask_from_input_mask`

Occurrences: 2

Context: ...inal processing         self.post_init()      def _create_3d_attention_mask_from_input_mask(self, from_tensor, to_mask):         """         ...

[View in documentation](modeling_canine.py_docs.md)

### `_downsample_attention_mask`

Occurrences: 2

Context: ...cast_ones * to_mask          return mask      def _downsample_attention_mask(self, char_attention_mask: torch.Tensor, downsamp...

[View in documentation](modeling_canine.py_docs.md)

### `_embed_hash_buckets`

Occurrences: 2

Context: ...nd(hashed)         return result_tensors      def _embed_hash_buckets(self, input_ids, embedding_size: int, num_hashes:...

[View in documentation](modeling_canine.py_docs.md)

### `_hash_bucket_tensors`

Occurrences: 2

Context: ...and((1, -1)), persistent=False         )      def _hash_bucket_tensors(self, input_ids, num_hashes: int, num_buckets: in...

[View in documentation](modeling_canine.py_docs.md)

### `_repeat_molecules`

Occurrences: 2

Context: ...          return molecule_attention_mask      def _repeat_molecules(self, molecules: torch.Tensor, char_seq_length: i...

[View in documentation](modeling_canine.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...ePreTrainedModel):     def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_canine.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...ngFace is a company based in Paris and New York", add_special_tokens=False, return_tensors="pt"         ... )         ...

[View in documentation](modeling_canine.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_canine.py_docs.md)

### `all_hidden_states`

Occurrences: 12

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_canine.py_docs.md)

### `all_self_attentions`

Occurrences: 10

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_canine.py_docs.md)

### `almost_char_seq_len`

Occurrences: 1

Context: ...ules[:, 1:, :]         # `repeated`: [batch_size, almost_char_seq_len, molecule_hidden_size]         repeated = torch.r...

[View in documentation](modeling_canine.py_docs.md)

### `always_attend_to_first_position`

Occurrences: 10

Context: ... -- Whether to apply local attention.         - **always_attend_to_first_position** (`bool`, *optional*, defaults to `False`) -- Sh...

[View in documentation](modeling_canine.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import auto_docstring, logging from...

[View in documentation](modeling_canine.py_docs.md)

### `attend_from_chunk_stride`

Occurrences: 12

Context: ...th of each block-wise chunk in `from_tensor`. - **attend_from_chunk_stride** (`int`, *optional*, defaults to         128) --...

[View in documentation](modeling_canine.py_docs.md)

### `attend_from_chunk_width`

Occurrences: 12

Context: ...l         positions within the *from_tensor*? - **attend_from_chunk_width** (`int`, *optional*, defaults to 128) -- The    ...

[View in documentation](modeling_canine.py_docs.md)

### `attend_to_chunk_stride`

Occurrences: 12

Context: ...each block-wise chunk in         *to_tensor*. - **attend_to_chunk_stride** (`int`, *optional*, defaults to 128) -- The num...

[View in documentation](modeling_canine.py_docs.md)

### `attend_to_chunk_width`

Occurrences: 12

Context: ...g to the next block in `from_tensor`. -         **attend_to_chunk_width** (`int`, *optional*, defaults to 128) -- The wid...

[View in documentation](modeling_canine.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_canine.py_docs.md)

### `attention_mask`

Occurrences: 45

Context: ....Tensor,         to_tensor: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_canine.py_docs.md)

### `attention_mask_chunk`

Occurrences: 5

Context: ...[batch_size, from_seq, to_seq]                 # `attention_mask_chunk`: <float>[batch_size, from_seq_chunk, to_seq_chun...

[View in documentation](modeling_canine.py_docs.md)

### `attention_output`

Occurrences: 10

Context: ...s, attention_mask, output_attentions)             attention_output = self_outputs[0]         else:             from_...

[View in documentation](modeling_canine.py_docs.md)

### `attention_output_chunks`

Occurrences: 3

Context: ... each pair of windows and concatenate             attention_output_chunks = []             attention_probs_chunks = []     ...

[View in documentation](modeling_canine.py_docs.md)

### `attention_outputs_chunk`

Occurrences: 3

Context: ...sition, to_tensor_chunk], dim=1)                  attention_outputs_chunk = self.self(                     from_tensor_chun...

[View in documentation](modeling_canine.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_canine.py_docs.md)

### `attention_probs_chunks`

Occurrences: 3

Context: ...         attention_output_chunks = []             attention_probs_chunks = []             for (from_start, from_end), (to_...

[View in documentation](modeling_canine.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         from_ten...

[View in documentation](modeling_canine.py_docs.md)

### `attention_scores`

Occurrences: 7

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_canine.py_docs.md)

### `auto_docstring`

Occurrences: 13

Context: ...rt apply_chunking_to_forward from ...utils import auto_docstring, logging from .configuration_canine import Canine...

[View in documentation](modeling_canine.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: CanineConfig     base_model_prefix = "canine"     supports_gradient_checkpointing = ...

[View in documentation](modeling_canine.py_docs.md)

### `batch_size`

Occurrences: 43

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequenc...

[View in documentation](modeling_canine.py_docs.md)

### `big_transfer`

Occurrences: 1

Context: ...    # based on https://github.com/google-research/big_transfer/blob/49afe42338b62af9fbe18f0258197a33ee578a6b/bit...

[View in documentation](modeling_canine.py_docs.md)

### `broadcast_ones`

Occurrences: 2

Context: ...tokens so we create a tensor of all ones.         broadcast_ones = torch.ones(size=(batch_size, from_seq_length, 1...

[View in documentation](modeling_canine.py_docs.md)

### `char_attention_mask`

Occurrences: 6

Context: ...rn mask      def _downsample_attention_mask(self, char_attention_mask: torch.Tensor, downsampling_rate: int):         "...

[View in documentation](modeling_canine.py_docs.md)

### `char_dim`

Occurrences: 3

Context: ...ut_char_embeddings`: shape (batch_size, char_seq, char_dim)         input_char_embeddings = self.char_embedd...

[View in documentation](modeling_canine.py_docs.md)

### `char_embeddings`

Occurrences: 2

Context: ...hallow_config.num_hidden_layers = 1          self.char_embeddings = CanineEmbeddings(config)         # shallow/low-...

[View in documentation](modeling_canine.py_docs.md)

### `char_encoding`

Occurrences: 6

Context: ...eps=config.layer_norm_eps)      def forward(self, char_encoding: torch.Tensor) -> torch.Tensor:         # `cls_en...

[View in documentation](modeling_canine.py_docs.md)

### `char_hidden_final`

Occurrences: 3

Context: ...s has shape [batch, mol_seq, molecule_hidden_size+char_hidden_final]         # we transpose it to be [batch, molecule...

[View in documentation](modeling_canine.py_docs.md)

### `char_position_embeddings`

Occurrences: 2

Context: ...hash_buckets, shard_embedding_size))         self.char_position_embeddings = nn.Embedding(config.num_hash_buckets, config.hi...

[View in documentation](modeling_canine.py_docs.md)

### `char_seq`

Occurrences: 3

Context: ...:1, :]          # char_encoding has shape [batch, char_seq, hidden_size]         # We transpose it to be [ba...

[View in documentation](modeling_canine.py_docs.md)

### `char_seq_len`

Occurrences: 9

Context: ...d_end), 0)         # `result`: shape (batch_size, char_seq_len, hidden_size)         result = self.conv(pad(inpu...

[View in documentation](modeling_canine.py_docs.md)

### `char_seq_length`

Occurrences: 4

Context: ... _repeat_molecules(self, molecules: torch.Tensor, char_seq_length: int) -> torch.Tensor:         """Repeats molecul...

[View in documentation](modeling_canine.py_docs.md)

### `chars_to_molecules`

Occurrences: 2

Context: ....local_transformer_stride,         )         self.chars_to_molecules = CharactersToMolecules(config)         # deep tr...

[View in documentation](modeling_canine.py_docs.md)

### `chunk_end`

Occurrences: 4

Context: ..., self.attend_from_chunk_stride):                 chunk_end = min(from_seq_length, chunk_start + self.attend_...

[View in documentation](modeling_canine.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...e,     ):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_canine.py_docs.md)

### `chunk_start`

Occurrences: 6

Context: ...e:                 from_start = 0             for chunk_start in range(from_start, from_seq_length, self.attend...

[View in documentation](modeling_canine.py_docs.md)

### `cls_attention_mask`

Occurrences: 2

Context: ...ays_attend_to_first_position:                     cls_attention_mask = attention_mask[:, from_start:from_end, 0:1]    ...

[View in documentation](modeling_canine.py_docs.md)

### `cls_encoding`

Occurrences: 3

Context: ...coding: torch.Tensor) -> torch.Tensor:         # `cls_encoding`: [batch, 1, hidden_size]         cls_encoding = ...

[View in documentation](modeling_canine.py_docs.md)

### `cls_position`

Occurrences: 2

Context: ...ttention_mask_chunk], dim=2)                      cls_position = to_tensor[:, 0:1, :]                     to_ten...

[View in documentation](modeling_canine.py_docs.md)

### `configuration_canine`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_canine import CanineConfig   logger = logging.get_logger...

[View in documentation](modeling_canine.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_canine.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_canine.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ... 193, 211, 223]   @dataclass @auto_docstring(     custom_intro="""     Output type of [`CanineModel`]. Based on ...

[View in documentation](modeling_canine.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...  import copy import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_canine.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ch CANINE model."""  import copy import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_canine.py_docs.md)

### `deep_encoder_hidden_states`

Occurrences: 2

Context: ...ate          if output_hidden_states:             deep_encoder_hidden_states = encoder_outputs.hidden_states if return_dict el...

[View in documentation](modeling_canine.py_docs.md)

### `deep_encoder_self_attentions`

Occurrences: 2

Context: ...     )          if output_attentions:             deep_encoder_self_attentions = encoder_outputs.attentions if return_dict else ...

[View in documentation](modeling_canine.py_docs.md)

### `downsampled_truncated`

Occurrences: 2

Context: ... TPUs         # (i.e. a multiple of 128).         downsampled_truncated = downsampled[:, 0:-1, :]          # We also keep...

[View in documentation](modeling_canine.py_docs.md)

### `downsampling_rate`

Occurrences: 14

Context: ...d `(batch_size, sequence_length //         config.downsampling_rate, hidden_size)`. Hidden-states of the model at the...

[View in documentation](modeling_canine.py_docs.md)

### `embedding_shards`

Occurrences: 3

Context: ...shes=num_hashes, num_buckets=num_buckets)         embedding_shards = []         for i, hash_bucket_ids in enumerate(...

[View in documentation](modeling_canine.py_docs.md)

### `embedding_size`

Occurrences: 5

Context: ...ors      def _embed_hash_buckets(self, input_ids, embedding_size: int, num_hashes: int, num_buckets: int):        ...

[View in documentation](modeling_canine.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ... shape (batch_size, mol_seq_len, mol_dim)         encoder_outputs = self.encoder(             init_molecule_encodin...

[View in documentation](modeling_canine.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_canine.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_canine.py_docs.md)

### `end_positions`

Occurrences: 7

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_canine.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_canine.py_docs.md)

### `extended_molecule_attention_mask`

Occurrences: 2

Context: ...e=self.config.downsampling_rate         )         extended_molecule_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_canine.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_canine.py_docs.md)

### `final_char_encoder`

Occurrences: 2

Context: ...er to get a final character encoding         self.final_char_encoder = CanineEncoder(shallow_config)          self.poo...

[View in documentation](modeling_canine.py_docs.md)

### `final_char_seq`

Occurrences: 2

Context: ...lt)         result = self.dropout(result)         final_char_seq = result          if final_seq_char_positions is ...

[View in documentation](modeling_canine.py_docs.md)

### `final_chars_encoder_outputs`

Occurrences: 4

Context: ... (batch_size, char_seq_len, hidden_size])         final_chars_encoder_outputs = self.final_char_encoder(             sequence_o...

[View in documentation](modeling_canine.py_docs.md)

### `final_seq_char_positions`

Occurrences: 2

Context: ...      self,         inputs: torch.Tensor,         final_seq_char_positions: Optional[torch.Tensor] = None,     ) -> torch.Te...

[View in documentation](modeling_canine.py_docs.md)

### `first_position_attends_to_all`

Occurrences: 11

Context: ...or`'s first position (e.g. a [CLS] position)? - **first_position_attends_to_all** (`bool`,         *optional*, defaults to `False...

[View in documentation](modeling_canine.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_canine.py_docs.md)

### `forward`

Occurrences: 20

Context: ...turn torch.cat(embedding_shards, dim=-1)      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_canine.py_docs.md)

### `from`

Occurrences: 24

Context: ...PyTorch CANINE model."""  import copy import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_canine.py_docs.md)

### `from_chunks`

Occurrences: 8

Context: ...end *from* and then concatenate them.             from_chunks = []             if self.first_position_attends_t...

[View in documentation](modeling_canine.py_docs.md)

### `from_end`

Occurrences: 4

Context: ...on_probs_chunks = []             for (from_start, from_end), (to_start, to_end) in zip(from_chunks, to_chunk...

[View in documentation](modeling_canine.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("google/canine-s")         >>> model = CanineForT...

[View in documentation](modeling_canine.py_docs.md)

### `from_seq`

Occurrences: 1

Context: ...          # `attention_mask`: <float>[batch_size, from_seq, to_seq]                 # `attention_mask_chunk`...

[View in documentation](modeling_canine.py_docs.md)

### `from_seq_chunk`

Occurrences: 1

Context: ...    # `attention_mask_chunk`: <float>[batch_size, from_seq_chunk, to_seq_chunk]                 attention_mask_chu...

[View in documentation](modeling_canine.py_docs.md)

### `from_seq_length`

Occurrences: 8

Context: ...utput = self_outputs[0]         else:             from_seq_length = to_seq_length = hidden_states.shape[1]         ...

[View in documentation](modeling_canine.py_docs.md)

### `from_start`

Occurrences: 7

Context: ...ers in the *from* sequence only).                 from_start = 1             else:                 from_start ...

[View in documentation](modeling_canine.py_docs.md)

### `from_tensor`

Occurrences: 14

Context: ...out_prob)      def forward(         self,         from_tensor: torch.Tensor,         to_tensor: torch.Tensor,  ...

[View in documentation](modeling_canine.py_docs.md)

### `from_tensor_chunk`

Occurrences: 2

Context: ...) in zip(from_chunks, to_chunks):                 from_tensor_chunk = from_tensor[:, from_start:from_end, :]         ...

[View in documentation](modeling_canine.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 2

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)         molecule_att...

[View in documentation](modeling_canine.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_canine import CanineConfig   logger = logging.get_logger(__name__)   # Support up to 16 hash functions. _P...

[View in documentation](modeling_canine.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...dden_layers)             ]         )         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_canine.py_docs.md)

### `hash_bucket_ids`

Occurrences: 2

Context: ...ets)         embedding_shards = []         for i, hash_bucket_ids in enumerate(hash_bucket_tensors):             na...

[View in documentation](modeling_canine.py_docs.md)

### `hash_bucket_tensors`

Occurrences: 2

Context: ...e}) % `num_hashes` ({num_hashes}) == 0")          hash_bucket_tensors = self._hash_bucket_tensors(input_ids, num_hashes...

[View in documentation](modeling_canine.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...        )         self.activation = ACT2FN[config.hidden_act]          self.LayerNorm = nn.LayerNorm(config.hi...

[View in documentation](modeling_canine.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 7

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_canine.py_docs.md)

### `hidden_size`

Occurrences: 47

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-states at the outp...

[View in documentation](modeling_canine.py_docs.md)

### `hidden_states`

Occurrences: 69

Context: ...utWithPooling`], but with slightly     different `hidden_states` and `attentions`, as these also include the hidd...

[View in documentation](modeling_canine.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_canine.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_canine.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...t__()          self.conv = nn.Conv1d(             in_channels=config.hidden_size,             out_channels=conf...

[View in documentation](modeling_canine.py_docs.md)

### `init_chars_encoder_outputs`

Occurrences: 4

Context: ...e inputs_embeds, attention_mask         )         init_chars_encoder_outputs = self.initial_char_encoder(             input_ch...

[View in documentation](modeling_canine.py_docs.md)

### `init_molecule_encoding`

Occurrences: 2

Context: ...ure space; intuitively, this makes sense.         init_molecule_encoding = self.chars_to_molecules(input_char_encoding)   ...

[View in documentation](modeling_canine.py_docs.md)

### `initial_char_encoder`

Occurrences: 2

Context: ... to get a initial character encoding         self.initial_char_encoder = CanineEncoder(             shallow_config,     ...

[View in documentation](modeling_canine.py_docs.md)

### `input_char_embeddings`

Occurrences: 3

Context: ...e_attention_mask.shape[-1])         )          # `input_char_embeddings`: shape (batch_size, char_seq, char_dim)         ...

[View in documentation](modeling_canine.py_docs.md)

### `input_char_encoding`

Occurrences: 4

Context: ...ttention mask for the local attention.         # `input_char_encoding`: shape (batch_size, char_seq_len, char_dim)     ...

[View in documentation](modeling_canine.py_docs.md)

### `input_ids`

Occurrences: 40

Context: ...lse         )      def _hash_bucket_tensors(self, input_ids, num_hashes: int, num_buckets: int):         """ ...

[View in documentation](modeling_canine.py_docs.md)

### `input_shape`

Occurrences: 10

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_canine.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   self, hidden_states: tuple[torch.FloatTensor], input_tensor: torch.FloatTensor     ) -> tuple[torch.FloatTens...

[View in documentation](modeling_canine.py_docs.md)

### `inputs_embeds`

Occurrences: 34

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_canine.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_canine.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_canine.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_canine.py_docs.md)

### `kernel_size`

Occurrences: 3

Context: ...     out_channels=config.hidden_size,             kernel_size=config.downsampling_rate,             stride=conf...

[View in documentation](modeling_canine.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...er's padding tokens are not attended to.          key_layer = (             self.key(to_tensor)             ....

[View in documentation](modeling_canine.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...ModelOutputWithPooling(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_canine.py_docs.md)

### `last_molecule`

Occurrences: 2

Context: ...ting the last molecule a few extra times.         last_molecule = molecules[:, -1:, :]         remainder_length =...

[View in documentation](modeling_canine.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_canine.py_docs.md)

### `layer_norm_eps`

Occurrences: 6

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_canine.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_canine.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, attention_mask, out...

[View in documentation](modeling_canine.py_docs.md)

### `local_transformer_stride`

Occurrences: 4

Context: ...False,             attend_from_chunk_width=config.local_transformer_stride,             attend_from_chunk_stride=config.loca...

[View in documentation](modeling_canine.py_docs.md)

### `loss_fct`

Occurrences: 14

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_canine.py_docs.md)

### `math`

Occurrences: 2

Context: .... """PyTorch CANINE model."""  import copy import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_canine.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...(             "position_ids", torch.arange(config.max_position_embeddings).expand((1, -1)), persistent=False         )     ...

[View in documentation](modeling_canine.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...SELoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_canine.py_docs.md)

### `modeling_outputs`

Occurrences: 2

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     ModelOutput,   ...

[View in documentation](modeling_canine.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_canine.py_docs.md)

### `mol_dim`

Occurrences: 1

Context: ...sequence_output`: shape (batch_size, mol_seq_len, mol_dim)         encoder_outputs = self.encoder(         ...

[View in documentation](modeling_canine.py_docs.md)

### `mol_hidden_size`

Occurrences: 1

Context: ...ated_molecules`: shape (batch_size, char_seq_len, mol_hidden_size)         repeated_molecules = self._repeat_molecu...

[View in documentation](modeling_canine.py_docs.md)

### `mol_seq`

Occurrences: 2

Context: ... torch.Tensor:         # inputs has shape [batch, mol_seq, molecule_hidden_size+char_hidden_final]         ...

[View in documentation](modeling_canine.py_docs.md)

### `mol_seq_len`

Occurrences: 3

Context: ...get pooled_molecule_mask of shape (batch_size, 1, mol_seq_len)         pooled_molecule_mask = torch.nn.MaxPool1...

[View in documentation](modeling_canine.py_docs.md)

### `molecule_attention_mask`

Occurrences: 5

Context: ...tensor of shape (batch_size, mol_seq_len)         molecule_attention_mask = torch.squeeze(pooled_molecule_mask, dim=-1)    ...

[View in documentation](modeling_canine.py_docs.md)

### `molecule_dim`

Occurrences: 3

Context: ... stack.         # `result`: [batch, molecule_seq, molecule_dim]         result = torch.cat([cls_encoding, downsa...

[View in documentation](modeling_canine.py_docs.md)

### `molecule_hidden_size`

Occurrences: 5

Context: ...nsor:         # inputs has shape [batch, mol_seq, molecule_hidden_size+char_hidden_final]         # we transpose it to b...

[View in documentation](modeling_canine.py_docs.md)

### `molecule_seq`

Occurrences: 2

Context: ... the deep BERT stack.         # `result`: [batch, molecule_seq, molecule_dim]         result = torch.cat([cls_en...

[View in documentation](modeling_canine.py_docs.md)

### `molecule_sequence_output`

Occurrences: 4

Context: ...encoding)          # Deep BERT encoder         # `molecule_sequence_output`: shape (batch_size, mol_seq_len, mol_dim)       ...

[View in documentation](modeling_canine.py_docs.md)

### `molecules_without_extra_cls`

Occurrences: 2

Context: ...    rate = self.config.downsampling_rate          molecules_without_extra_cls = molecules[:, 1:, :]         # `repeated`: [batc...

[View in documentation](modeling_canine.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_canine.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_canine.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ensors="pt"         ... )          >>> with torch.no_grad():         ...     logits = model(**inputs).logit...

[View in documentation](modeling_canine.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_canine.py_docs.md)

### `num_buckets`

Occurrences: 6

Context: ..._bucket_tensors(self, input_ids, num_hashes: int, num_buckets: int):         """         Converts ids to hash b...

[View in documentation](modeling_canine.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_canine.py_docs.md)

### `num_hash_buckets`

Occurrences: 3

Context: ...          setattr(self, name, nn.Embedding(config.num_hash_buckets, shard_embedding_size))         self.char_positio...

[View in documentation](modeling_canine.py_docs.md)

### `num_hash_functions`

Occurrences: 3

Context: ...ard_embedding_size = config.hidden_size // config.num_hash_functions         for i in range(config.num_hash_functions)...

[View in documentation](modeling_canine.py_docs.md)

### `num_hashes`

Occurrences: 11

Context: ... )      def _hash_bucket_tensors(self, input_ids, num_hashes: int, num_buckets: int):         """         Conv...

[View in documentation](modeling_canine.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...ansformer encoders of shape `(batch_size,         num_heads, sequence_length, sequence_length)` and `(batch_s...

[View in documentation](modeling_canine.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...          )                 for _ in range(config.num_hidden_layers)             ]         )         self.gradient_ch...

[View in documentation](modeling_canine.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels          self.canine = Canine...

[View in documentation](modeling_canine.py_docs.md)

### `out_channels`

Occurrences: 2

Context: ...      in_channels=config.hidden_size,             out_channels=config.hidden_size,             kernel_size=confi...

[View in documentation](modeling_canine.py_docs.md)

### `output_attentions`

Occurrences: 40

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_canine.py_docs.md)

### `output_hidden_states`

Occurrences: 31

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_canine.py_docs.md)

### `pad_beg`

Occurrences: 3

Context: ... = self.config.upsampling_kernel_size - 1         pad_beg = pad_total // 2         pad_end = pad_total - pa...

[View in documentation](modeling_canine.py_docs.md)

### `pad_end`

Occurrences: 2

Context: ...size - 1         pad_beg = pad_total // 2         pad_end = pad_total - pad_beg          pad = nn.ConstantP...

[View in documentation](modeling_canine.py_docs.md)

### `pad_total`

Occurrences: 3

Context: ...8197a33ee578a6b/bit_tf2/models.py#L36-L38         pad_total = self.config.upsampling_kernel_size - 1         ...

[View in documentation](modeling_canine.py_docs.md)

### `poolable_char_mask`

Occurrences: 2

Context: ... char_seq_len = char_attention_mask.shape         poolable_char_mask = torch.reshape(char_attention_mask, (batch_size,...

[View in documentation](modeling_canine.py_docs.md)

### `pooled_molecule_mask`

Occurrences: 3

Context: ...seq_len))          # next, apply MaxPool1d to get pooled_molecule_mask of shape (batch_size, 1, mol_seq_len)         poo...

[View in documentation](modeling_canine.py_docs.md)

### `pooled_output`

Occurrences: 15

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_canine.py_docs.md)

### `pooler_output`

Occurrences: 3

Context: ...e final         shallow Transformer encoder).     pooler_output (`torch.FloatTensor` of shape `(batch_size, hidde...

[View in documentation](modeling_canine.py_docs.md)

### `position_embeddings`

Occurrences: 2

Context: ... = inputs_embeds + token_type_embeddings          position_embeddings = self.char_position_embeddings(position_ids)    ...

[View in documentation](modeling_canine.py_docs.md)

### `position_ids`

Occurrences: 28

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_canine.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def _create_3d_attention_mask_from_input_m...

[View in documentation](modeling_canine.py_docs.md)

### `predicted_token_class_ids`

Occurrences: 3

Context: ...     logits = model(**inputs).logits          >>> predicted_token_class_ids = logits.argmax(-1)          >>> # Note that toke...

[View in documentation](modeling_canine.py_docs.md)

### `predicted_tokens_classes`

Occurrences: 2

Context: ...asses might account for the same word         >>> predicted_tokens_classes = [model.config.id2label[t.item()] for t in predi...

[View in documentation](modeling_canine.py_docs.md)

### `prediction_scores`

Occurrences: 2

Context: ...ch.Tensor],     ) -> tuple[torch.Tensor]:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_canine.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_canine.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_canine.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...   self.canine = CanineModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_canine.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         query_layer = (             self.query(from_tensor)          ...

[View in documentation](modeling_canine.py_docs.md)

### `query_seq`

Occurrences: 2

Context: ...rrently not supported")         else:             query_seq = final_char_seq          return query_seq   clas...

[View in documentation](modeling_canine.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_canine.py_docs.md)

### `remainder_length`

Occurrences: 2

Context: ...     last_molecule = molecules[:, -1:, :]         remainder_length = char_seq_length % rate         remainder_repeat...

[View in documentation](modeling_canine.py_docs.md)

### `remainder_repeated`

Occurrences: 2

Context: ...remainder_length = char_seq_length % rate         remainder_repeated = torch.repeat_interleave(             last_molec...

[View in documentation](modeling_canine.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...n, molecule_hidden_size]         repeated = torch.repeat_interleave(molecules_without_extra_cls, repeats=rate, dim=-2...

[View in documentation](modeling_canine.py_docs.md)

### `repeated_molecules`

Occurrences: 3

Context: ...Upsample molecules back to characters.         # `repeated_molecules`: shape (batch_size, char_seq_len, mol_hidden_siz...

[View in documentation](modeling_canine.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_canine.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...ables so that the bias is correctly resized with `resize_token_embeddings`      def forward(self, hidden_states: tuple[torc...

[View in documentation](modeling_canine.py_docs.md)

### `result_tensors`

Occurrences: 3

Context: ...)          primes = _PRIMES[:num_hashes]          result_tensors = []         for prime in primes:             has...

[View in documentation](modeling_canine.py_docs.md)

### `return_dict`

Occurrences: 39

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Bas...

[View in documentation](modeling_canine.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...in Paris and New York", add_special_tokens=False, return_tensors="pt"         ... )          >>> with torch.no_gra...

[View in documentation](modeling_canine.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...loatTensor, Optional[torch.FloatTensor]]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_canine.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...tTensor]]:         if not self.local:             self_outputs = self.self(hidden_states, hidden_states, attenti...

[View in documentation](modeling_canine.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = CanineAttention(    ...

[View in documentation](modeling_canine.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_canine.py_docs.md)

### `sequence_length`

Occurrences: 14

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_canine.py_docs.md)

### `sequence_output`

Occurrences: 15

Context: ...d(config)      def forward(         self,         sequence_output: tuple[torch.Tensor],     ) -> tuple[torch.Tensor...

[View in documentation](modeling_canine.py_docs.md)

### `shallow_config`

Occurrences: 4

Context: ...it__(config)         self.config = config         shallow_config = copy.deepcopy(config)         shallow_config.nu...

[View in documentation](modeling_canine.py_docs.md)

### `shard_embedding_size`

Occurrences: 2

Context: ... = config          # character embeddings         shard_embedding_size = config.hidden_size // config.num_hash_functions...

[View in documentation](modeling_canine.py_docs.md)

### `shard_embeddings`

Occurrences: 2

Context: ... = f"HashBucketCodepointEmbedder_{i}"             shard_embeddings = getattr(self, name)(hash_bucket_ids)           ...

[View in documentation](modeling_canine.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_canine.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_canine.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_canine.py_docs.md)

### `start_positions`

Occurrences: 7

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_canine.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...CanineConfig     base_model_prefix = "canine"     supports_gradient_checkpointing = True   @auto_docstring class CanineModel(Canine...

[View in documentation](modeling_canine.py_docs.md)

### `to_chunks`

Occurrences: 6

Context: ...unks (windows) that will attend *to*.             to_chunks = []             if self.first_position_attends_t...

[View in documentation](modeling_canine.py_docs.md)

### `to_end`

Occurrences: 3

Context: ...           for (from_start, from_end), (to_start, to_end) in zip(from_chunks, to_chunks):                 ...

[View in documentation](modeling_canine.py_docs.md)

### `to_mask`

Occurrences: 7

Context: ...attention_mask_from_input_mask(self, from_tensor, to_mask):         """         Create 3D attention mask fr...

[View in documentation](modeling_canine.py_docs.md)

### `to_seq`

Occurrences: 1

Context: ...# `attention_mask`: <float>[batch_size, from_seq, to_seq]                 # `attention_mask_chunk`: <float...

[View in documentation](modeling_canine.py_docs.md)

### `to_seq_chunk`

Occurrences: 1

Context: ..._mask_chunk`: <float>[batch_size, from_seq_chunk, to_seq_chunk]                 attention_mask_chunk = attention...

[View in documentation](modeling_canine.py_docs.md)

### `to_seq_length`

Occurrences: 9

Context: ...ts[0]         else:             from_seq_length = to_seq_length = hidden_states.shape[1]             from_tensor ...

[View in documentation](modeling_canine.py_docs.md)

### `to_start`

Occurrences: 3

Context: ...nks = []             for (from_start, from_end), (to_start, to_end) in zip(from_chunks, to_chunks):         ...

[View in documentation](modeling_canine.py_docs.md)

### `to_tensor`

Occurrences: 9

Context: ... self,         from_tensor: torch.Tensor,         to_tensor: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_canine.py_docs.md)

### `to_tensor_chunk`

Occurrences: 4

Context: ...tensor[:, from_start:from_end, :]                 to_tensor_chunk = to_tensor[:, to_start:to_end, :]               ...

[View in documentation](modeling_canine.py_docs.md)

### `token_type`

Occurrences: 1

Context: ...le):     """Construct the character, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_canine.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...um_hash_buckets, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_canine.py_docs.md)

### `token_type_ids`

Occurrences: 26

Context: ...t_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_canine.py_docs.md)

### `torch`

Occurrences: 131

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_canine.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_canine.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...     end_logits = end_logits.squeeze(-1)          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_canine.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_canine.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, CanineForTokenClassificatio...

[View in documentation](modeling_canine.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_canine.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_canine.py_docs.md)

### `upsampling_kernel_size`

Occurrences: 3

Context: ...back to hidden_size across a window of w = config.upsampling_kernel_size     characters.     """      def __init__(self, c...

[View in documentation](modeling_canine.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_canine.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(to_tensor)            ...

[View in documentation](modeling_canine.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...lf.decoder = nn.Linear(config.hidden_size, config.vocab_size, bias=True)          self.bias = nn.Parameter(tor...

[View in documentation](modeling_canine.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_canine.py_docs.md)

