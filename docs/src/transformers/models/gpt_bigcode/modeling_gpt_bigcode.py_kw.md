# Keywords: modeling_gpt_bigcode.py

**File**: `src/transformers/models/gpt_bigcode/modeling_gpt_bigcode.py`
**Keywords extracted**: 192

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import (     auto_...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...ds`.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Seque...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 2

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...forward(self, hidden_states: Optional[tuple[torch.FloatTensor]]) -> torch.FloatTensor:         hidden_states = ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeAttention`

Occurrences: 5

Context: ...s()      return attn_output, attn_weights   class GPTBigCodeAttention(nn.Module):     def __init__(self, config, is_cro...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeBlock`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class GPTBigCodeBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeConfig`

Occurrences: 2

Context: ...logging, ) from .configuration_gpt_bigcode import GPTBigCodeConfig   if is_flash_attn_available():     pass   logger...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeForCausalLM`

Occurrences: 2

Context: ...ied to the input     embeddings).     """ ) class GPTBigCodeForCausalLM(GPTBigCodePreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`GPTBigCodeForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class GPTBigCodeForTokenClassification(GPTBigCodePreTrainedModel):     def __init__(self...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeMLP`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class GPTBigCodeMLP(nn.Module):     def __init__(self, intermediate_s...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodeModel`

Occurrences: 5

Context: ...ig.n_layer)             )   @auto_docstring class GPTBigCodeModel(GPTBigCodePreTrainedModel):     def __init__(self...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `GPTBigCodePreTrainedModel`

Occurrences: 6

Context: ...hidden_states,) + outputs   @auto_docstring class GPTBigCodePreTrainedModel(PreTrainedModel):     config: GPTBigCodeConfig   ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...oding=utf-8 # Copyright 2023 The Bigcode team and HuggingFace Inc. team. # Licensed under the Apache License, V...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...None else 4 * hidden_size          self.ln_1 = nn.LayerNorm(hidden_size, eps=config.layer_norm_epsilon)      ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([GPTBigCodeBlock(config, layer_idx=i) for i in ra...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...       if self.multi_query:                 raise NotImplementedError("Multi-Query Attention not supported for cross_at...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `Optional`

