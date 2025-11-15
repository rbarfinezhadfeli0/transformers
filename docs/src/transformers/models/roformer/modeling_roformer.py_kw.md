# Keywords: modeling_roformer.py

**File**: `src/transformers/models/roformer/modeling_roformer.py`
**Keywords extracted**: 264

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN, get_activation from ...cache_utils import Cache,...

[View in documentation](modeling_roformer.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...   ```python         >>> from transformers import AutoTokenizer, RoFormerForCausalLM, RoFormerConfig         >>> ...

[View in documentation](modeling_roformer.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_roformer.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modeling_roformer.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->RoFormer class RoFormerIntermediate(nn...

[View in documentation](modeling_roformer.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->RoFormer class RoFormerOutput(nn.Modul...

[View in documentation](modeling_roformer.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->RoFormer class RoFormerSelfOutput(nn.M...

[View in documentation](modeling_roformer.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ACT2FN, get_activation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_roformer.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import numpy ...

[View in documentation](modeling_roformer.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_roformer.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ... get_activation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_roformer.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...n from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_roformer.py_docs.md)

### `FloatTensor`

Occurrences: 27

Context: ...(dim // 2) + 1         out[:, 0:sentinel] = torch.FloatTensor(np.sin(position_enc[:, 0::2]))         out[:, sen...

[View in documentation](modeling_roformer.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_roformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_roformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_roformer.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ..._vocab_size, config.embedding_size)          self.LayerNorm = nn.LayerNorm(config.embedding_size, eps=config....

[View in documentation](modeling_roformer.py_docs.md)

### `LongTensor`

Occurrences: 30

Context: ...tes: torch.FloatTensor, cls_index: Optional[torch.LongTensor] = None     ) -> torch.FloatTensor:         """  ...

[View in documentation](modeling_roformer.py_docs.md)

### `MarianSinusoidalPositionalEmbedding`

Occurrences: 1

Context: ...d from transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding with Marian->RoFormer class RoFormerSinusoidalPos...

[View in documentation](modeling_roformer.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...attention_heads         )         self.layer = nn.ModuleList([RoFormerLayer(config, layer_idx=i) for i in rang...

[View in documentation](modeling_roformer.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_roformer.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...ntion module of PyTorch >=1.1.0             raise NotImplementedError          self.summary = nn.Identity()         if ...

[View in documentation](modeling_roformer.py_docs.md)

### `Optional`

Occurrences: 75

Context: ...ollections.abc import Callable from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_roformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_roformer.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_roformer.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch RoFormer model."""  import math from collections....

[View in documentation](modeling_roformer.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormer`

Occurrences: 9

Context: ...s and # limitations under the License. """PyTorch RoFormer model."""  import math from collections.abc impor...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerAttention`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class RoFormerAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerClassificationHead`

Occurrences: 2

Context: ...tions=outputs.cross_attentions,         )   class RoFormerClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerConfig`

Occurrences: 6

Context: ...ring, logging from .configuration_roformer import RoFormerConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerEmbeddings`

Occurrences: 2

Context: ...     return super().forward(position_ids)   class RoFormerEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class RoFormerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerForCausalLM`

Occurrences: 5

Context: ... head on top for CLM fine-tuning.     """ ) class RoFormerForCausalLM(RoFormerPreTrainedModel, GenerationMixin):     _t...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerForMaskedLM`

Occurrences: 3

