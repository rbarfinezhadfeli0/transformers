# Keywords: modeling_open_llama.py

**File**: `src/transformers/models/deprecated/open_llama/modeling_open_llama.py`
**Keywords extracted**: 206

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...nitialization as init from ....activations import ACT2FN from ....cache_utils import Cache from ....modeli...

[View in documentation](modeling_open_llama.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ... it.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_open_llama.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from .... import init...

[View in documentation](modeling_open_llama.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...eckpointingLayer from ....modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutput...

[View in documentation](modeling_open_llama.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...vations import ACT2FN from ....cache_utils import Cache from ....modeling_attn_mask_utils import _prepare...

[View in documentation](modeling_open_llama.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from .... import initialization as init...

[View in documentation](modeling_open_llama.py_docs.md)

### `FloatTensor`

Occurrences: 12

Context: ...che: Optional[bool] = False,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_open_llama.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...al_attention_mask from ....modeling_layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutputW...

[View in documentation](modeling_open_llama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2023 EleutherAI and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modeling_open_llama.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... try:     from xformers import ops as xops except ImportError:     xops = None   _CONFIG_FOR_DOC = "OpenLlamaCo...

[View in documentation](modeling_open_llama.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...embedding:             self.embed_layer_norm = nn.LayerNorm(config.hidden_size)         else:             sel...

[View in documentation](modeling_open_llama.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_open_llama.py_docs.md)

### `LowerTriangularMask`

Occurrences: 1

Context: ..._states, key_states, value_states, attn_bias=xops.LowerTriangularMask(), p=self.dropout_prob             )         else...

[View in documentation](modeling_open_llama.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...:             Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple. """   @add_start_docs...

[View in documentation](modeling_open_llama.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ....embed_layer_norm = None         self.layers = nn.ModuleList([OpenLlamaDecoderLayer(config) for _ in range(con...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaAttention`

Occurrences: 2

Context: ...proj(x))         return self.dropout(out)   class OpenLlamaAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaConfig`

Occurrences: 8

Context: ..._docstrings from .configuration_open_llama import OpenLlamaConfig   logger = logging.get_logger(__name__)  try:    ...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaDecoderLayer`

Occurrences: 4

Context: ...ttn_output, attn_weights, past_key_values   class OpenLlamaDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaDynamicNTKScalingRotaryEmbedding`

Occurrences: 2

Context: ...", emb.sin().to(dtype), persistent=False)   class OpenLlamaDynamicNTKScalingRotaryEmbedding(OpenLlamaRotaryEmbedding):     """OpenLlamaRotary...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaForCausalLM`

Occurrences: 4

Context: ...     attentions=all_self_attns,         )   class OpenLlamaForCausalLM(OpenLlamaPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`OpenLlamaForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaLinearScalingRotaryEmbedding`

Occurrences: 2

Context: ...ed[:seq_len].to(dtype=x.dtype),         )   class OpenLlamaLinearScalingRotaryEmbedding(OpenLlamaRotaryEmbedding):     """OpenLlamaRotary...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaMLP`

Occurrences: 2

Context: ...alf(k) * sin)     return q_embed, k_embed   class OpenLlamaMLP(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaModel`

Occurrences: 4

Context: ...on top.",     OPEN_LLAMA_START_DOCSTRING, ) class OpenLlamaModel(OpenLlamaPreTrainedModel):     """     Transforme...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaPreTrainedModel`

Occurrences: 5

Context: ...on top.",     OPEN_LLAMA_START_DOCSTRING, ) class OpenLlamaPreTrainedModel(PreTrainedModel):     config: OpenLlamaConfig    ...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaRMSNorm`

Occurrences: 5

Context: ...one   _CONFIG_FOR_DOC = "OpenLlamaConfig"   class OpenLlamaRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_open_llama.py_docs.md)

### `OpenLlamaRotaryEmbedding`

Occurrences: 6

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class OpenLlamaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_open_llama.py_docs.md)

### `Optional`

Occurrences: 41

Context: ...n-Llama model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_open_llama.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...fierOutputWithPast from ....modeling_utils import PreTrainedModel from ....utils import add_start_docstrings, add_s...

[View in documentation](modeling_open_llama.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_open_llama.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch Open-Llama model."""  import math from typing imp...

[View in documentation](modeling_open_llama.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ... BaseModelOutputWithPast, CausalLMOutputWithPast, SequenceClassifierOutputWithPast from ....modeling_utils import PreTrainedModel fr...

[View in documentation](modeling_open_llama.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...num_heads) != self.hidden_size:             raise ValueError(                 f"hidden_size must be divisible ...

[View in documentation](modeling_open_llama.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...fig"   class OpenLlamaRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_open_llama.py_docs.md)

### `_init_rope`

Occurrences: 2

Context: ...d_dim, self.hidden_size, bias=False)         self._init_rope()      def _init_rope(self):         if self.conf...

[View in documentation](modeling_open_llama.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...LlamaDecoderLayer"]      @torch.no_grad()     def _init_weights(self, module):         std = self.config.initiali...

[View in documentation](modeling_open_llama.py_docs.md)

### `_prepare_4d_causal_attention_mask`

Occurrences: 2

Context: ...rt Cache from ....modeling_attn_mask_utils import _prepare_4d_causal_attention_mask from ....modeling_layers import GradientCheckpoin...

[View in documentation](modeling_open_llama.py_docs.md)

### `_set_cos_sin_cache`

Occurrences: 5

Context: ...here to make `torch.jit.trace` work.         self._set_cos_sin_cache(             seq_len=max_position_embeddings, dev...

[View in documentation](modeling_open_llama.py_docs.md)

### `_shape`

Occurrences: 1

Context: ...known RoPE scaling type {scaling_type}")      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_open_llama.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...size, intermediate_size, bias=False)         self.act_fn = ACT2FN[hidden_act]         self.dropout = nn.Dr...

[View in documentation](modeling_open_llama.py_docs.md)

### `add_start_docstrings`

Occurrences: 4

Context: ...tils import PreTrainedModel from ....utils import add_start_docstrings, add_start_docstrings_to_model_forward, logging, ...

[View in documentation](modeling_open_llama.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 4

Context: ...Model from ....utils import add_start_docstrings, add_start_docstrings_to_model_forward, logging, replace_return_docstrings from .configu...

[View in documentation](modeling_open_llama.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...= inputs_embeds          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_open_llama.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         next_...

[View in documentation](modeling_open_llama.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids, unsqueeze_dim=1):  ...

[View in documentation](modeling_open_llama.py_docs.md)

### `attention_dropout_prob`

Occurrences: 1

Context: ...ion_embeddings         self.dropout_prob = config.attention_dropout_prob          if (self.head_dim * self.num_heads) != s...

[View in documentation](modeling_open_llama.py_docs.md)

### `attention_mask`

Occurrences: 30

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_open_llama.py_docs.md)

### `attn_bias`

Occurrences: 1

Context: ...          query_states, key_states, value_states, attn_bias=xops.LowerTriangularMask(), p=self.dropout_prob  ...

[View in documentation](modeling_open_llama.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...states = value_states.transpose(1, 2)             attn_output = xops.memory_efficient_attention(               ...

[View in documentation](modeling_open_llama.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...d xops is not None and self.training:             attn_weights = None             query_states = query_states.tr...

[View in documentation](modeling_open_llama.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: OpenLlamaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_open_llama.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_open_llama.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_open_llama.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ... init from ....activations import ACT2FN from ....cache_utils import Cache from ....modeling_attn_mask_utils im...

[View in documentation](modeling_open_llama.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_open_llama.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...rn_docstrings(output_type=CausalLMOutputWithPast, config_class=_CONFIG_FOR_DOC)     def forward(         self,  ...

[View in documentation](modeling_open_llama.py_docs.md)

### `configuration_open_llama`

Occurrences: 1

Context: ...forward, logging, replace_return_docstrings from .configuration_open_llama import OpenLlamaConfig   logger = logging.get_log...

[View in documentation](modeling_open_llama.py_docs.md)

### `cos_cached`

Occurrences: 5

Context: ...h.Tensor  # fix linting for `register_buffer`     cos_cached: torch.Tensor     sin_cached: torch.Tensor      d...

[View in documentation](modeling_open_llama.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(             input_...

[View in documentation](modeling_open_llama.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...turn_dict          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_open_llama.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model(         ...

[View in documentation](modeling_open_llama.py_docs.md)

### `decoder_input_ids`

Occurrences: 5

Context: ...st_key_values` is used, optionally only the last `decoder_input_ids` have to be input (see             `past_key_valu...

[View in documentation](modeling_open_llama.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 2

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_open_llama.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...che = () if use_cache else None          for idx, decoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_open_llama.py_docs.md)

### `documentation`

Occurrences: 2

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_open_llama.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...size, intermediate_size, bias=False)         self.down_proj = nn.Linear(intermediate_size, hidden_size, bias=...

[View in documentation](modeling_open_llama.py_docs.md)

### `dropout_prob`

Occurrences: 5

Context: ...diate_size: int,         hidden_act: str,         dropout_prob: float,     ):         super().__init__()        ...

[View in documentation](modeling_open_llama.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modeling_open_llama.py_docs.md)

### `embed_layer_norm`

Occurrences: 4

Context: ... if config.use_stable_embedding:             self.embed_layer_norm = nn.LayerNorm(config.hidden_size)         else: ...

[View in documentation](modeling_open_llama.py_docs.md)

### `embed_size_per_head`

Occurrences: 2

Context: ...        `(batch_size, num_heads, sequence_length, embed_size_per_head)`) and 2 additional tensors of shape             ...

[View in documentation](modeling_open_llama.py_docs.md)

### `embed_tokens`

Occurrences: 4

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_open_llama.py_docs.md)

### `encoder_sequence_length`

Occurrences: 1

Context: ...ors of shape             `(batch_size, num_heads, encoder_sequence_length, embed_size_per_head)`.              Contains pre...

[View in documentation](modeling_open_llama.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_open_llama.py_docs.md)

### `forward`

Occurrences: 8

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_open_llama.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...ion. Check out the             [`~PreTrainedModel.from_pretrained`] method to load the model weights. """   @add_st...

[View in documentation](modeling_open_llama.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...t,     ):         super().__init__()         self.gate_proj = nn.Linear(hidden_size, intermediate_size, bias=...

[View in documentation](modeling_open_llama.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_open_llama.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...eddings, device=self.inv_freq.device, dtype=torch.get_default_dtype()         )      def _set_cos_sin_cache(self, seq...

[View in documentation](modeling_open_llama.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_llama import OpenLlamaConfig   logger = logging.get_logger(__name__)  try:     from xformers import ops as x...

[View in documentation](modeling_open_llama.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...         past_key_values_length = past_key_values.get_seq_length()             seq_length_with_past = seq_length_w...

[View in documentation](modeling_open_llama.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...dden_size, eps=config.rms_norm_eps)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_open_llama.py_docs.md)

### `head_dim`

Occurrences: 19

Context: ...osition_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the shape [ba...

[View in documentation](modeling_open_llama.py_docs.md)

### `head_size`

Occurrences: 1

Context: ...:         # x: [bs, num_attention_heads, seq_len, head_size]         if seq_len > self.max_seq_len_cached:   ...

[View in documentation](modeling_open_llama.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...ize: int,         intermediate_size: int,         hidden_act: str,         dropout_prob: float,     ):        ...

[View in documentation](modeling_open_llama.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...onfig.hidden_act,             dropout_prob=config.hidden_dropout_prob,         )         self.input_layernorm = OpenLla...

[View in documentation](modeling_open_llama.py_docs.md)

### `hidden_size`

Occurrences: 30

Context: ...enLlamaRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         OpenLlamaRMSNorm ...

[View in documentation](modeling_open_llama.py_docs.md)

### `hidden_states`

Occurrences: 51

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_open_llama.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...Loss, CrossEntropyLoss, MSELoss  from .... import initialization as init from ....activations import ACT2FN from ....

[View in documentation](modeling_open_llama.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.initializer_range         if isinstance(module, nn.Linear):        ...

[View in documentation](modeling_open_llama.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_open_llama.py_docs.md)

### `input_ids`

Occurrences: 32

Context: ...N_LLAMA_INPUTS_DOCSTRING = r"""     Args:         input_ids (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](modeling_open_llama.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...onfig.hidden_dropout_prob,         )         self.input_layernorm = OpenLlamaRMSNorm(config.hidden_size, eps=config...

[View in documentation](modeling_open_llama.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...evice=inputs_embeds.device             )          input_shape = (batch_size, seq_length)         attention_mask...

[View in documentation](modeling_open_llama.py_docs.md)

### `inputs_embeds`

Occurrences: 27

Context: ...of shape `(batch_size, sequence_length)`.         inputs_embeds (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_open_llama.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...(         self,         hidden_size: int,         intermediate_size: int,         hidden_act: str,         dropout_pr...

[View in documentation](modeling_open_llama.py_docs.md)

### `inv_freq`

Occurrences: 14

Context: ...   class OpenLlamaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_open_llama.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_open_llama.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...m_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_open_llama.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...num_heads, self.head_dim).transpose(1, 2)         key_states = self.k_proj(hidden_states).view(bsz, q_len, sel...

[View in documentation](modeling_open_llama.py_docs.md)

### `kv_seq_len`

Occurrences: 7

Context: ...um_heads, self.head_dim).transpose(1, 2)          kv_seq_len = key_states.shape[-2]         if past_key_values...

[View in documentation](modeling_open_llama.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=next_c...

[View in documentation](modeling_open_llama.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_open_llama.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_open_llama.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...g.shared_input_output_embedding:             self.lm_head = None         else:             self.lm_head = n...

[View in documentation](modeling_open_llama.py_docs.md)

### `loss_fct`

Occurrences: 9

Context: ...us()             # Flatten the tokens             loss_fct = CrossEntropyLoss()             shift_logits = s...

[View in documentation](modeling_open_llama.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...sk.long().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             if past_key_v...

[View in documentation](modeling_open_llama.py_docs.md)

### `math`

Occurrences: 2

Context: ... License. """PyTorch Open-Llama model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_open_llama.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_open_llama.py_docs.md)

### `max_position_embeddings`

Occurrences: 18

Context: ...cached: torch.Tensor      def __init__(self, dim, max_position_embeddings=2048, base=10000, device=None):         super()._...

[View in documentation](modeling_open_llama.py_docs.md)

### `max_seq_len_cached`

Occurrences: 7

Context: ...cache(self, seq_len, device, dtype):         self.max_seq_len_cached = seq_len         t = torch.arange(self.max_seq_l...

[View in documentation](modeling_open_llama.py_docs.md)

### `memory_efficient_attention`

Occurrences: 1

Context: ...es.transpose(1, 2)             attn_output = xops.memory_efficient_attention(                 query_states, key_states, value_...

[View in documentation](modeling_open_llama.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...not None and past_key_values is None:             model_inputs = {"inputs_embeds": inputs_embeds}         else: ...

[View in documentation](modeling_open_llama.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...ACT2FN from ....cache_utils import Cache from ....modeling_attn_mask_utils import _prepare_4d_causal_attention_mask from ......

[View in documentation](modeling_open_llama.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...import _prepare_4d_causal_attention_mask from ....modeling_layers import GradientCheckpointingLayer from ....modeli...

[View in documentation](modeling_open_llama.py_docs.md)

### `modeling_opt`

Occurrences: 1

Context: ...ant to change padding behavior, you should read [`modeling_opt._prepare_decoder_attention_mask`]             and...

[View in documentation](modeling_open_llama.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_open_llama.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...thPast, SequenceClassifierOutputWithPast from ....modeling_utils import PreTrainedModel from ....utils import add_...

[View in documentation](modeling_open_llama.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_open_llama.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...e of `tuple(torch.FloatTensor)` of length `config.n_layers`, with each tuple having 2 tensors of shape      ...

[View in documentation](modeling_open_llama.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...gs. Selected in the range `[0,             config.n_positions - 1]`.              [What are position IDs?](../g...

[View in documentation](modeling_open_llama.py_docs.md)

### `next_cache`

Occurrences: 3

Context: ...   all_hidden_states += (hidden_states,)          next_cache = next_decoder_cache if use_cache else None      ...

[View in documentation](modeling_open_llama.py_docs.md)

### `next_decoder_cache`

Occurrences: 3

Context: ...attns = () if output_attentions else None         next_decoder_cache = () if use_cache else None          for idx, dec...

[View in documentation](modeling_open_llama.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...t_modules = ["OpenLlamaDecoderLayer"]      @torch.no_grad()     def _init_weights(self, module):         st...

[View in documentation](modeling_open_llama.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ...forward(self, x, seq_len=None):         # x: [bs, num_attention_heads, seq_len, head_size]         if seq_len > self.ma...

[View in documentation](modeling_open_llama.py_docs.md)

### `num_heads`

Occurrences: 20

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_open_llama.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.num_hidden_layers* layers. Each layer is a [`OpenLlamaDecoderLayer`...

[View in documentation](modeling_open_llama.py_docs.md)

### `num_labels`

Occurrences: 10

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.model = OpenLlam...

[View in documentation](modeling_open_llama.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...m_heads * self.head_dim, bias=False)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modeling_open_llama.py_docs.md)

### `output_attentions`

Occurrences: 28

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: bool = False,         use_cache: bool = False,  ...

[View in documentation](modeling_open_llama.py_docs.md)

### `output_hidden_states`

Occurrences: 19

Context: ...rned             tensors for more detail.         output_hidden_states (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_open_llama.py_docs.md)

### `output_type`

Occurrences: 1

Context: ..._INPUTS_DOCSTRING)     @replace_return_docstrings(output_type=CausalLMOutputWithPast, config_class=_CONFIG_FOR_...

[View in documentation](modeling_open_llama.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_open_llama.py_docs.md)

### `padding_idx`

Occurrences: 4

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_open_llama.py_docs.md)

### `paper`

Occurrences: 5

Context: ....outer(t, self.inv_freq)         # Different from paper, but it uses a different permutation in order to ...

[View in documentation](modeling_open_llama.py_docs.md)

### `past_key_values`

Occurrences: 45

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_open_llama.py_docs.md)

### `past_key_values_length`

Occurrences: 6

Context: ...        seq_length_with_past = seq_length         past_key_values_length = 0          if self.gradient_checkpointing and s...

[View in documentation](modeling_open_llama.py_docs.md)

### `past_length`

Occurrences: 3

Context: ...      if past_key_values is not None:             past_length = past_key_values.get_seq_length()              #...

[View in documentation](modeling_open_llama.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...e:                 sequence_lengths = -1          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_open_llama.py_docs.md)

### `position_ids`

Occurrences: 39

Context: ...im=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids, unsqueeze_dim=1):     """Applies Rotary Position...

[View in documentation](modeling_open_llama.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = OpenLlamaRMSNorm(config.hidden_size, eps=config...

[View in documentation](modeling_open_llama.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @add_start_docstrings_to_model_forward(OPE...

[View in documentation](modeling_open_llama.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self, input_ids, past_key_values=None, a...

[View in documentation](modeling_open_llama.py_docs.md)

### `present_key_value`

Occurrences: 2

Context: ...tention         hidden_states, self_attn_weights, present_key_value = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_open_llama.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_open_llama.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ... = sin[position_ids].unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_open_llama.py_docs.md)

### `q_len`

Occurrences: 11

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_open_llama.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...`: {self.num_heads})."             )         self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_open_llama.py_docs.md)

### `query_states`

Occurrences: 8

Context: ...    bsz, q_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states).view(bsz, q_len, sel...

[View in documentation](modeling_open_llama.py_docs.md)

### `register_buffer`

Occurrences: 9

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`     cos_cached: torch.Tensor     sin_cached: tor...

[View in documentation](modeling_open_llama.py_docs.md)

### `remove_prefix_length`

Occurrences: 3

Context: ...input_ids.shape[1] > past_length:                 remove_prefix_length = past_length             else:                 #...

[View in documentation](modeling_open_llama.py_docs.md)

### `replace_return_docstrings`

Occurrences: 2

Context: ..., add_start_docstrings_to_model_forward, logging, replace_return_docstrings from .configuration_open_llama import OpenLlamaCo...

[View in documentation](modeling_open_llama.py_docs.md)

### `return_dict`

Occurrences: 20

Context: ...rned tensors for             more detail.         return_dict (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_open_llama.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_open_llama.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...= OpenLlamaRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = OpenLlam...

[View in documentation](modeling_open_llama.py_docs.md)

### `rope_parameters`

Occurrences: 3

Context: ...     def _init_rope(self):         if self.config.rope_parameters is None:             self.rotary_emb = OpenLlamaR...

[View in documentation](modeling_open_llama.py_docs.md)

### `rope_theta`

Occurrences: 3

Context: ...ax_position_embeddings,                 base=self.rope_theta,             )         else:             scaling_...

[View in documentation](modeling_open_llama.py_docs.md)

### `rotary_emb`

Occurrences: 4

Context: ....config.rope_parameters is None:             self.rotary_emb = OpenLlamaRotaryEmbedding(                 self....

[View in documentation](modeling_open_llama.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...ed", emb.sin().to(dtype), persistent=False)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_open_llama.py_docs.md)

### `scaling_factor`

Occurrences: 14

Context: ...osition_embeddings=2048, base=10000, device=None, scaling_factor=1.0):         self.scaling_factor = scaling_facto...

[View in documentation](modeling_open_llama.py_docs.md)

### `scaling_type`

Occurrences: 4

Context: ...pe_theta,             )         else:             scaling_type = self.config.rope_parameters["type"]            ...

[View in documentation](modeling_open_llama.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...key_values is not None:             # reuse k, v, self_attention             key_states = torch.cat([past_key_valu...

[View in documentation](modeling_open_llama.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = OpenLlamaAttention(config=config)         self....

[View in documentation](modeling_open_llama.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights, present_key_value = self.self_attn(             ...

[View in documentation](modeling_open_llama.py_docs.md)

### `seq_len`

Occurrences: 23

Context: ...ork.         self._set_cos_sin_cache(             seq_len=max_position_embeddings, device=self.inv_freq.dev...

[View in documentation](modeling_open_llama.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...if input_ids is not None:             batch_size, seq_length = input_ids.shape         elif inputs_embeds is n...

[View in documentation](modeling_open_llama.py_docs.md)

### `seq_length_with_past`

Occurrences: 4

Context: ...der_input_ids or decoder_inputs_embeds")          seq_length_with_past = seq_length         past_key_values_length = 0  ...

[View in documentation](modeling_open_llama.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             Indices of input sequence tokens ...

[View in documentation](modeling_open_llama.py_docs.md)

### `sequence_lengths`

Occurrences: 8

Context: ... if self.config.pad_token_id is None:             sequence_lengths = -1         else:             if input_ids is no...

[View in documentation](modeling_open_llama.py_docs.md)

### `shared_input_output_embedding`

Occurrences: 2

Context: ....model = OpenLlamaModel(config)         if config.shared_input_output_embedding:             self.lm_head = None         else:   ...

[View in documentation](modeling_open_llama.py_docs.md)

### `shift_labels`

Occurrences: 6

Context: ...ts = logits[..., :-1, :].contiguous()             shift_labels = labels[..., 1:].contiguous()             # Flat...

[View in documentation](modeling_open_llama.py_docs.md)

### `shift_logits`

Occurrences: 5

Context: ... # Shift so that tokens < n predict n             shift_logits = logits[..., :-1, :].contiguous()             sh...

[View in documentation](modeling_open_llama.py_docs.md)

### `sin_cached`

Occurrences: 5

Context: ...register_buffer`     cos_cached: torch.Tensor     sin_cached: torch.Tensor      def __init__(self, dim, max_po...

[View in documentation](modeling_open_llama.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_open_llama.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_open_llama.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_open_llama.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...enLlamaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["OpenLlamaDecoder...

[View in documentation](modeling_open_llama.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modeling_open_llama.py_docs.md)

### `torch`

Occurrences: 94

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_open_llama.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_open_llama.py_docs.md)

### `transformer_outputs`

Occurrences: 6

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.model(             input_ids,             ...

[View in documentation](modeling_open_llama.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, OpenLlamaForCausalLM       ...

[View in documentation](modeling_open_llama.py_docs.md)

### `type_as`

Occurrences: 3

Context: ...seq_len_cached, device=device, dtype=torch.int64).type_as(self.inv_freq)          freqs = torch.outer(t, se...

[View in documentation](modeling_open_llama.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."""PyTorch Open-Llama model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_open_llama.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...pply_rotary_pos_emb(q, k, cos, sin, position_ids, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_open_llama.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...diate_size, hidden_size, bias=False)         self.up_proj = nn.Linear(hidden_size, intermediate_size, bias=...

[View in documentation](modeling_open_llama.py_docs.md)

### `use_cache`

Occurrences: 32

Context: ...         output_attentions: bool = False,         use_cache: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_open_llama.py_docs.md)

### `use_memory_efficient_attention`

Occurrences: 2

Context: ...s) if use_cache else None          if self.config.use_memory_efficient_attention and xops is not None and self.training:          ...

[View in documentation](modeling_open_llama.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modeling_open_llama.py_docs.md)

### `use_stable_embedding`

Occurrences: 2

Context: ...module, nn.Embedding):             if self.config.use_stable_embedding:                 init.xavier_normal_(module.weigh...

[View in documentation](modeling_open_llama.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...m_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_open_llama.py_docs.md)

### `value_states`

Occurrences: 9

Context: ...num_heads, self.head_dim).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(bsz, q_len, sel...

[View in documentation](modeling_open_llama.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_open_llama.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_open_llama.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_open_llama.py_docs.md)

### `with`

Occurrences: 12

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_open_llama.py_docs.md)

### `xavier_normal_`

Occurrences: 1

Context: ...config.use_stable_embedding:                 init.xavier_normal_(module.weight)             else:                 ...

[View in documentation](modeling_open_llama.py_docs.md)

### `xformers`

Occurrences: 1

Context: ...ger = logging.get_logger(__name__)  try:     from xformers import ops as xops except ImportError:     xops =...

[View in documentation](modeling_open_llama.py_docs.md)