Occurrences: 69

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...utils import (     auto_docstring,     ca...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 8

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch GPTBigCode model."""  import math from collection...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...tions,     CausalLMOutputWithCrossAttentions,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ntions,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...lf.num_heads != self.embed_dim:             raise ValueError(                 f"`embed_dim` must be divisible ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...s   class GPTBigCodeAttention(nn.Module):     def __init__(self, config, is_cross_attention=False, layer_idx...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...(*inputs, **kwargs)      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...size, embed_dim)         self.act = ACT2FN[config.activation_function]         self.dropout = nn.Dropout(config.resid_p...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `add_cross_attention`

Occurrences: 5

Context: ...eps=config.layer_norm_epsilon)          if config.add_cross_attention:             if config.multi_query:              ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...self.config.add_cross_attention else None         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ... input_shape + (hidden_states.size(-1),)          all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...r_past.is_updated[self.layer_idx] = True          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `attn_dropout`

Occurrences: 2

Context: ...ear(self.embed_dim, self.embed_dim)          self.attn_dropout = config.attn_pdrop         self.resid_dropout = ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `attn_outputs`

Occurrences: 3

Context: ... hidden_states = self.ln_1(hidden_states)         attn_outputs = self.attn(             hidden_states,          ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `attn_pdrop`

Occurrences: 3

Context: ....attention_softmax_in_fp32         )         self.attn_pdrop = config.attn_pdrop          if self.is_cross_att...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...TIONS, PreTrainedModel from ...utils import (     auto_docstring,     can_return_tuple,     logging, ) from .confi...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: GPTBigCodeConfig     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ...r"""         input_ids (`torch.Tensor` of shape `(batch_size, input_ids_length)`):             `input_ids_leng...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `c_attn`

Occurrences: 5

Context: ...supported for cross_attention")              self.c_attn = nn.Linear(self.embed_dim, 2 * self.embed_dim)  ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `c_fc`

Occurrences: 2

Context: ...      embed_dim = config.hidden_size         self.c_fc = nn.Linear(embed_dim, intermediate_size)        ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `c_proj`

Occurrences: 5

Context: ..., self.embed_dim + 2 * self.kv_dim)          self.c_proj = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `cache`

Occurrences: 2

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = layer_...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `cache_position`

Occurrences: 21

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.Tensor] = None,         **kwargs,...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...el from ...utils import (     auto_docstring,     can_return_tuple,     logging, ) from .configuration_gpt_bigcode i...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `classifier_dropout`

Occurrences: 7

Context: ...TBigCodeModel(config)         if hasattr(config, "classifier_dropout") and config.classifier_dropout is not None:     ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ..."""PyTorch GPTBigCode model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `configuration_gpt_bigcode`

Occurrences: 1

Context: ...tring,     can_return_tuple,     logging, ) from .configuration_gpt_bigcode import GPTBigCodeConfig   if is_flash_attn_availa...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import is_...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `cross_attention`

Occurrences: 1

Context: ...tedError("Multi-Query Attention not supported for cross_attention")              self.c_attn = nn.Linear(self.embed...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...                curr_past_key_values = layer_past.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...None and is_updated:                 # reuse k,v, cross_attentions                 key = curr_past_key_values.layers...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `cross_attn_outputs`

Occurrences: 3

Context: ...s = self.ln_cross_attn(hidden_states)             cross_attn_outputs = self.crossattention(                 hidden_sta...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = layer_past.cross_attention_cache               ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ross_attentions,         )   @auto_docstring(     custom_intro="""     The GPT_BIGCODE Model transformer with a ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `embd_pdrop`

Occurrences: 1

Context: ...embed_dim)          self.drop = nn.Dropout(config.embd_pdrop)         self.h = nn.ModuleList([GPTBigCodeBlock(...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `embed_dim`

Occurrences: 23

Context: ...elf.multi_query = config.multi_query         self.embed_dim = config.hidden_size         self.num_heads = con...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `encoder_attention_mask`

Occurrences: 21

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         use_cache...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `encoder_hidden_states`

Occurrences: 13

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `feed_forward_hidden_states`

Occurrences: 2

Context: ... hidden_states = self.ln_2(hidden_states)         feed_forward_hidden_states = self.mlp(hidden_states)         hidden_states =...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `forward`

Occurrences: 8

Context: ...dropout = nn.Dropout(config.resid_pdrop)      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.wte      def set_input...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ash_attn_available():     pass   logger = logging.get_logger(__name__)   # Fused kernels # Use separate functi...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `get_seq_length`

Occurrences: 5

Context: ...lues` is `None` else             `past_key_values.get_seq_length()` (`sequence_length` of input past key value sta...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `gpt_model`

Occurrences: 1

Context: ...b.com/NVIDIA/Megatron-LM/blob/main/megatron/model/gpt_model.py             init.normal_(                 modu...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ....bool)), persistent=False         )          self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `head_dim`

Occurrences: 15

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `hidden_dropout`

Occurrences: 3

Context: ....classifier_dropout         elif hasattr(config, "hidden_dropout") and config.hidden_dropout is not None:         ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `hidden_size`

Occurrences: 10

Context: ...onfig.multi_query         self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_hea...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `hidden_states`

Occurrences: 69

Context: ...l.softmax(x, dim=-1)     return x   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `initialization`

Occurrences: 3

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...  module.c_proj.weight, mean=0.0, std=self.config.initializer_range / math.sqrt(2 * self.config.n_layer)             ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `inner_dim`

Occurrences: 2

Context: ...    hidden_size = config.hidden_size         self.inner_dim = config.n_inner if config.n_inner is not None el...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `input_dtype`

Occurrences: 4

Context: ..., scale: float, softmax_dtype: torch.dtype ):     input_dtype = x.dtype     x = x.to(softmax_dtype) * scale    ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `input_ids`

Occurrences: 35

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `input_ids_length`

Occurrences: 9

