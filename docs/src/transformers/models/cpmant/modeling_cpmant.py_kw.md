# Keywords: modeling_cpmant.py

**File**: `src/transformers/models/cpmant/modeling_cpmant.py`
**Keywords extracted**: 170

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_cpmant.py_docs.md)

### `AssertionError`

Occurrences: 4

Context: ...ates.size(-1) != self.dim_norm:             raise AssertionError("hidden_states.size(-1) != self.dim_norm")       ...

[View in documentation](modeling_cpmant.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...t GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_utils im...

[View in documentation](modeling_cpmant.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->CPMAnt class CpmAntIntermediate(nn.Mod...

[View in documentation](modeling_cpmant.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->CPMAnt class CpmAntOutput(nn.Module): ...

[View in documentation](modeling_cpmant.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...n_kv: torch.Tensor,         attention_mask: torch.BoolTensor,         position_bias: torch.Tensor,         out...

[View in documentation](modeling_cpmant.py_docs.md)

### `CPMAntTokenizer`

Occurrences: 4

Context: ...ary.              Indices can be obtained using [`CPMAntTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_cpmant.py_docs.md)

### `Cache`

Occurrences: 11

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntAttention`

Occurrences: 2

Context: ... self.weight         return hidden_states   class CpmAntAttention(nn.Module):     def __init__(self, config: CpmAnt...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntConfig`

Occurrences: 13

Context: ...string, logging from .configuration_cpmant import CpmAntConfig   logger = logging.get_logger(__name__)   class C...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntDenseGatedACT`

Occurrences: 2

Context: ...       return hidden_states, attn_weights   class CpmAntDenseGatedACT(nn.Module):     def __init__(self, config: CpmAnt...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntEncoder`

Occurrences: 2

Context: ...       return hidden_states, attn_weights   class CpmAntEncoder(nn.Module):     def __init__(self, config: CpmAnt...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntFFNBlock`

Occurrences: 2

Context: ...den_states)          return hidden_states   class CpmAntFFNBlock(nn.Module):     def __init__(self, config: CpmAnt...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntFeedForward`

Occurrences: 2

Context: ...idden_states         return hidden_states   class CpmAntFeedForward(nn.Module):     def __init__(self, config: CpmAnt...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntForCausalLM`

Occurrences: 5

Context: ...ts tied to the input embeddings).     """ ) class CpmAntForCausalLM(CpmAntPreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntIntermediate`

Occurrences: 1

Context: ...ing_bert.BertIntermediate with Bert->CPMAnt class CpmAntIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntLayerNorm`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class CpmAntLayerNorm(nn.Module):     """     We use Root Mean Square (...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntModel`

Occurrences: 3

Context: ...std=self.config.init_std)   @auto_docstring class CpmAntModel(CpmAntPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntOutput`

Occurrences: 1

Context: ....modeling_bert.BertOutput with Bert->CPMAnt class CpmAntOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class CpmAntPreTrainedModel(PreTrainedModel):     config: CpmAntConfig     ba...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntSegmentPositionEmbedding`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class CpmAntSegmentPositionEmbedding(nn.Module):     def __init__(self, config: CpmAnt...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntSelfAttentionBlock`

Occurrences: 2

Context: ...core)          return score, attn_weights   class CpmAntSelfAttentionBlock(nn.Module):     def __init__(self, config: CpmAnt...

[View in documentation](modeling_cpmant.py_docs.md)

### `CpmAntTransformerBlock`

Occurrences: 2

Context: ...es + outputs         return hidden_states   class CpmAntTransformerBlock(nn.Module):     def __init__(self, config: CpmAnt...

[View in documentation](modeling_cpmant.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...al as F from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_cpmant.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_cpmant.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_cpmant.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...g=utf-8 # Copyright 2022 The OpenBMB Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_cpmant.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...termediate_size, config.hidden_size)         self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_cpmant.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...config.num_hidden_layers         self.layers = nn.ModuleList([CpmAntTransformerBlock(config, layer_idx=i) for ...

[View in documentation](modeling_cpmant.py_docs.md)

### `Optional`

Occurrences: 36

Context: ...PyTorch CPMAnt"""  import math from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_cpmant.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...salLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_cpmant.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ... can be obtained using [`CPMAntTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_cpmant.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch CPMAnt"""  import math from typing import Optiona...

[View in documentation](modeling_cpmant.py_docs.md)

### `__init__`

Occurrences: 26

Context: .../papers/1910.07467 for details."     """      def __init__(self, config: CpmAntConfig):         super().__in...

[View in documentation](modeling_cpmant.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...l_prefix = "cpmant"      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_cpmant.py_docs.md)

### `_position_bucket`

Occurrences: 2

Context: ...en_k)             absolute_position_bucket = self._position_bucket(                 torch.arange(keylen, dtype=torch...

[View in documentation](modeling_cpmant.py_docs.md)

### `_prepare_attention_mask`

Occurrences: 2

Context: ...       self.input_embedding = embeddings      def _prepare_attention_mask(self, input_ids, span, context, length):         ...

[View in documentation](modeling_cpmant.py_docs.md)

### `_segment_relative_position_bucket`

Occurrences: 2

Context: ... -1)              relative_position_bucket = self._segment_relative_position_bucket(query_segment, key_segment)             relative_...

[View in documentation](modeling_cpmant.py_docs.md)

### `absolute_position_bucket`

Occurrences: 2

Context: ...              # (batch, len_q, len_k)             absolute_position_bucket = self._position_bucket(                 torch.ar...

[View in documentation](modeling_cpmant.py_docs.md)

### `all_attentions`

Occurrences: 6

Context: ...h:, :]          hidden_states, all_hidden_states, all_attentions = self.encoder(             hidden_states,       ...

[View in documentation](modeling_cpmant.py_docs.md)

### `all_hidden_states`

Occurrences: 10

Context: ...     (see `past_key_values`).         """         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_cpmant.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_cpmant.py_docs.md)

### `attention_mask`

Occurrences: 25

Context: ....Tensor,         hidden_kv: torch.Tensor,         attention_mask: torch.BoolTensor,         position_bias: torch.T...

[View in documentation](modeling_cpmant.py_docs.md)

### `attention_out`

Occurrences: 2

Context: ..._heads * self.dim_head, bias=False)          self.attention_out = nn.Linear(self.num_heads * self.dim_head, self....

[View in documentation](modeling_cpmant.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...      )         if output_attentions:             attn_weights = score         else:             attn_weights = ...

[View in documentation](modeling_cpmant.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_cpmant import CpmAnt...

[View in documentation](modeling_cpmant.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: CpmAntConfig     base_model_prefix = "cpmant"      @torch.no_grad()     def _init_we...

[View in documentation](modeling_cpmant.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...**input_ids)         >>> output_texts = tokenizer.batch_decode(outputs)         >>> print(output_texts)         ...

[View in documentation](modeling_cpmant.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...     (see `past_key_values`).         """         batch_size = hidden_q.size(0)         len_q = hidden_q.size(...

[View in documentation](modeling_cpmant.py_docs.md)

### `cache_position`

Occurrences: 13

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.Tensor] = None,     ):         ""...

[View in documentation](modeling_cpmant.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_cpmant.py_docs.md)

### `configuration_cpmant`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_cpmant import CpmAntConfig   logger = logging.get_logger...

[View in documentation](modeling_cpmant.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...=all_attentions,         )   @auto_docstring(     custom_intro="""     The CPMAnt Model with a language modeling...

[View in documentation](modeling_cpmant.py_docs.md)

### `dim_ff`

Occurrences: 3

Context: ...  self.w_0 = nn.Linear(config.hidden_size, config.dim_ff, bias=False)         self.w_1 = nn.Linear(config....

[View in documentation](modeling_cpmant.py_docs.md)

### `dim_head`

Occurrences: 16

Context: ...m_heads = config.num_attention_heads         self.dim_head = config.dim_head         self.layer_idx = layer_...

[View in documentation](modeling_cpmant.py_docs.md)

### `dim_in`

Occurrences: 3

Context: ...states (`torch.Tensor` of shape `(batch, seq_len, dim_in)`)         """         if hidden_states.size(-1) ...

[View in documentation](modeling_cpmant.py_docs.md)

### `dim_model`

Occurrences: 11

Context: ...dx=None):         super().__init__()         self.dim_model = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_cpmant.py_docs.md)

### `dim_norm`

Occurrences: 3

Context: ...t__()          self.eps = config.eps         self.dim_norm = config.hidden_size         self.weight = nn.Par...

[View in documentation](modeling_cpmant.py_docs.md)

### `dropout_p`

Occurrences: 8

Context: ...max = torch.nn.Softmax(dim=-1)          if config.dropout_p is not None:             self.dropout = torch.nn....

[View in documentation](modeling_cpmant.py_docs.md)

### `forward`

Occurrences: 14

Context: ...rameter(torch.empty(config.hidden_size))      def forward(self, hidden_states: torch.Tensor):         """  ...

[View in documentation](modeling_cpmant.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...= "今天天气不错，"         >>> model = CpmAntForCausalLM.from_pretrained("openbmb/cpm-ant-10b")         >>> tokenizer = CP...

[View in documentation](modeling_cpmant.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...    relative_position_if_large,             torch.full_like(relative_position_if_large, num_buckets - 1),    ...

[View in documentation](modeling_cpmant.py_docs.md)

### `gate_score`

Occurrences: 2

Context: ...e `(batch, seq_len, dim_in)`)         """         gate_score = self.act(self.w_0(hidden_states))         hidde...

[View in documentation](modeling_cpmant.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...fig.vocab_size          self.post_init()      def get_input_embeddings(self):         return self.input_embedding      d...

[View in documentation](modeling_cpmant.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_cpmant import CpmAntConfig   logger = logging.get_logger(__name__)   class CpmAntLayerNorm(nn.Module):    ...

[View in documentation](modeling_cpmant.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...lf.config)          past_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_cpmant.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_cpmant.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_cpmant.py_docs.md)

### `hidden_kv`

Occurrences: 5

Context: ...    self,         hidden_q: torch.Tensor,         hidden_kv: torch.Tensor,         attention_mask: torch.Bool...

[View in documentation](modeling_cpmant.py_docs.md)

### `hidden_q`

Occurrences: 5

Context: ...ut = None      def forward(         self,         hidden_q: torch.Tensor,         hidden_kv: torch.Tensor,  ...

[View in documentation](modeling_cpmant.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...f.eps = config.eps         self.dim_norm = config.hidden_size         self.weight = nn.Parameter(torch.empty(co...

[View in documentation](modeling_cpmant.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ...       new_hidden_states = ()                 for hidden_state in all_hidden_states:                     new_hid...

[View in documentation](modeling_cpmant.py_docs.md)

### `hidden_states`

Occurrences: 84

Context: ...empty(config.hidden_size))      def forward(self, hidden_states: torch.Tensor):         """         Args:        ...

[View in documentation](modeling_cpmant.py_docs.md)

### `init_std`

Occurrences: 1

Context: ...elative_attention_bias, mean=0.0, std=self.config.init_std)   @auto_docstring class CpmAntModel(CpmAntPreTra...

[View in documentation](modeling_cpmant.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_cpmant.py_docs.md)

### `input_embedding`

Occurrences: 8

Context: ...g.segment_types, config.hidden_size)         self.input_embedding = nn.Embedding(             config.vocab_size + c...

[View in documentation](modeling_cpmant.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ...embeddings      def _prepare_attention_mask(self, input_ids, span, context, length):         batch = input_id...

[View in documentation](modeling_cpmant.py_docs.md)

### `input_tensor`

Occurrences: 2

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_cpmant.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_cpmant.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_cpmant.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...ion)         max_exact = num_buckets // 2         is_small = relative_position < max_exact         relative_...

[View in documentation](modeling_cpmant.py_docs.md)

### `key_pos`

Occurrences: 8

Context: ...        )      def forward(         self,         key_pos: torch.Tensor,         query_pos: torch.Tensor,  ...

[View in documentation](modeling_cpmant.py_docs.md)

### `key_segment`

Occurrences: 10

Context: ....Tensor,         query_pos: torch.Tensor,         key_segment: torch.Tensor,         query_segment: torch.Tenso...

[View in documentation](modeling_cpmant.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...ch, len_k, dim_model)`)):                 Tensor *key_value* and *query* of shape `(batch, len_k, dim_model)`...

[View in documentation](modeling_cpmant.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_cpmant.py_docs.md)

### `layer_idx`

Occurrences: 11

Context: ...le):     def __init__(self, config: CpmAntConfig, layer_idx=None):         super().__init__()         self.di...

[View in documentation](modeling_cpmant.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_cpmant.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...all_hidden_states += (hidden_states,)             layer_outputs = layer(                 hidden_states,          ...

[View in documentation](modeling_cpmant.py_docs.md)

### `layernorm_before_attention`

Occurrences: 2

Context: ...dx=None):         super().__init__()         self.layernorm_before_attention = CpmAntLayerNorm(config)         self.self_atten...

[View in documentation](modeling_cpmant.py_docs.md)

### `layernorm_before_ffn`

Occurrences: 2

Context: ...tConfig):         super().__init__()         self.layernorm_before_ffn = CpmAntLayerNorm(config)         self.ffn = CpmA...

[View in documentation](modeling_cpmant.py_docs.md)

### `len_k`

Occurrences: 15

Context: ...      hidden_kv (`torch.Tensor` of shape `(batch, len_k, dim_model)`)):                 Tensor *key_value...

[View in documentation](modeling_cpmant.py_docs.md)

### `len_q`

Occurrences: 13

Context: ..."""         batch_size = hidden_q.size(0)         len_q = hidden_q.size(1)         len_k = hidden_kv.size...

[View in documentation](modeling_cpmant.py_docs.md)

### `len_seq`

Occurrences: 10

Context: ... attention_mask (`torch.Tensor` of shape `(batch, len_seq, len_seq)`):                 Avoid invalid areas ...

[View in documentation](modeling_cpmant.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "cpmant.input_embedding.weight"}      de...

[View in documentation](modeling_cpmant.py_docs.md)

### `ln_outputs`

Occurrences: 2

Context: ...es before feed forward layer.         """         ln_outputs = self.layernorm_before_ffn(hidden_states)       ...

[View in documentation](modeling_cpmant.py_docs.md)

### `logical_not`

Occurrences: 1

Context: ...t[:, None, :] | (             context[:, :, None].logical_not() & directional_mask_2d.view(1, seqlen, seqlen)  ...

[View in documentation](modeling_cpmant.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_cpmant.py_docs.md)

### `loss_func`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_func = CrossEntropyLoss()             loss = loss_func...

[View in documentation](modeling_cpmant.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...re = score + position_bias          score = torch.masked_fill(             score,             attention_mask.vi...

[View in documentation](modeling_cpmant.py_docs.md)

### `math`

Occurrences: 3

Context: ...s under the License. """PyTorch CPMAnt"""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_cpmant.py_docs.md)

### `max_distance`

Occurrences: 5

Context: ...s = config.position_bias_num_buckets         self.max_distance = config.position_bias_max_distance         self....

[View in documentation](modeling_cpmant.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...e_position = torch.abs(relative_position)         max_exact = num_buckets // 2         is_small = relative_po...

[View in documentation](modeling_cpmant.py_docs.md)

### `model_output`

Occurrences: 7

Context: ...ot None else self.config.use_return_dict          model_output = self.cpmant(             input_ids,            ...

[View in documentation](modeling_cpmant.py_docs.md)

### `modeling_bert`

Occurrences: 2

Context: ...lf_attns   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->CPMAnt class CpmAntIn...

[View in documentation](modeling_cpmant.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_cpmant.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_cpmant.py_docs.md)

### `new_attentions`

Occurrences: 3

Context: ...   if all_attentions is not None:                 new_attentions = ()                 for attention in all_attenti...

[View in documentation](modeling_cpmant.py_docs.md)

### `new_hidden_states`

Occurrences: 3

Context: ...if all_hidden_states is not None:                 new_hidden_states = ()                 for hidden_state in all_hidd...

[View in documentation](modeling_cpmant.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..._segment: torch.Tensor,     ):         with torch.no_grad():             batch = key_pos.size(0)           ...

[View in documentation](modeling_cpmant.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...onfig.hidden_size         self.num_heads = config.num_attention_heads         self.dim_head = config.dim_head         s...

[View in documentation](modeling_cpmant.py_docs.md)

### `num_buckets`

Occurrences: 10

Context: ...m_heads = config.num_attention_heads         self.num_buckets = config.position_bias_num_buckets         self.m...

[View in documentation](modeling_cpmant.py_docs.md)

### `num_heads`

Occurrences: 21

Context: ... self.dim_model = config.hidden_size         self.num_heads = config.num_attention_heads         self.dim_hea...

[View in documentation](modeling_cpmant.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...per().__init__()         self.num_layers = config.num_hidden_layers         self.layers = nn.ModuleList([CpmAntTransf...

[View in documentation](modeling_cpmant.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...tConfig):         super().__init__()         self.num_layers = config.num_hidden_layers         self.layers = ...

[View in documentation](modeling_cpmant.py_docs.md)

### `num_segments`

Occurrences: 2

Context: ... = config.position_bias_max_distance         self.num_segments = config.segment_types          self.relative_att...

[View in documentation](modeling_cpmant.py_docs.md)

### `old_dtype`

Occurrences: 2

Context: ...hidden_states.size(-1) != self.dim_norm")         old_dtype = hidden_states.dtype         variance = hidden_s...

[View in documentation](modeling_cpmant.py_docs.md)

### `output_attentions`

Occurrences: 24

Context: ...sor,         position_bias: torch.Tensor,         output_attentions: Optional[bool] = False,         past_key_values:...

[View in documentation](modeling_cpmant.py_docs.md)

### `output_hidden_states`

Occurrences: 13

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         past_key_values: ...

[View in documentation](modeling_cpmant.py_docs.md)

### `output_layernorm`

Occurrences: 2

Context: ...) for i in range(self.num_layers)])          self.output_layernorm = CpmAntLayerNorm(config)      def forward(      ...

[View in documentation](modeling_cpmant.py_docs.md)

### `output_texts`

Occurrences: 2

Context: ...outputs = model.generate(**input_ids)         >>> output_texts = tokenizer.batch_decode(outputs)         >>> pri...

[View in documentation](modeling_cpmant.py_docs.md)

### `past_key_values`

Occurrences: 36

Context: ...utput_attentions: Optional[bool] = False,         past_key_values: Optional[Cache] = None,         use_cache: Optio...

[View in documentation](modeling_cpmant.py_docs.md)

### `past_length`

Occurrences: 6

Context: ...alues = DynamicCache(config=self.config)          past_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_cpmant.py_docs.md)

### `position_bias`

Occurrences: 19

Context: ...        attention_mask: torch.BoolTensor,         position_bias: torch.Tensor,         output_attentions: Optiona...

[View in documentation](modeling_cpmant.py_docs.md)

### `position_bias_max_distance`

Occurrences: 1

Context: ...as_num_buckets         self.max_distance = config.position_bias_max_distance         self.num_segments = config.segment_types ...

[View in documentation](modeling_cpmant.py_docs.md)

### `position_bias_num_buckets`

Occurrences: 2

Context: ...attention_heads         self.num_buckets = config.position_bias_num_buckets         self.max_distance = config.position_bias_...

[View in documentation](modeling_cpmant.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...self.vocab_size = config.vocab_size          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_cpmant.py_docs.md)

### `project_k`

Occurrences: 2

Context: ...m_heads * self.dim_head, bias=False)         self.project_k = nn.Linear(self.dim_model, self.num_heads * self...

[View in documentation](modeling_cpmant.py_docs.md)

### `project_q`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.project_q = nn.Linear(self.dim_model, self.num_heads * self...

[View in documentation](modeling_cpmant.py_docs.md)

### `project_v`

Occurrences: 2

Context: ...m_heads * self.dim_head, bias=False)         self.project_v = nn.Linear(self.dim_model, self.num_heads * self...

[View in documentation](modeling_cpmant.py_docs.md)

### `prompt_length`

Occurrences: 13

Context: ... config.vocab_size + config.prompt_types * config.prompt_length, config.hidden_size         )         self.positi...

[View in documentation](modeling_cpmant.py_docs.md)

### `prompt_types`

Occurrences: 2

Context: ...Embedding(             config.vocab_size + config.prompt_types * config.prompt_length, config.hidden_size       ...

[View in documentation](modeling_cpmant.py_docs.md)

### `query_pos`

Occurrences: 7

Context: ...     self,         key_pos: torch.Tensor,         query_pos: torch.Tensor,         key_segment: torch.Tensor,...

[View in documentation](modeling_cpmant.py_docs.md)

### `query_segment`

Occurrences: 11

Context: ...ensor,         key_segment: torch.Tensor,         query_segment: torch.Tensor,     ):         with torch.no_grad(...

[View in documentation](modeling_cpmant.py_docs.md)

### `relative_attention_bias`

Occurrences: 3

Context: ...num_segments = config.segment_types          self.relative_attention_bias = nn.Parameter(             torch.empty(         ...

[View in documentation](modeling_cpmant.py_docs.md)

### `relative_buckets`

Occurrences: 4

Context: ...ition, num_buckets=32, max_distance=128):         relative_buckets = 0         # always bidirectional in CPMAnt     ...

[View in documentation](modeling_cpmant.py_docs.md)

### `relative_position`

Occurrences: 7

Context: ...nts + key_segment      def _position_bucket(self, relative_position, num_buckets=32, max_distance=128):         relat...

[View in documentation](modeling_cpmant.py_docs.md)

### `relative_position_bucket`

Occurrences: 8

Context: ...ry_segment.view(batch, querylen, -1)              relative_position_bucket = self._segment_relative_position_bucket(query_se...

[View in documentation](modeling_cpmant.py_docs.md)

### `relative_position_if_large`

Occurrences: 5

Context: ... is_small = relative_position < max_exact         relative_position_if_large = max_exact + (             torch.log(relative_po...

[View in documentation](modeling_cpmant.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...        use_cache: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_cpmant.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...nt-10b")         >>> input_ids = tokenizer(texts, return_tensors="pt")         >>> outputs = model.generate(**inpu...

[View in documentation](modeling_cpmant.py_docs.md)

### `scalar_tensor`

Occurrences: 2

Context: ... len_k) == torch.tensor(False),             torch.scalar_tensor(float("-inf"), device=score.device, dtype=score.d...

[View in documentation](modeling_cpmant.py_docs.md)

### `segment_embedding`

Occurrences: 2

Context: ...self.encoder = CpmAntEncoder(config)         self.segment_embedding = nn.Embedding(config.segment_types, config.hidde...

[View in documentation](modeling_cpmant.py_docs.md)

### `segment_states`

Occurrences: 4

Context: ..._states = self.input_embedding(input_ids)         segment_states = self.segment_embedding(segment)         if past...

[View in documentation](modeling_cpmant.py_docs.md)

### `segment_types`

Occurrences: 4

Context: ...s_max_distance         self.num_segments = config.segment_types          self.relative_attention_bias = nn.Parame...

[View in documentation](modeling_cpmant.py_docs.md)

### `self_att`

Occurrences: 2

Context: ...dx=None):         super().__init__()         self.self_att = CpmAntSelfAttentionBlock(config, layer_idx=laye...

[View in documentation](modeling_cpmant.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ..._attention = CpmAntLayerNorm(config)         self.self_attention = CpmAntAttention(config, layer_idx=layer_idx)   ...

[View in documentation](modeling_cpmant.py_docs.md)

### `seq_len`

Occurrences: 15

Context: ...  hidden_states (`torch.Tensor` of shape `(batch, seq_len, dim_in)`)         """         if hidden_states.s...

[View in documentation](modeling_cpmant.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...   ),             dim=1,         )         batch, seq_length = input_ids.size()         segment = torch.cat((t...

[View in documentation](modeling_cpmant.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...    labels (`torch.Tensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_cpmant.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...lf):         return self.input_embedding      def set_input_embeddings(self, embeddings, **kwargs):         self.input_e...

[View in documentation](modeling_cpmant.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...]         # Only compute necessary logits         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_cpmant.py_docs.md)

### `torch`

Occurrences: 110

Context: ...t math from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_cpmant.py_docs.md)

### `torch.nn`

Occurrences: 8

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn from torch.n...

[View in documentation](modeling_cpmant.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn from torch.nn import Cr...

[View in documentation](modeling_cpmant.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...all_hidden_states, all_self_attns   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with B...

[View in documentation](modeling_cpmant.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...all_hidden_states, all_self_attns   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->CPMAnt class CpmAntIntermediate(nn.Mod...

[View in documentation](modeling_cpmant.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...)         return relative_buckets   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->CPMAnt class CpmAntOutput(nn.Module): ...

[View in documentation](modeling_cpmant.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. """PyTorch CPMAnt"""  import math from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_cpmant.py_docs.md)

### `use_cache`

Occurrences: 22

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_cpmant.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         use_cache = use_cache if use_cache is not...

[View in documentation](modeling_cpmant.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...nput_embedding = nn.Embedding(             config.vocab_size + config.prompt_types * config.prompt_length, con...

[View in documentation](modeling_cpmant.py_docs.md)

### `w_in`

Occurrences: 2

Context: ...tConfig):         super().__init__()         self.w_in = CpmAntDenseGatedACT(config)         if config.d...

[View in documentation](modeling_cpmant.py_docs.md)

### `w_out`

Occurrences: 2

Context: ...se:             self.dropout = None          self.w_out = nn.Linear(config.dim_ff, config.hidden_size, bi...

[View in documentation](modeling_cpmant.py_docs.md)

