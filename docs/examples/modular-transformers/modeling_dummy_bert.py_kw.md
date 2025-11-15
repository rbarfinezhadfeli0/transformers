# Keywords: modeling_dummy_bert.py

**File**: `examples/modular-transformers/modeling_dummy_bert.py`
**Keywords extracted**: 184

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...gAndCrossAttentions from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions, BaseModelOutputWithPoolingAndCrossAttentions fro...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 3

Context: ...import BaseModelOutputWithPastAndCrossAttentions, BaseModelOutputWithPoolingAndCrossAttentions from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...maskin...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertAttention`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class DummyBertAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertConfig`

Occurrences: 2

Context: ...odel_inputs from .configuration_dummy_bert import DummyBertConfig   if is_torch_flex_attn_available():     from ......

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertCrossAttention`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class DummyBertCrossAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertEmbeddings`

Occurrences: 3

Context: ...ention import make_flex_block_causal_mask   class DummyBertEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class DummyBertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertIntermediate`

Occurrences: 2

Context: ...    return attention_output, attn_weights   class DummyBertIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertLMPredictionHead`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class DummyBertLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertLayer`

Occurrences: 4

Context: ...nput_tensor)         return hidden_states   class DummyBertLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertModel`

Occurrences: 1

Context: ... as an input to the forward pass.     """ ) class DummyBertModel(DummyBertPreTrainedModel):     _no_split_modules ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class DummyBertOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertPooler`

Occurrences: 2

Context: ..._values if use_cache else None,         )   class DummyBertPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertPreTrainedModel`

Occurrences: 2

Context: ...     return hidden_states   @auto_docstring class DummyBertPreTrainedModel(PreTrainedModel):     config_class = DummyBertCon...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertPredictionHeadTransform`

Occurrences: 2

Context: ...oled_output)         return pooled_output   class DummyBertPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertSelfAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class DummyBertSelfAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DummyBertSelfOutput`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class DummyBertSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...tion_mask_for_sdpa from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `LayerNorm`

Occurrences: 13

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([DummyBertLayer(config, layer_idx=i) for i in ran...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `Optional`

Occurrences: 42

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_dummy_bert.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `TransformersKwargs`

Occurrences: 8

Context: ..._indices, prune_linear_layer from ...utils import TransformersKwargs, auto_docstring, is_torch_flex_attn_available fro...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `Unpack`

Occurrences: 8

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `__init__`

Occurrences: 26

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `_create_attention_masks`

Occurrences: 2

Context: ...    attention_mask, encoder_attention_mask = self._create_attention_masks(             input_shape=input_shape,            ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...entions": DummyBertCrossAttention,     }      def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 3

Context: ...usal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_attention_mask_for_sdpa from ...mode...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `_prune_heads`

Occurrences: 1

Context: ... self.embeddings.word_embeddings = value      def _prune_heads(self, heads_to_prune):         """         Prunes...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `_update_cross_attn_mask`

Occurrences: 2