Context: ... input_ids (`torch.Tensor` of shape `(batch_size, input_ids_length)`):             `input_ids_length` = `sequence_le...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `input_shape`

Occurrences: 9

Context: ...ensor], tuple[torch.Tensor, ...]],     ]:         input_shape = hidden_states.shape[:-1]          if layer_past...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `inputs_embeds`

Occurrences: 27

Context: ...ition_ids: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         encoder_h...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ... GPTBigCodeMLP(nn.Module):     def __init__(self, intermediate_size, config):         super().__init__()         embe...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...    self.split_size = self.embed_dim         self.is_causal = True          if self.head_dim * self.num_heads...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `is_cross_attention`

Occurrences: 11

Context: ...ention(nn.Module):     def __init__(self, config, is_cross_attention=False, layer_idx=None):         super().__init__(...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `is_flash_attn_available`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import is_flash_attn_available from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...layer_past, EncoderDecoderCache):                 is_updated = layer_past.is_updated.get(self.layer_idx)      ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `key_states`

Occurrences: 3

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `kv_dim`

Occurrences: 4

Context: ...self.multi_query else self.num_heads         self.kv_dim = self.kv_heads * self.head_dim         self.num_...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `kv_heads`

Occurrences: 3

Context: ...m = self.embed_dim // self.num_heads         self.kv_heads = 1 if self.multi_query else self.num_heads      ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ... __init__(self, config, is_cross_attention=False, layer_idx=None):         super().__init__()         self.co...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ... self.ln_1 = nn.LayerNorm(hidden_size, eps=config.layer_norm_epsilon)          self.attn = GPTBigCodeAttention(config,...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `layer_past`

Occurrences: 14

Context: ...elf,         hidden_states: torch.Tensor,         layer_past: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.wte.weight"}      def __ini...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `ln_cross_attn`

Occurrences: 2

Context: ...tion=True, layer_idx=layer_idx)              self.ln_cross_attn = nn.LayerNorm(hidden_size, eps=config.layer_norm...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `ln_f`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.ln_f = nn.LayerNorm(self.embed_dim, eps=config.layer_n...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `loss_fct`

Occurrences: 9

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `mask_value`

Occurrences: 5

Context: ...softmax(     x: torch.Tensor, mask: torch.Tensor, mask_value: torch.Tensor, scale: float, softmax_dtype: torch...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `masked_softmax`

Occurrences: 1

Context: ...input_dtype)     return x   @torch.jit.script def masked_softmax(x: torch.Tensor, mask: torch.Tensor, mask_value: ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `math`

Occurrences: 2

Context: ... License. """PyTorch GPTBigCode model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...embed_dim)         self.wpe = nn.Embedding(config.max_position_embeddings, self.embed_dim)          self.drop = nn.Dropout(...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `max_positions`

Occurrences: 3

Context: ...mbed_dim, eps=config.layer_norm_epsilon)          max_positions = config.max_position_embeddings         self.reg...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import is_flash_attn_available from ...modeling_l...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tion_utils import is_flash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...putWithPast,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `multi_query`

Occurrences: 9

Context: ...nfig          self.mask_value = None         self.multi_query = config.multi_query         self.embed_dim = con...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `n_embd`

Occurrences: 2

Context: ...l(config)         self.lm_head = nn.Linear(config.n_embd, config.vocab_size, bias=False)          # Initia...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `n_inner`

Occurrences: 2

Context: ...onfig.hidden_size         self.inner_dim = config.n_inner if config.n_inner is not None else 4 * hidden_siz...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `n_layer`

Occurrences: 1

Context: ...fig.initializer_range / math.sqrt(2 * self.config.n_layer)             )   @auto_docstring class GPTBigCode...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...rn x   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...turn self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_embeddings      @can_ret...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...  super().__init__(*inputs, **kwargs)      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ... self.embed_dim = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...eBlock(config, layer_idx=i) for i in range(config.num_hidden_layers)])         self.ln_f = nn.LayerNorm(self.embed_di...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `num_key_value_heads`

Occurrences: 4

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `num_labels`

Occurrences: 17

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.transformer = GP...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `output_attentions`

Occurrences: 25

Context: ...       use_cache: Optional[bool] = False,         output_attentions: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `output_attn`

Occurrences: 1

Context: ...       )         attn_output = attn_outputs[0]  # output_attn: a, present, (attentions)         outputs = attn_...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `output_hidden_states`

Occurrences: 17

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ... hidden_states = self.drop(hidden_states)         output_shape = input_shape + (hidden_states.size(-1),)        ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...to know the position of the last token. If a     `pad_token_id` is defined in the configuration, it finds the la...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `past_key_values`

Occurrences: 36

Context: ...BigCodeBlock"]     _skip_keys_device_placement = "past_key_values"     _supports_flash_attn = True     _supports_sd...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `position_embeds`

Occurrences: 2

Context: ...           encoder_attention_mask = None          position_embeds = self.wpe(position_ids)         hidden_states = ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `position_ids`

Occurrences: 15

Context: ..._type_ids: Optional[torch.Tensor] = None,         position_ids: Optional[torch.Tensor] = None,         inputs_em...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...els.to(logits.device)              if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `q_attn`

Occurrences: 4

Context: ...f.embed_dim, 2 * self.embed_dim)             self.q_attn = nn.Linear(self.embed_dim, self.embed_dim)      ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...ons = config.max_position_embeddings         self.register_buffer(             "bias", torch.tril(torch.ones((max_p...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ....functional.softmax(x, dim=-1)     return x   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `resid_dropout`

Occurrences: 2

Context: ...elf.attn_dropout = config.attn_pdrop         self.resid_dropout = nn.Dropout(config.resid_pdrop)      def forward...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `resid_pdrop`

Occurrences: 2

Context: ...op         self.resid_dropout = nn.Dropout(config.resid_pdrop)      def forward(         self,         hidden_s...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `return_dict`

Occurrences: 25

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `scale_attn_weights`

Occurrences: 3

Context: ..." {self.num_heads})."             )          self.scale_attn_weights = config.scale_attn_weights         self.scaling ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...                curr_past_key_values = layer_past.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... to make broadcastable to [batch_size, num_heads, seq_length, seq_length]             if (                 sel...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ..._ids_length)`):             `input_ids_length` = `sequence_length` if `past_key_values` is `None` else             ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...mbeddings(self):         return self.wte      def set_input_embeddings(self, new_embeddings):         self.wte = new_emb...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `softmax_dtype`