Context: ...oss_attentions,         )   @auto_docstring class RoFormerForMaskedLM(RoFormerPreTrainedModel):     _tied_weights_keys ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class RoFormerForMultipleChoice(RoFormerPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class RoFormerForQuestionAnswering(RoFormerPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class RoFormerForSequenceClassification(RoFormerPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class RoFormerForTokenClassification(RoFormerPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerIntermediate`

Occurrences: 2

Context: ...g_bert.BertIntermediate with Bert->RoFormer class RoFormerIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerLMPredictionHead`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class RoFormerLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerLayer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class RoFormerLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerModel`

Occurrences: 9

Context: ... attention mask is (precomputed for all layers in RoFormerModel forward() function)             attention_scores ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerOnlyMLMHead`

Occurrences: 3

Context: ...ng_bert.BertOnlyMLMHead with Bert->RoFormer class RoFormerOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerOutput`

Occurrences: 2

Context: ...odeling_bert.BertOutput with Bert->RoFormer class RoFormerOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerPreTrainedModel`

Occurrences: 9

Context: ... return prediction_scores   @auto_docstring class RoFormerPreTrainedModel(PreTrainedModel):     config: RoFormerConfig     ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerPredictionHeadTransform`

Occurrences: 2

Context: ...st_dropout(output)          return output   class RoFormerPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class RoFormerSelfAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerSelfOutput`

Occurrences: 2

Context: ...ing_bert.BertSelfOutput with Bert->RoFormer class RoFormerSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerSequenceSummary`

Occurrences: 2

Context: ...g_xlm.XLMSequenceSummary with XLM->RoFormer class RoFormerSequenceSummary(nn.Module):     r"""     Compute a single vector ...

[View in documentation](modeling_roformer.py_docs.md)

### `RoFormerSinusoidalPositionalEmbedding`

Occurrences: 3

Context: ...alPositionalEmbedding with Marian->RoFormer class RoFormerSinusoidalPositionalEmbedding(nn.Embedding):     """This module produces sinuso...

[View in documentation](modeling_roformer.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_roformer.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_roformer.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_roformer.py_docs.md)

### `__init__`

Occurrences: 42

Context: ... positional embeddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, pad...

[View in documentation](modeling_roformer.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_roformer.py_docs.md)

### `activation_string`

Occurrences: 3

Context: ....Linear(config.hidden_size, num_classes)          activation_string = getattr(config, "summary_activation", None)    ...

[View in documentation](modeling_roformer.py_docs.md)

### `add_cross_attention`

Occurrences: 7

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_roformer.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_roformer.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_roformer.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...     )                 use_cache = False          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_roformer.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_roformer.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import auto_docstring, logging from...

[View in documentation](modeling_roformer.py_docs.md)

### `apply_rotary_position_embeddings`

Occurrences: 3

Context: ...       query_layer, key_layer, value_layer = self.apply_rotary_position_embeddings(                         sinusoidal_pos, query_la...

[View in documentation](modeling_roformer.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_roformer.py_docs.md)

### `attention_mask`

Occurrences: 47

Context: ...ard(         self,         hidden_states,         attention_mask=None,         sinusoidal_pos=None,         encode...

[View in documentation](modeling_roformer.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ... cache_position=cache_position,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_roformer.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_roformer.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_roformer.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_roformer.py_docs.md)

### `auto_docstring`

Occurrences: 16

Context: ...rt apply_chunking_to_forward from ...utils import auto_docstring, logging from .configuration_roformer import RoFo...

[View in documentation](modeling_roformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: RoFormerConfig     base_model_prefix = "roformer"     supports_gradient_checkpointing ...

[View in documentation](modeling_roformer.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...alse,         cache_position=None,     ):         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_roformer.py_docs.md)

### `cache`

Occurrences: 2

Context: ... can subsequently re-use all key/value_layer from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_roformer.py_docs.md)

### `cache_position`

Occurrences: 21

Context: ...es=None,         output_attentions=False,         cache_position=None,     ):         batch_size, seq_length, _ = ...

[View in documentation](modeling_roformer.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...activations import ACT2FN, get_activation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_roformer.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_roformer.py_docs.md)

### `cls_index`

Occurrences: 14

Context: ...n of all tokens hidden states                 - `"cls_index"` -- Supply a Tensor of classification token posi...

[View in documentation](modeling_roformer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: .... """PyTorch RoFormer model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_roformer.py_docs.md)

### `configuration_roformer`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_roformer import RoFormerConfig   logger = logging.get_logg...

[View in documentation](modeling_roformer.py_docs.md)

### `context_layer`

Occurrences: 7

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_roformer.py_docs.md)

### `cos_pos`

Occurrences: 5

Context: ...idal_pos)         # cos [θ0,θ1,θ2......θd/2-1] -> cos_pos [θ0,θ0,θ1,θ1,θ2,θ2......θd/2-1,θd/2-1]         co...

[View in documentation](modeling_roformer.py_docs.md)

### `create_sinusoidal_embeddings`

Occurrences: 1

Context: ...t(self):         """         Identical to the XLM create_sinusoidal_embeddings except features are not interleaved. The cos feat...

[View in documentation](modeling_roformer.py_docs.md)

### `create_weight`

Occurrences: 2

Context: ..._positions, embedding_dim, _freeze=True)      def create_weight(self):         """         Identical to the XLM c...

[View in documentation](modeling_roformer.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_roformer.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...s_attention=True`"                 )              cross_attention_outputs = self.crossattention(                 attention_...

[View in documentation](modeling_roformer.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = curr_past_key_values.laye...

[View in documentation](modeling_roformer.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...ll key/value_layer from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_roformer.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_roformer.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...  init.zeros_(module.bias)   @auto_docstring(     custom_intro="""      The model can behave as an encoder (with...

[View in documentation](modeling_roformer.py_docs.md)

### `dummy_token`

Occurrences: 2

Context: ...s((attention_mask.shape[0], 1))], dim=-1)         dummy_token = torch.full(             (effective_batch_size, ...

[View in documentation](modeling_roformer.py_docs.md)

### `effective_batch_size`

Occurrences: 2

Context: ...s):         input_shape = input_ids.shape         effective_batch_size = input_shape[0]          #  add a dummy token   ...

[View in documentation](modeling_roformer.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...nit__()         self.config = config         self.embed_positions = RoFormerSinusoidalPositionalEmbedding(         ...

[View in documentation](modeling_roformer.py_docs.md)

### `embed_size_per_head`

Occurrences: 4

Context: ...   # sin [batch_size, num_heads, sequence_length, embed_size_per_head//2]         # cos [batch_size, num_heads, sequenc...

[View in documentation](modeling_roformer.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ...h."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None) -> None:...

[View in documentation](modeling_roformer.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...  encoder_extended_attention_mask = None          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_roformer.py_docs.md)

### `embedding_size`

Occurrences: 9

Context: ...beddings = nn.Embedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_token_id)         self.to...

[View in documentation](modeling_roformer.py_docs.md)

### `embeddings_project`

Occurrences: 3

Context: ...ding_size != config.hidden_size:             self.embeddings_project = nn.Linear(config.embedding_size, config.hidden_...

[View in documentation](modeling_roformer.py_docs.md)

### `encoder_attention_mask`

Occurrences: 15

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         past_key_values=None,         outpu...

[View in documentation](modeling_roformer.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_roformer.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...(encoder_hidden_shape, device=device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_roformer.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_roformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 26

Context: ...n_mask=None,         sinusoidal_pos=None,         encoder_hidden_states=None,         past_key_values=None,         outpu...

[View in documentation](modeling_roformer.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ...elf.embeddings_project(embedding_output)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_roformer.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_roformer.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_roformer.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_roformer.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_roformer.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_roformer.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_roformer.py_docs.md)

### `first_dropout`

Occurrences: 3

Context: ...ctivation_string else nn.Identity()          self.first_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_roformer.py_docs.md)

### `forward`

Occurrences: 24

Context: ...         return out      @torch.no_grad()     def forward(         self, input_ids_shape: torch.Size, past_...

[View in documentation](modeling_roformer.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("junnyu/roformer_chinese_base")         >>> confi...

[View in documentation](modeling_roformer.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_roformer.py_docs.md)

### `full_like`

Occurrences: 1

Context: ..._index is None:                 cls_index = torch.full_like(                     hidden_states[..., :1, :],  ...

[View in documentation](modeling_roformer.py_docs.md)

### `get_activation`

Occurrences: 2

Context: ...zation as init from ...activations import ACT2FN, get_activation from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_roformer.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          # If a 2D o...

[View in documentation](modeling_roformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_roformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...roformer import RoFormerConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.mar...

[View in documentation](modeling_roformer.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_roformer.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_roformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_roformer.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_roformer.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, input_ids=None, token_typ...

[View in documentation](modeling_roformer.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...ne):         super().__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr...

[View in documentation](modeling_roformer.py_docs.md)

### `hidden_states`

Occurrences: 81

Context: ...layer_idx      def forward(         self,         hidden_states,         attention_mask=None,         sinusoidal_...

[View in documentation](modeling_roformer.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_roformer.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_roformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN, get_ac...

[View in documentation](modeling_roformer.py_docs.md)

### `input_ids`

Occurrences: 46

Context: ...onfig.hidden_dropout_prob)      def forward(self, input_ids=None, token_type_ids=None, inputs_embeds=None):  ...

[View in documentation](modeling_roformer.py_docs.md)

### `input_ids_shape`

Occurrences: 3

Context: ...  @torch.no_grad()     def forward(         self, input_ids_shape: torch.Size, past_key_values_length: int = 0, pos...

[View in documentation](modeling_roformer.py_docs.md)

### `input_shape`

Occurrences: 10

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_roformer.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_roformer.py_docs.md)

### `inputs_embeds`

Occurrences: 40

Context: ...orward(self, input_ids=None, token_type_ids=None, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_roformer.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_roformer.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_roformer.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_roformer.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_roformer.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...der's padding tokens are not attended to.         is_cross_attention = encoder_hidden_states is not None          is_u...

[View in documentation](modeling_roformer.py_docs.md)

### `is_decoder`

Occurrences: 15

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder         self.rotary_value = c...

[View in documentation](modeling_roformer.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_roformer.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...tion = encoder_hidden_states is not None          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_roformer.py_docs.md)

### `key_layer`

Occurrences: 17

Context: ...        # reuse k,v, cross_attentions             key_layer = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_roformer.py_docs.md)

### `last_dropout`

Occurrences: 3

Context: ...opout(config.summary_first_dropout)          self.last_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_roformer.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_roformer.py_docs.md)

### `layer_idx`

Occurrences: 15

Context: ...ention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_roformer.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ..._values_length)[None, None, :, :]          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_roformer.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ... = nn.LayerNorm(config.embedding_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_roformer.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_roformer.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_roformer.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_roformer.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_roformer.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_roformer.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...ction_scores = self.cls(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_roformer.py_docs.md)

### `math`

Occurrences: 2

Context: ...he License. """PyTorch RoFormer model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_roformer.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...SinusoidalPositionalEmbedding(             config.max_position_embeddings, config.hidden_size // config.num_attention_heads...

[View in documentation](modeling_roformer.py_docs.md)

### `model_kwargs`

Occurrences: 1

Context: ...eneration(self, input_ids, attention_mask=None, **model_kwargs):         input_shape = input_ids.shape         e...

[View in documentation](modeling_roformer.py_docs.md)

### `modeling_bert`

Occurrences: 4

Context: ...ey_layer   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->RoFormer class RoFormer...

[View in documentation](modeling_roformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_roformer.py_docs.md)

### `modeling_marian`

Occurrences: 1

Context: ...ame__)   # Copied from transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding with Marian->...

[View in documentation](modeling_roformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_roformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_roformer.py_docs.md)

### `modeling_xlm`

Occurrences: 1

Context: ...        )   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->RoFormer class RoFor...

[View in documentation](modeling_roformer.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_roformer.py_docs.md)

### `n_pos`

Occurrences: 3

Context: ...lf of the vector. [dim // 2:]         """         n_pos, dim = self.weight.shape         position_enc = n...

[View in documentation](modeling_roformer.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_roformer.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_roformer.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ..._mask = torch.cat([attention_mask, attention_mask.new_zeros((attention_mask.shape[0], 1))], dim=-1)         d...

[View in documentation](modeling_roformer.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ion_enc[:, 1::2]))         return out      @torch.no_grad()     def forward(         self, input_ids_shape:...

[View in documentation](modeling_roformer.py_docs.md)

### `num_attention_heads`

Occurrences: 10

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_roformer.py_docs.md)

### `num_choices`

Occurrences: 7

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_roformer.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...labels and config.num_labels > 0:                 num_classes = config.num_labels             else:            ...

[View in documentation](modeling_roformer.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...kexue.fm/archives/8265         # sin [batch_size, num_heads, sequence_length, embed_size_per_head//2]        ...

[View in documentation](modeling_roformer.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...rLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_roformer.py_docs.md)

### `num_labels`

Occurrences: 22

Context: ...) -- If `True`, the projection outputs to `config.num_labels` classes               (otherwise to `config.hidd...

[View in documentation](modeling_roformer.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_roformer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...llable from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_roformer.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ....Dropout(config.hidden_dropout_prob)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_roformer.py_docs.md)

### `output_attentions`

Occurrences: 39

Context: ...tates=None,         past_key_values=None,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_roformer.py_docs.md)

### `output_hidden_states`

Occurrences: 29

Context: ...he=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,         cache_po...

[View in documentation](modeling_roformer.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...b_size, config.embedding_size, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embeddin...

[View in documentation](modeling_roformer.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...t__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None) -> None:         super()._...

[View in documentation](modeling_roformer.py_docs.md)

### `past_key_values`

Occurrences: 40

Context: ...None,         encoder_hidden_states=None,         past_key_values=None,         output_attentions=False,         ca...

[View in documentation](modeling_roformer.py_docs.md)

### `past_key_values_length`

Occurrences: 7

Context: ...rward(         self, input_ids_shape: torch.Size, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = ...

[View in documentation](modeling_roformer.py_docs.md)

### `pooled_output`

Occurrences: 2

Context: ... )          sequence_output = outputs[0]          pooled_output = self.sequence_summary(sequence_output)         ...

[View in documentation](modeling_roformer.py_docs.md)

### `position_enc`

Occurrences: 3

Context: ...""         n_pos, dim = self.weight.shape         position_enc = np.array(             [[pos / np.power(10000, 2...

[View in documentation](modeling_roformer.py_docs.md)

### `position_ids`

Occurrences: 4

Context: ...ape: torch.Size, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = None     ) -> torch.Ten...

[View in documentation](modeling_roformer.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_roformer.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```"""         return_di...

[View in documentation](modeling_roformer.py_docs.md)

### `prediction_scores`

Occurrences: 6

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_roformer.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(self, input_ids, attention_mask=None, **model_kwa...

[View in documentation](modeling_roformer.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_roformer.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_roformer.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...elf.roformer = RoFormerModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_roformer.py_docs.md)

### `query_layer`

Occurrences: 14

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_roformer.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ... torch.empty(n_pos, dim, dtype=self.weight.dtype, requires_grad=False)         sentinel = dim // 2 if dim % 2 == ...

[View in documentation](modeling_roformer.py_docs.md)

### `reshape_as`

Occurrences: 5

Context: ...        sin_pos = torch.stack([sin, sin], dim=-1).reshape_as(sinusoidal_pos)         # cos [θ0,θ1,θ2......θd/2...

[View in documentation](modeling_roformer.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_roformer.py_docs.md)

### `return_dict`

Occurrences: 51

Context: ...alse,         output_hidden_states=False,         return_dict=True,         cache_position=None,     ):        ...

[View in documentation](modeling_roformer.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...nfig)          >>> inputs = tokenizer("今天天气非常好。", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_roformer.py_docs.md)

### `roformer_chinese_base`

Occurrences: 3

Context: ...tokenizer = AutoTokenizer.from_pretrained("junnyu/roformer_chinese_base")         >>> config = RoFormerConfig.from_pretra...

[View in documentation](modeling_roformer.py_docs.md)

### `rotary_value`

Occurrences: 3

Context: ... self.is_decoder = config.is_decoder         self.rotary_value = config.rotary_value         self.layer_idx = la...

[View in documentation](modeling_roformer.py_docs.md)

### `rotate_half_key_layer`

Occurrences: 3

Context: ...pos + rotate_half_query_layer * sin_pos         # rotate_half_key_layer [-k1,k0,-k3,k2......,-kd-1,kd-2]         rotate_h...

[View in documentation](modeling_roformer.py_docs.md)

### `rotate_half_query_layer`

Occurrences: 3

Context: ...os], dim=-1).reshape_as(sinusoidal_pos)         # rotate_half_query_layer [-q1,q0,-q3,q2......,-qd-1,qd-2]         rotate_h...

[View in documentation](modeling_roformer.py_docs.md)

### `rotate_half_value_layer`

Occurrences: 3

Context: ...        if value_layer is not None:             # rotate_half_value_layer [-v1,v0,-v3,v2......,-vd-1,vd-2]             rota...

[View in documentation](modeling_roformer.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_roformer.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...alse,         cache_position=None,     ):         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_roformer.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...alse,         cache_position=None,     ):         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_roformer.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...        if position_ids is None:             bsz, seq_len = input_ids_shape[:2]             position_ids = ...

[View in documentation](modeling_roformer.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = RoFormerAttention(co...

[View in documentation](modeling_roformer.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...  cache_position=None,     ):         batch_size, seq_length, _ = hidden_states.shape         query_layer = ( ...

[View in documentation](modeling_roformer.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...chives/8265         # sin [batch_size, num_heads, sequence_length, embed_size_per_head//2]         # cos [batch_siz...

[View in documentation](modeling_roformer.py_docs.md)

### `sequence_output`

Occurrences: 17

Context: ...erLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_roformer.py_docs.md)

### `sequence_summary`

Occurrences: 2

Context: ...elf.roformer = RoFormerModel(config)         self.sequence_summary = RoFormerSequenceSummary(config)         self.cl...

[View in documentation](modeling_roformer.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_roformer.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_roformer.py_docs.md)

### `sin_pos`

Occurrences: 5

Context: ..., dim=-1)         # sin [θ0,θ1,θ2......θd/2-1] -> sin_pos [θ0,θ0,θ1,θ1,θ2,θ2......θd/2-1,θd/2-1]         si...

[View in documentation](modeling_roformer.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_roformer.py_docs.md)

### `sinusoidal_pos`

Occurrences: 18

Context: ...dden_states,         attention_mask=None,         sinusoidal_pos=None,         encoder_hidden_states=None,        ...

[View in documentation](modeling_roformer.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_roformer.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_roformer.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_roformer.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_roformer.py_docs.md)

### `summary_activation`

Occurrences: 2

Context: ...herwise to `config.hidden_size`).             - **summary_activation** (`Optional[str]`) -- Set to `"tanh"` to add a t...

[View in documentation](modeling_roformer.py_docs.md)

### `summary_first_dropout`

Occurrences: 4

Context: ...or `None` will add no activation.             - **summary_first_dropout** (`float`) -- Optional dropout probability befor...

[View in documentation](modeling_roformer.py_docs.md)

### `summary_last_dropout`

Occurrences: 4

Context: ...re the projection and activation.             - **summary_last_dropout** (`float`)-- Optional dropout probability after ...

[View in documentation](modeling_roformer.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 3

Context: ...tion after the vector extraction.             - **summary_proj_to_labels** (`bool`) -- If `True`, the projection outputs t...

[View in documentation](modeling_roformer.py_docs.md)

### `summary_type`

Occurrences: 10

Context: ...for the default values it uses):              - **summary_type** (`str`) -- The method to use to make this summa...

[View in documentation](modeling_roformer.py_docs.md)

### `summary_use_proj`

Occurrences: 3

Context: ...ed now, use multi-head attention              - **summary_use_proj** (`bool`) -- Add a projection after the vector e...

[View in documentation](modeling_roformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...rmerConfig     base_model_prefix = "roformer"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_roformer.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_roformer.py_docs.md)

### `token_type`

Occurrences: 1

Context: ...e):     """Construct the embeddings from word and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_roformer.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.emb...

[View in documentation](modeling_roformer.py_docs.md)

### `token_type_ids`

Occurrences: 32

Context: ...pout_prob)      def forward(self, input_ids=None, token_type_ids=None, inputs_embeds=None):         if input_ids i...

[View in documentation](modeling_roformer.py_docs.md)

### `torch`

Occurrences: 112

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_roformer.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_roformer.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...     end_logits = end_logits.squeeze(-1)          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_roformer.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_roformer.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.marian.modeling_marian.MarianSinusoidalPos...

[View in documentation](modeling_roformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->RoFormer class RoFormerIntermediate(nn...

[View in documentation](modeling_roformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->RoFormer class RoFormerOnlyMLMHead(nn....

[View in documentation](modeling_roformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->RoFormer class RoFormerOutput(nn.Modul...

[View in documentation](modeling_roformer.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...    return query_layer, key_layer   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->RoFormer class RoFormerSelfOutput(nn.M...

[View in documentation](modeling_roformer.py_docs.md)

### `transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.marian.modeling_marian.MarianSinusoidalPositionalEmbedding with Marian->RoFormer class RoFormerSinusoidalPos...

[View in documentation](modeling_roformer.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMSequenceSummary`

Occurrences: 1

Context: ...s=all_cross_attentions,         )   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->RoFormer class RoFormerSequenceSummary(...

[View in documentation](modeling_roformer.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.embedding_size)          self.LayerNorm =...

[View in documentation](modeling_roformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_roformer.py_docs.md)

### `use_cache`

Occurrences: 17

Context: ..._mask=None,         past_key_values=None,         use_cache=None,         output_attentions=False,         ou...

[View in documentation](modeling_roformer.py_docs.md)

### `use_return_dict`

Occurrences: 7

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.config.is_decoder:             u...

[View in documentation](modeling_roformer.py_docs.md)

### `value_layer`

Occurrences: 17

Context: ... generated id, we can subsequently re-use all key/value_layer from cache                     curr_past_key_valu...

[View in documentation](modeling_roformer.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_to...

[View in documentation](modeling_roformer.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_roformer.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_roformer.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word and token_type embeddings."""      def __init__(s...

[View in documentation](modeling_roformer.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.embeddin...

[View in documentation](modeling_roformer.py_docs.md)

