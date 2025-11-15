# Keywords: modeling_blip_text.py

**File**: `src/transformers/models/blip/modeling_blip_text.py`
**Keywords extracted**: 199

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...port CrossEntropyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_blip_text.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_blip_text.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 3

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions, ) from .....

[View in documentation](modeling_blip_text.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert -> BlipText class BlipTextIntermediate(...

[View in documentation](modeling_blip_text.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert -> BlipText class BlipTextOutput(nn.Mod...

[View in documentation](modeling_blip_text.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler with Bert->BlipText class BlipTextPooler(nn.Modul...

[View in documentation](modeling_blip_text.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->BlipText class BlipTextPredictionHeadT...

[View in documentation](modeling_blip_text.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert -> BlipText class BlipTextSelfOutput(nn...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipText`

Occurrences: 7

Context: ...ls.bert.modeling_bert.BertSelfOutput with Bert -> BlipText class BlipTextSelfOutput(nn.Module):     def __in...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextAttention`

Occurrences: 3

Context: ...salesforce/BLIP/blob/main/models/med.py#242 class BlipTextAttention(nn.Module):     def __init__(self, config, is_cro...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextConfig`

Occurrences: 2

Context: ...ls import logging from .configuration_blip import BlipTextConfig   logger = logging.get_logger(__name__)   # Adapt...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextEmbeddings`

Occurrences: 2

Context: ...salesforce/BLIP/blob/main/models/med.py#L52 class BlipTextEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextEncoder`

Occurrences: 2

Context: ...alesforce/BLIP/blob/main/models/med.py#L386 class BlipTextEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextIntermediate`

Occurrences: 2

Context: ...bert.BertIntermediate with Bert -> BlipText class BlipTextIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextLMHeadModel`

Occurrences: 2

Context: ...alesforce/BLIP/blob/main/models/med.py#L811 class BlipTextLMHeadModel(BlipTextPreTrainedModel, GenerationMixin):     _t...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextLMPredictionHead`

Occurrences: 2

Context: ...rt.BertLMPredictionHead with Bert->BlipText class BlipTextLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class BlipTextLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextModel`

Occurrences: 4

Context: ... attention mask is (precomputed for all layers in BlipTextModel forward() function)             attention_scores ...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextOnlyMLMHead`

Occurrences: 2

Context: ...ng_bert.BertOnlyMLMHead with Bert->BlipText class BlipTextOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextOutput`

Occurrences: 2

Context: ...eling_bert.BertOutput with Bert -> BlipText class BlipTextOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextPooler`

Occurrences: 2

Context: ...odeling_bert.BertPooler with Bert->BlipText class BlipTextPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextPreTrainedModel`

Occurrences: 4

Context: ...alesforce/BLIP/blob/main/models/med.py#L548 class BlipTextPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextPredictionHeadTransform`

Occurrences: 2

Context: ...PredictionHeadTransform with Bert->BlipText class BlipTextPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextSelfAttention`

Occurrences: 2

Context: ...salesforce/BLIP/blob/main/models/med.py#L97 class BlipTextSelfAttention(nn.Module):     def __init__(self, config, is_cro...

[View in documentation](modeling_blip_text.py_docs.md)

### `BlipTextSelfOutput`

Occurrences: 2

Context: ...g_bert.BertSelfOutput with Bert -> BlipText class BlipTextSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_blip_text.py_docs.md)

### `Cache`

Occurrences: 9

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_blip_text.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...ch import Tensor, device, nn from torch.nn import CrossEntropyLoss  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_blip_text.py_docs.md)

### `DynamicCache`

Occurrences: 5

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_blip_text.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 6

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_blip_text.py_docs.md)

### `FloatTensor`

Occurrences: 16

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,...

[View in documentation](modeling_blip_text.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_blip_text.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_blip_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...opyright 2022 The Salesforce Team Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_blip_text.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ion_embeddings, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_blip_text.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.Lon...

[View in documentation](modeling_blip_text.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([BlipTextLayer(config, i) for i in range(config.n...

[View in documentation](modeling_blip_text.py_docs.md)

### `Optional`

Occurrences: 60

Context: ...der the License.   import math from typing import Optional, Union  import torch from torch import Tensor, de...

[View in documentation](modeling_blip_text.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...hCrossAttentions, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_blip_text.py_docs.md)

### `Tensor`

Occurrences: 52

Context: ...t Optional, Union  import torch from torch import Tensor, device, nn from torch.nn import CrossEntropyLoss...

[View in documentation](modeling_blip_text.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...attr(config, "embedding_size"):             raise ValueError(                 "The hidden size (%d) is not a m...

[View in documentation](modeling_blip_text.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...gs from word and position embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_blip_text.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...ard pass.     """      def __init__(self, config, add_pooling_layer=True):         super().__init__(config)         s...

[View in documentation](modeling_blip_text.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and encoder_hidden_stat...

[View in documentation](modeling_blip_text.py_docs.md)

### `all_head_size`

Occurrences: 7

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_blip_text.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...he(config=self.config)                 )          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_blip_text.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_blip_text.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import logging from .configuration_...

[View in documentation](modeling_blip_text.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_blip_text.py_docs.md)

### `attention_map`

Occurrences: 4

Context: ....attn_gradients      def save_attention_map(self, attention_map):         self.attention_map = attention_map     ...

[View in documentation](modeling_blip_text.py_docs.md)

### `attention_mask`

Occurrences: 40

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_blip_text.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ... cache_position=cache_position,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_blip_text.py_docs.md)

### `attention_probs`

Occurrences: 3

Context: ...ze the attention scores to probabilities.         attention_probs = nn.Softmax(dim=-1)(attention_scores)          #...

[View in documentation](modeling_blip_text.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def save_attn_gradients(self, attn_gradient...

[View in documentation](modeling_blip_text.py_docs.md)

### `attention_probs_dropped`

Occurrences: 2

Context: ...aken from the original Transformer paper.         attention_probs_dropped = self.dropout(attention_probs)          context_...

[View in documentation](modeling_blip_text.py_docs.md)

### `attention_scores`

Occurrences: 7

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_blip_text.py_docs.md)

### `attn_gradients`

Occurrences: 4

Context: ..._dropout_prob)      def save_attn_gradients(self, attn_gradients):         self.attn_gradients = attn_gradients   ...

[View in documentation](modeling_blip_text.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...  models.     """      config: BlipTextConfig     base_model_prefix = "bert"     _no_split_modules = []   # Adapted f...

[View in documentation](modeling_blip_text.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...or] = None,     ) -> tuple[torch.Tensor]:         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_blip_text.py_docs.md)

### `cache`

Occurrences: 4

Context: ... can subsequently re-use all key/value_layer from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_blip_text.py_docs.md)

### `cache_position`

Occurrences: 21

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_blip_text.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...pyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_blip_text.py_docs.md)

### `causal_mask`

Occurrences: 9

Context: ...arange(seq_length, device=device)                 causal_mask = seq_ids[None, None, :].repeat(batch_size, seq_l...

[View in documentation](modeling_blip_text.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...nit__()         self.config = config         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_blip_text.py_docs.md)

### `configuration_blip`

Occurrences: 1

Context: ...ing_to_forward from ...utils import logging from .configuration_blip import BlipTextConfig   logger = logging.get_logg...

[View in documentation](modeling_blip_text.py_docs.md)

### `context_layer`

Occurrences: 7

Context: ..._dropped = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs_dropped, value_lay...

[View in documentation](modeling_blip_text.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_blip_text.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...if encoder_hidden_states is not None:             cross_attention_outputs = self.crossattention(                 attention_...

[View in documentation](modeling_blip_text.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = curr_past_key_values.laye...

[View in documentation](modeling_blip_text.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...ll key/value_layer from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_blip_text.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_blip_text.py_docs.md)

### `decoder_input_ids`

Occurrences: 4

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those that             don't have their past ke...

[View in documentation](modeling_blip_text.py_docs.md)

### `embedding_output`

Occurrences: 3

Context: ...e          if encoder_embeds is None:             embedding_output = self.embeddings(                 input_ids=inpu...

[View in documentation](modeling_blip_text.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_blip_text.py_docs.md)

### `encoder_attention_mask`

Occurrences: 19

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_blip_text.py_docs.md)

### `encoder_batch_size`

Occurrences: 3

Context: ...nce(encoder_hidden_states, list):                 encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_blip_text.py_docs.md)

### `encoder_embeds`

Occurrences: 7

Context: ...ts_embeds: Optional[torch.Tensor] = None,         encoder_embeds: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_blip_text.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 5

Context: ...ce(encoder_attention_mask, list):                 encoder_extended_attention_mask = [self.invert_attention_mask(mask) for mask in e...

[View in documentation](modeling_blip_text.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_blip_text.py_docs.md)

### `encoder_hidden_size`

Occurrences: 2

Context: ...ttention:             self.key = nn.Linear(config.encoder_hidden_size, self.all_head_size)             self.value = nn....

[View in documentation](modeling_blip_text.py_docs.md)

### `encoder_hidden_states`

Occurrences: 27

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_blip_text.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ...       embedding_output = encoder_embeds          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_blip_text.py_docs.md)

### `encoder_sequence_length`

Occurrences: 3

Context: ...tates, list):                 encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states[0].size()             ...

[View in documentation](modeling_blip_text.py_docs.md)

### `extended_attention_mask`

Occurrences: 10

Context: ...        if attention_mask.dim() == 3:             extended_attention_mask = attention_mask[:, None, :, :]         elif atte...

[View in documentation](modeling_blip_text.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_blip_text.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_blip_text.py_docs.md)

### `forward`

Occurrences: 16

Context: ...         )          self.config = config      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_blip_text.py_docs.md)

### `from_seq_length`

Occurrences: 2

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_blip_text.py_docs.md)

### `get_attention_map`

Occurrences: 1

Context: ...      self.attention_map = attention_map      def get_attention_map(self):         return self.attention_map      def...

[View in documentation](modeling_blip_text.py_docs.md)

### `get_attn_gradients`

Occurrences: 1

Context: ...    self.attn_gradients = attn_gradients      def get_attn_gradients(self):         return self.attn_gradients      de...

[View in documentation](modeling_blip_text.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 2

Context: ... self.embeddings.word_embeddings = value      def get_extended_attention_mask(         self, attention_mask: Tensor, input_shap...

[View in documentation](modeling_blip_text.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...ayer else None          self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_blip_text.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_blip import BlipTextConfig   logger = logging.get_logger(__name__)   # Adapted from https://github.com/sal...

[View in documentation](modeling_blip_text.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...ert.set_input_embeddings(new_embeddings)      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_blip_text.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...0 if past_key_values is None else past_key_values.get_seq_length()          if attention_mask is None:            ...

[View in documentation](modeling_blip_text.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_blip_text.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_blip_text.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_blip_text.py_docs.md)

### `hidden_size`

Occurrences: 21

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_blip_text.py_docs.md)

### `hidden_states`

Occurrences: 61

Context: ...ntion_map      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_blip_text.py_docs.md)

### `https`

Occurrences: 9

Context: ...# You may obtain a copy of the License at # #     https://opensource.org/licenses/BSD-3-Clause # # Unless...

[View in documentation](modeling_blip_text.py_docs.md)

### `input_ids`

Occurrences: 20

Context: ... = config      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_blip_text.py_docs.md)

### `input_shape`

Occurrences: 14

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_blip_text.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_blip_text.py_docs.md)

### `inputs_embeds`

Occurrences: 17

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_blip_text.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_blip_text.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_blip_text.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_blip_text.py_docs.md)

### `invert_attention_mask`

Occurrences: 3

Context: ...          encoder_extended_attention_mask = [self.invert_attention_mask(mask) for mask in encoder_attention_mask]        ...

[View in documentation](modeling_blip_text.py_docs.md)

### `is_cross_attention`

Occurrences: 12

Context: ...ention(nn.Module):     def __init__(self, config, is_cross_attention, layer_idx=None):         super().__init__()     ...

[View in documentation](modeling_blip_text.py_docs.md)

### `is_decoder`

Occurrences: 13

Context: ...self.layer_num = layer_num         if self.config.is_decoder:             self.crossattention = BlipTextAttent...

[View in documentation](modeling_blip_text.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...f is_cross_attention else attention_mask          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_blip_text.py_docs.md)

### `key_layer`

Occurrences: 5

Context: ...        # reuse k,v, cross_attentions             key_layer = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_blip_text.py_docs.md)

### `label_smoothing`

Occurrences: 4

Context: ...lf.cls = BlipTextOnlyMLMHead(config)         self.label_smoothing = config.label_smoothing      def get_input_embed...

[View in documentation](modeling_blip_text.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_blip_text.py_docs.md)

### `layer_idx`

Occurrences: 13

Context: ...   def __init__(self, config, is_cross_attention, layer_idx=None):         super().__init__()         self.co...

[View in documentation](modeling_blip_text.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...range(self.config.num_hidden_layers):             layer_module = self.layer[i]             if output_hidden_stat...

[View in documentation](modeling_blip_text.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_blip_text.py_docs.md)

### `layer_num`

Occurrences: 5

Context: ...eckpointingLayer):     def __init__(self, config, layer_num):         super().__init__()         self.config ...

[View in documentation](modeling_blip_text.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...attentions if we output attention weights         layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_blip_text.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_blip_text.py_docs.md)

### `lm_loss`

Occurrences: 7

Context: ...rediction_scores[:, :-1, :].contiguous()          lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_blip_text.py_docs.md)

### `logging`

Occurrences: 2

Context: ...rt apply_chunking_to_forward from ...utils import logging from .configuration_blip import BlipTextConfig   ...

[View in documentation](modeling_blip_text.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,     ) -> Union[tup...

[View in documentation](modeling_blip_text.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ....to(shifted_prediction_scores.device)             loss_fct = CrossEntropyLoss(reduction=reduction, label_smo...

[View in documentation](modeling_blip_text.py_docs.md)

### `math`

Occurrences: 2

Context: ...ons and # limitations under the License.   import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_blip_text.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_blip_text.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...hardcoded key return (`is_decoder=True`)          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_blip_text.py_docs.md)

### `model_kwargs`

Occurrences: 2

Context: ...ids, past_key_values=None, attention_mask=None, **model_kwargs):         # Overwrite -- hardcoded key return (`i...

[View in documentation](modeling_blip_text.py_docs.md)

### `modeling_bert`

Occurrences: 7

Context: ...on_probs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert -> BlipText class BlipTe...

[View in documentation](modeling_blip_text.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_blip_text.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_blip_text.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...     CausalLMOutputWithCrossAttentions, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_blip_text.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_blip_text.py_docs.md)

### `new_embeddings`

Occurrences: 5

Context: ..._embeddings()      def set_input_embeddings(self, new_embeddings):         self.bert.set_input_embeddings(new_embe...

[View in documentation](modeling_blip_text.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...g = config         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_blip_text.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...oder, make the mask broadcastable to [batch_size, num_heads, seq_length, seq_length]             if is_decode...

[View in documentation](modeling_blip_text.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...t([BlipTextLayer(config, i) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_blip_text.py_docs.md)

### `output_attentions`

Occurrences: 24

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_blip_text.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_blip_text.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_blip_text.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_blip_text.py_docs.md)

### `past_key_values`

Occurrences: 53

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_blip_text.py_docs.md)

### `past_key_values_length`

Occurrences: 7

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if input...

[View in documentation](modeling_blip_text.py_docs.md)

### `pooled_output`

Occurrences: 7

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_blip_text.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             past_key_values=encode...

[View in documentation](modeling_blip_text.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_blip_text.py_docs.md)

### `position_ids`

Occurrences: 13

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_blip_text.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...fig) if add_pooling_layer else None          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_blip_text.py_docs.md)

### `prediction_scores`

Occurrences: 8

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_blip_text.py_docs.md)

### `prefix_seq_len`

Occurrences: 2

Context: ...1] < attention_mask.shape[1]:                     prefix_seq_len = attention_mask.shape[1] - causal_mask.shape[1] ...

[View in documentation](modeling_blip_text.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...ions=outputs.cross_attentions,         )      def prepare_inputs_for_generation(self, input_ids, past_key_values=None, attention_...

[View in documentation](modeling_blip_text.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_blip_text.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_blip_text.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_blip_text.py_docs.md)

### `return_dict`

Occurrences: 16

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_blip_text.py_docs.md)

### `return_logits`

Occurrences: 2

Context: ...      return_dict: Optional[bool] = None,         return_logits: Optional[bool] = False,         is_decoder: Opti...

[View in documentation](modeling_blip_text.py_docs.md)

### `save_attention_map`

Occurrences: 1

Context: ...elf):         return self.attn_gradients      def save_attention_map(self, attention_map):         self.attention_map ...

[View in documentation](modeling_blip_text.py_docs.md)

### `save_attn_gradients`

Occurrences: 1

Context: ...out(config.attention_probs_dropout_prob)      def save_attn_gradients(self, attn_gradients):         self.attn_gradient...

[View in documentation](modeling_blip_text.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...e` type assuming that the incoming cache is from `self_attention`             if isinstance(past_key_values, Dynam...

[View in documentation](modeling_blip_text.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_blip_text.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...or] = None,     ) -> tuple[torch.Tensor]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_blip_text.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...or] = None,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_blip_text.py_docs.md)

### `seq_ids`

Occurrences: 3

Context: ...h_size, seq_length = input_shape                  seq_ids = torch.arange(seq_length, device=device)        ...

[View in documentation](modeling_blip_text.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = BlipTextAttention(co...

[View in documentation](modeling_blip_text.py_docs.md)

### `seq_length`

Occurrences: 16

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_blip_text.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...       `decoder_input_ids` of shape `(batch_size, sequence_length)`.         use_cache (`bool`, *optional*):       ...

[View in documentation](modeling_blip_text.py_docs.md)

### `sequence_output`

Occurrences: 6

Context: ...xtLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_blip_text.py_docs.md)

### `set_input_embeddings`

Occurrences: 3

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_blip_text.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_blip_text.py_docs.md)

### `shifted_prediction_scores`

Occurrences: 3

Context: ...rediction scores and input ids by one             shifted_prediction_scores = prediction_scores[:, :-1, :].contiguous()      ...

[View in documentation](modeling_blip_text.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...]         # Only compute necessary logits         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_blip_text.py_docs.md)

### `to_seq_length`

Occurrences: 2

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_blip_text.py_docs.md)

### `torch`

Occurrences: 81

Context: ...t math from typing import Optional, Union  import torch from torch import Tensor, device, nn from torch.n...

[View in documentation](modeling_blip_text.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...t torch from torch import Tensor, device, nn from torch.nn import CrossEntropyLoss  from ...activations impo...

[View in documentation](modeling_blip_text.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_blip_text.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert -> BlipText class BlipTextIntermediate(...

[View in documentation](modeling_blip_text.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMPredictionHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLMPredictionHead with Bert->BlipText class BlipTextLMPredictionHea...

[View in documentation](modeling_blip_text.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->BlipText class BlipTextOnlyMLMHead(nn....

[View in documentation](modeling_blip_text.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert -> BlipText class BlipTextOutput(nn.Mod...

[View in documentation](modeling_blip_text.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...s=all_cross_attentions,         )   # Copied from transformers.models.bert.modeling_bert.BertPooler with Bert->BlipText class BlipTextPooler(nn.Modul...

[View in documentation](modeling_blip_text.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...put)         return pooled_output   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->BlipText class BlipTextPredictionHeadT...

[View in documentation](modeling_blip_text.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...rn context_layer, attention_probs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert -> BlipText class BlipTextSelfOutput(nn...

[View in documentation](modeling_blip_text.py_docs.md)

### `typing`

Occurrences: 1

Context: ...limitations under the License.   import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_blip_text.py_docs.md)

### `use_cache`

Occurrences: 20

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_blip_text.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if is_decoder:             use_cache = u...

[View in documentation](modeling_blip_text.py_docs.md)

### `value_layer`

Occurrences: 7

Context: ... generated id, we can subsequently re-use all key/value_layer from cache                     curr_past_key_valu...

[View in documentation](modeling_blip_text.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_blip_text.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_blip_text.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word and position embeddings."""      def __init__(sel...

[View in documentation](modeling_blip_text.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_blip_text.py_docs.md)