Occurrences: 4

Context: ...h.Tensor, mask_value: torch.Tensor, scale: float, softmax_dtype: torch.dtype ):     input_dtype = x.dtype     x =...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `split_size`

Occurrences: 1

Context: ...ps = self.num_heads // self.kv_heads         self.split_size = self.embed_dim         self.is_causal = True   ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...eConfig     base_model_prefix = "transformer"     supports_gradient_checkpointing = True     _no_split_modules = ["GPTBigCodeBlock"...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `token_type_embeds`

Occurrences: 2

Context: ...en_type_ids.view(-1, input_shape[-1])             token_type_embeds = self.wte(token_type_ids)             hidden_sta...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `token_type_ids`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         token_type_ids: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `torch`

Occurrences: 101

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `transformer_outputs`

Occurrences: 18

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `transformers.models.gpt2.modeling_gpt2.GPT2MLP.forward`

Occurrences: 1

Context: ...nn.Dropout(config.resid_pdrop)      # Copied from transformers.models.gpt2.modeling_gpt2.GPT2MLP.forward     def forward(self, hidden_states: Optional[tup...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `upcast_masked_softmax`

Occurrences: 1

Context: ...thout writing 32 functions? @torch.jit.script def upcast_masked_softmax(     x: torch.Tensor, mask: torch.Tensor, mask_va...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `upcast_softmax`

Occurrences: 1

Context: ...input_dtype)     return x   @torch.jit.script def upcast_softmax(x: torch.Tensor, scale: float, softmax_dtype: tor...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `use_cache`

Occurrences: 21

Context: ...tion_mask: Optional[torch.Tensor] = None,         use_cache: Optional[bool] = False,         output_attention...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...dden_size          self.wte = nn.Embedding(config.vocab_size, self.embed_dim)         self.wpe = nn.Embedding(...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...       last_non_pad_token = -1             logger.warning_once(                 f"{self.__class__.__name__} will...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

### `with`

Occurrences: 8

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_gpt_bigcode.py_docs.md)