Context: ... 2:                 encoder_attention_mask = self._update_cross_attn_mask(                     encoder_hidden_states,      ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `_update_full_mask`

Occurrences: 2

Context: ...      else:                 attention_mask = self._update_full_mask(                     attention_mask,             ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `add_cross_attention`

Occurrences: 5

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ..."DummyBertLayer"]      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `all_head_size`

Occurrences: 9

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import apply_chunking_to_forward, find_pruneable_heads_and_indices, prune_linear_l...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `attention_class`

Occurrences: 2

Context: ...f.is_cross_attention = is_cross_attention         attention_class = DummyBertCrossAttention if is_cross_attention e...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `attention_head_size`

Occurrences: 11

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...osition": cache_position},             )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `attention_mask`

Occurrences: 52

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `attention_output`

Occurrences: 10

Context: ...oss_attention else encoder_attention_mask         attention_output, attn_weights = self.self(             hidden_sta...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...ar_layer from ...utils import TransformersKwargs, auto_docstring, is_torch_flex_attn_available from ...utils.gener...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...nedModel):     config_class = DummyBertConfig     base_model_prefix = "dummy_bert"     supports_gradient_checkpointin...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ... input_shape = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_id...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `cache_position`

Occurrences: 22

Context: ...  past_key_value: Optional[Cache] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ..._flex_attn_available from ...utils.generic import check_model_inputs from .configuration_dummy_bert import DummyBertCo...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ss DummyBertPreTrainedModel(PreTrainedModel):     config_class = DummyBertConfig     base_model_prefix = "dummy_...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `configuration_dummy_bert`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_dummy_bert import DummyBertConfig   if is_torch_flex_attn_av...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ... EncoderDecoderCache from ...masking_utils import create_causal_mask from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `cross_attention_cache`

Occurrences: 3

Context: ...attentions             key_layer = past_key_value.cross_attention_cache.layers[self.layer_idx].keys             value_lay...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `cross_attention_output`

Occurrences: 2

Context: ...s_attention=True`"                 )              cross_attention_output, _ = self.crossattention(                 self_at...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `cross_attentions`

Occurrences: 2

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = past_key_value.cross_atte...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `current_past_key_value`

Occurrences: 3

Context: ...ve a simple dynamic cache for example             current_past_key_value = past_key_value             if isinstance(past_k...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...       module.bias.zero_()   @auto_docstring(     custom_intro="""     The model can behave as an encoder (with ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `dummy_bert`

Occurrences: 2

Context: ...key_value is not None:             # decoder-only dummy_bert can have a simple dynamic cache for example      ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opout(embeddings)         return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `embedding_output`

Occurrences: 9

Context: ...lues_length + seq_length, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `encoder_attention_mask`

Occurrences: 34

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `encoder_hidden_states`

Occurrences: 23

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...st_key_values=past_key_values,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `examples`

Occurrences: 1

Context: ...       This file was automatically generated from examples/modular-transformers/modular_dummy_bert.py. #    ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `find_pruneable_heads_and_indices`

Occurrences: 2

Context: .....pytorch_utils import apply_chunking_to_forward, find_pruneable_heads_and_indices, prune_linear_layer from ...utils import Transfor...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `flex_attention`

Occurrences: 5

Context: ...h_flex_attn_available():     from ...integrations.flex_attention import make_flex_block_causal_mask   class DummyB...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `forward`

Occurrences: 14

Context: ...=torch.long), persistent=False         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_dummy_bert.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...              )             attention_mask = self.get_extended_attention_mask(attention_mask, input_shape)          if encoder_...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...config)         self.config = config         self.gradient_checkpointing = False          self.embeddings = DummyBertEmbed...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `heads_to_prune`

Occurrences: 3

Context: ...rd_embeddings = value      def _prune_heads(self, heads_to_prune):         """         Prunes heads of the model. ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `hidden_states`

Occurrences: 56

Context: ...layer_idx      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...  module.weight.normal_(mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          config=self.config,                     input_embeds=embedding_output,                     attention_m...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `input_shape`

Occurrences: 19

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `inputs_embeds`

Occurrences: 18

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...  )                 encoder_attention_mask = self.invert_attention_mask(encoder_attention_mask)          return attention...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `is_causal`

Occurrences: 13

Context: ...ention(nn.Module):     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__(...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...__(self, config, is_causal=False, layer_idx=None, is_cross_attention=False):         super().__init__()         self.i...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `is_decoder`

Occurrences: 11

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder         self.is_causal = is_c...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, is_torch_flex_attn_available from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = past_key_value.is_updated.get(self.layer_idx) i...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `key_layer`

Occurrences: 9

Context: ...ates).view(*hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(*hidden_shape).tra...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...z, tgt_len, -1, self.attention_head_size)         kv_input_shape = (bsz, src_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `layer_idx`

Occurrences: 21

Context: ...:     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...OutputWithPastAndCrossAttentions]:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `layer_num`

Occurrences: 1

Context: ...unes heads of the model. heads_to_prune: dict of {layer_num: list of heads to prune in this layer} See base  ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttention_output = cross_attention_output          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 3

Context: ...):     from ...integrations.flex_attention import make_flex_block_causal_mask   class DummyBertEmbeddings(nn.Module):     """Co...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ... Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import create_causal_mask from ...modeling_attn_m...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_at...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...mask, _prepare_4d_attention_mask_for_sdpa from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions,...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eModelOutputWithPoolingAndCrossAttentions from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `modular_dummy_bert`

Occurrences: 2

Context: ...ally generated from examples/modular-transformers/modular_dummy_bert.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 16

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...tLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])      def forward(         self,         hidden...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `past_key_value`

Occurrences: 23

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_value: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `past_key_values`

Occurrences: 18

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         use_cache: Optio...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if input...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             past_key_values=encode...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `position_ids`

Occurrences: 16

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `prune_heads`

Occurrences: 2

Context: ...onfig)         self.pruned_heads = set()      def prune_heads(self, heads):         if len(heads) == 0:        ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `prune_linear_layer`

Occurrences: 5

Context: ...ing_to_forward, find_pruneable_heads_and_indices, prune_linear_layer from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `pruned_heads`

Occurrences: 4

Context: ...output = DummyBertSelfOutput(config)         self.pruned_heads = set()      def prune_heads(self, heads):       ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_forward, find_pruneable_...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...src_len = encoder_hidden_states.shape[1]          q_input_shape = (bsz, tgt_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...ention_head_size)          # get all proj         query_layer = self.query(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `query_length`

Occurrences: 1

Context: ...  encoder_attention_mask,                         query_length=input_shape[-1],                         is_causa...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_dummy_bert.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...          current_past_key_value = past_key_value.self_attention_cache              # save all key/value_layer to cache ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `self_attention_output`

Occurrences: 3

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         self_attention_output, _ = self.attention(             hidden_states,  ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `seq_len`

Occurrences: 4

Context: ...implementation == "sdpa":                 # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]           ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = DummyBertAttention(c...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_ids is None:  ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...tion_ids,             **kwargs,         )         sequence_output = encoder_outputs.last_hidden_state         poole...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = encoder_hidden_states.shape[1]          q_input...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `src_seq_len`

Occurrences: 4

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]                 attention_mask = _prepare_4d_att...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...rtConfig     base_model_prefix = "dummy_bert"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `tgt_len`

Occurrences: 5

Context: ...r]:         # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = enco...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `tgt_seq_len`

Occurrences: 4

Context: ...pa":                 # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]                 attention_mask = _p...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `token_type_ids`

Occurrences: 13

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `torch`

Occurrences: 77

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨 from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `value_layer`

Occurrences: 10

Context: ...ates).view(*hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_dummy_bert.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_dummy_bert.py_docs.md)

