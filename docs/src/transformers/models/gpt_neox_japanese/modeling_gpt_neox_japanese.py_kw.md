# Keywords: modeling_gpt_neox_japanese.py

**File**: `src/transformers/models/gpt_neox_japanese/modeling_gpt_neox_japanese.py`
**Keywords extracted**: 206

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoTokenizer, GPTNeoXJapaneseModel         >>> import torch   ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...tionMaskConverter from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `FloatTensor`

Occurrences: 8

Context: ...rward(         self,         hidden_states: torch.FloatTensor,         attention_mask: torch.FloatTensor,      ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapaneseAttention`

Occurrences: 3

Context: ...nit_weights(module)         if isinstance(module, GPTNeoXJapaneseAttention):             if module.dense_bias is not None:  ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapaneseConfig`

Occurrences: 6

Context: ...ging from .configuration_gpt_neox_japanese import GPTNeoXJapaneseConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapaneseForCausalLM`

Occurrences: 4

Context: ...for Classifier Model fine-tuning.     """ ) class GPTNeoXJapaneseForCausalLM(GPTNeoXJapanesePreTrainedModel, GenerationMixin):...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapaneseLayer`

Occurrences: 4

Context: ...x = "gpt_neox_japanese"     _no_split_modules = ["GPTNeoXJapaneseLayer"]     _skip_keys_device_placement = "past_key_val...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapaneseMLP`

Occurrences: 2

Context: ...      out = residual + out     return out   class GPTNeoXJapaneseMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapaneseModel`

Occurrences: 5

Context: ...attn_output, attn_weights   @auto_docstring class GPTNeoXJapaneseModel(GPTNeoXJapanesePreTrainedModel):     def __init__...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapanesePreTrainedModel`

Occurrences: 4

Context: ...ging.get_logger(__name__)   @auto_docstring class GPTNeoXJapanesePreTrainedModel(PreTrainedModel):     config: GPTNeoXJapaneseConf...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `GPTNeoXJapaneseRotaryEmbedding`

Occurrences: 2

Context: ...RotaryEmbedding with Llama->GPTNeoXJapanese class GPTNeoXJapaneseRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2022 ABEJA, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ... = layer_number         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->GPTNeoXJapanese class GPTNeoXJapanese...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...k: torch.FloatTensor,         position_ids: torch.LongTensor,         layer_past: Optional[Cache] = None,     ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ize, config.hidden_size)         self.layers = nn.ModuleList(             [GPTNeoXJapaneseLayer(config=config,...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `Optional`

Occurrences: 40

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import Tensor, nn...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, is_torch_fle...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch GPTNeoX model."""  import math from collections.a...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `Tensor`

Occurrences: 33

Context: ...t Optional, Union  import torch from torch import Tensor, nn  from ... import initialization as init from ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, config: GPTNeoXJapaneseConfig, device=None)...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `_attn`

Occurrences: 2

Context: ...ttention         attn_output, attn_weights = self._attn(query, key, value, attention_mask)          # Res...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...le_fullgraph = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `_merge_heads`

Occurrences: 2

Context: ...     # Reshape outputs         attn_output = self._merge_heads(attn_output, self.num_attention_heads, self.head_...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `_split_heads`

Occurrences: 1

Context: ...eights, self.dense_bias      @classmethod     def _split_heads(cls, tensor, num_attention_heads, attn_head_size)...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention_mask, inputs_embeds, cache...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...idden_states, position_ids=position_ids)          all_attentions = () if output_attentions else None         all_h...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 3

Context: ...ied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `atten_output`

Occurrences: 2

Context: ...n_embeddings,         )          # attn_output = (atten_output + bias) + residual         attn_output = bias_dro...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...(self.head_size * config.rotary_pct)         self.attention_dropout = nn.Dropout(config.attention_dropout)         se...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `attention_mask`

Occurrences: 37

Context: ...        hidden_states: torch.FloatTensor,         attention_mask: torch.FloatTensor,         position_ids: torch.L...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...             device=key.device,         )         attention_scores = torch.baddbmm(             attn_scores,        ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `attn_bias`

Occurrences: 5

Context: ...ain path of output         bias (Tensor): None or attn_bias of the last attention layer         residual (Opt...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `attn_head_size`

Occurrences: 14

Context: ...ef _split_heads(cls, tensor, num_attention_heads, attn_head_size):         """         Splits hidden dim into attn...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `attn_output`

Occurrences: 17

Context: ...ache_kwargs)          # Compute attention         attn_output, attn_weights = self._attn(query, key, value, att...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `attn_scores`

Occurrences: 2

Context: ...ch_size * num_heads, q_length, kv_length]         attn_scores = torch.zeros(             batch_size * num_atten...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...         # Compute attention         attn_output, attn_weights = self._attn(query, key, value, attention_mask)  ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, is_torch_flex_attn_available, logging from .conf...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...inedModel):     config: GPTNeoXJapaneseConfig     base_model_prefix = "gpt_neox_japanese"     _no_split_modules = ["G...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `bias_dropout_add`

Occurrences: 3

Context: ...e)         return attn_output, attn_weights   def bias_dropout_add(x: Tensor, bias: Tensor, residual: Optional[Tenso...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...es         if layer_past is not None:             cache_kwargs = {                 "sin": sin,                 "...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `cache_position`

Occurrences: 24

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `causal`

Occurrences: 4

Context: ...heads, seq_len, attn_head_size]         # compute causal mask from causal mask buffer         batch_size, ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `causal_mask`

Occurrences: 23

Context: ...o matter the length, we just slice it             causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...e. """PyTorch GPTNeoX model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `configuration_gpt_neox_japanese`

Occurrences: 1

Context: ...ring, is_torch_flex_attn_available, logging from .configuration_gpt_neox_japanese import GPTNeoXJapaneseConfig   if is_torch_flex_a...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...        return causal_mask   @auto_docstring(     custom_intro="""     GPTNeoXJapanese Model with a `language mo...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `dense_bias`

Occurrences: 4

Context: ... GPTNeoXJapaneseAttention):             if module.dense_bias is not None:                 init.zeros_(module.d...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `embed_in`

Occurrences: 5

Context: ...onfig)         self.config = config          self.embed_in = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `embed_out`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"embed_out.weight": "gpt_neox_japanese.embed_in.weight"}    ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...          attn_output,             bias=attn_bias.expand_as(residual) if attn_bias is not None else attn_bias...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.final_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `forward`

Occurrences: 9

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("abeja/gpt-neox-japanese-2.7b")         >>> model...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embed_in      def set_...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   @auto_docstring class GPTNeoXJapanese...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.embed_out      def set...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `gpt_neox_japanese`

Occurrences: 4

Context: ...g: GPTNeoXJapaneseConfig     base_model_prefix = "gpt_neox_japanese"     _no_split_modules = ["GPTNeoXJapaneseLayer"]...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `head_size`

Occurrences: 14

Context: ...elf.hidden_size = config.hidden_size         self.head_size = self.hidden_size // self.num_attention_heads   ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...ize, bias=False)         self.act = ACT2FN[config.hidden_act]      def forward(self, hidden_states):         i...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ...elf.mlp = GPTNeoXJapaneseMLP(config)         self.hidden_dropout = config.hidden_dropout      def forward(        ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `hidden_size`

Occurrences: 20

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads          attention_...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `hidden_states`

Occurrences: 22

Context: ...else None      def forward(         self,         hidden_states: torch.FloatTensor,         attention_mask: torch...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...rch from torch import Tensor, nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...    self.layer_number = layer_number         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `inputs_embeds`

Occurrences: 13

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `intermediate_multiple_size`

Occurrences: 1

Context: ...termediate_size = int(config.hidden_size * config.intermediate_multiple_size)         self.dense_h_to_4h = nn.Linear(config.hi...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...self, config):         super().__init__()         intermediate_size = int(config.hidden_size * config.intermediate_mu...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...ss GPTNeoXJapaneseRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  # For SDPA, when possible, we will rely on its `is_causal` argument instead of its `attn_mask` argument, in...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...abeja/gpt-neox-japanese-2.7b")         >>> config.is_decoder = True         >>> model = GPTNeoXJapaneseForCaus...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...TrainedModel from ...utils import auto_docstring, is_torch_flex_attn_available, logging from .configuration_gpt_neox_japanese im...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `key_length`

Occurrences: 3

Context: ...ery_length, attn_head_size = query.size()         key_length = key.size(-2)          query = query.view(batch_...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `key_pass`

Occurrences: 2

Context: ...  key_rot = key[..., : self.rotary_ndims]         key_pass = key[..., self.rotary_ndims :]          cos, sin...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `key_rot`

Occurrences: 2

Context: ...ry_pass = query[..., self.rotary_ndims :]         key_rot = key[..., : self.rotary_ndims]         key_pass ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `kv_length`

Occurrences: 1

Context: ...ze)          # [batch_size * num_heads, q_length, kv_length]         attn_scores = torch.zeros(             b...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...inputs)          >>> last_hidden_states = outputs.last_hidden_state         ```         """         output_attentions...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `last_hidden_states`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> last_hidden_states = outputs.last_hidden_state         ```         "...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...):     def __init__(self, config, use_bias=False, layer_idx=None):         super().__init__()         self.nu...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.post_attention_layernorm = nn.Layer...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `layer_number`

Occurrences: 6

Context: ...eLayer(nn.Module):     def __init__(self, config, layer_number):         super().__init__()         self.layer_n...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `layer_past`

Occurrences: 7

Context: ...,         position_ids: torch.LongTensor,         layer_past: Optional[Cache] = None,         use_cache: Optio...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `ln_out`

Occurrences: 2

Context: ...,     ):         residual = hidden_states         ln_out = self.input_layernorm(hidden_states)         att...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   @auto_d...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `math`

Occurrences: 2

Context: ...the License. """PyTorch GPTNeoX model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `mlp_bias`

Occurrences: 1

Context: ...n_output))          # attn_output = (mlp_output + mlp_bias) + atten_output         attn_output = bias_dropou...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `mlp_output`

Occurrences: 3

Context: ...        training=self.training,         )         mlp_output = self.mlp(self.post_attention_layernorm(attn_out...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_ou...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `modeling_llama`

Occurrences: 2

Context: ...e_bias)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->GPTNeoXJapanese ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...lf.embed_out      def set_output_embeddings(self, new_embeddings):         self.embed_out = new_embeddings      @a...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `new_qkv_shape`

Occurrences: 2

Context: ...batch, seq_len, num_heads, 3 * head_size]         new_qkv_shape = qkv.size()[:-1] + (self.num_attention_heads, 3 ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `new_shape`

Occurrences: 2

Context: ...     # tensor: [bs, seq_len, hidden_size]         new_shape = tensor.size()[:-1] + (num_attention_heads, attn...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...es"     _can_compile_fullgraph = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `norm_factor`

Occurrences: 2

Context: ...nn.Dropout(config.attention_dropout)         self.norm_factor = math.sqrt(self.head_size)          self.query_k...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `num_attention_heads`

Occurrences: 23

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `num_attn_heads`

Occurrences: 1

Context: ...        """         Merges attn_head_size dim and num_attn_heads dim into hidden dim         """         # tensor ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...value(hidden_states)          # [batch, seq_len, (num_heads * 3 * head_size)]         #   --> [batch, seq_len...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...   config=config, use_bias=layer_number == config.num_hidden_layers - 1, layer_idx=layer_number         )         sel...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `output_attentions`

Occurrences: 20

Context: ...       use_cache: Optional[bool] = False,         output_attentions: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `output_hidden_states`

Occurrences: 11

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `partial_rotation_size`

Occurrences: 1

Context: ...sin,                 "cos": cos,                 "partial_rotation_size": self.rotary_ndims,                 "cache_posit...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `past_key_values`

Occurrences: 22

Context: ...apaneseLayer"]     _skip_keys_device_placement = "past_key_values"     _can_compile_fullgraph = True      @torch.no...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `past_key_values_length`

Occurrences: 1

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 is_training=sel...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...1]         if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.post_attention_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```         """         ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `q_length`

Occurrences: 1

Context: ...tn_head_size)          # [batch_size * num_heads, q_length, kv_length]         attn_scores = torch.zeros(   ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `query_key_value`

Occurrences: 2

Context: ..._factor = math.sqrt(self.head_size)          self.query_key_value = nn.Linear(config.hidden_size, 3 * config.hidden...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `query_length`

Occurrences: 6

Context: ...k buffer         batch_size, num_attention_heads, query_length, attn_head_size = query.size()         key_length...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `query_pass`

Occurrences: 2

Context: ...ery_rot = query[..., : self.rotary_ndims]         query_pass = query[..., self.rotary_ndims :]         key_rot...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `query_rot`

Occurrences: 2

Context: ...Compute rotary embeddings on rotary_ndims         query_rot = query[..., : self.rotary_ndims]         query_p...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: GPTNeoXJapaneseC...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ts = tokenizer("日本語のGPT-neoxがHugging Faceで使えます😀", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.rotary_emb = GPTNeoXJapaneseRotaryEmbedding(config=config)  ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `rotary_ndims`

Occurrences: 7

Context: ...          self.layer_idx = layer_idx         self.rotary_ndims = int(self.head_size * config.rotary_pct)        ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `rotary_pct`

Occurrences: 1

Context: ...  self.rotary_ndims = int(self.head_size * config.rotary_pct)         self.attention_dropout = nn.Dropout(conf...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `seq_len`

Occurrences: 18

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...alues = DynamicCache(config=self.config)          seq_length = inputs_embeds.shape[1]         if cache_positio...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ... None          dtype = input_tensor.dtype         sequence_length = input_tensor.shape[1]         if using_compilab...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...ings(self):         return self.embed_in      def set_input_embeddings(self, value):         self.embed_in = value      ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...ngs(self):         return self.embed_out      def set_output_embeddings(self, new_embeddings):         self.embed_out = n...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `torch`

Occurrences: 74

Context: ...llable from typing import Optional, Union  import torch from torch import Tensor, nn  from ... import ini...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...   init.zeros_(module.dense_bias)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...ions=all_attentions,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ...   init.zeros_(module.dense_bias)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->GPTNeoXJapanese class GPTNeoXJapanese...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `transformers.models.llama.modeling_llama.apply_rotary_pos_emb`

Occurrences: 1

Context: ...turn torch.cat((-x2, x1), dim=-1)   # Copied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `use_bias`

Occurrences: 5

Context: ...ention(nn.Module):     def __init__(self, config, use_bias=False, layer_idx=None):         super().__init__(...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `use_cache`

Occurrences: 15

Context: ...      layer_past: Optional[Cache] = None,         use_cache: Optional[bool] = False,         output_attention...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         use_cache = use_cache if use_cache is not...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...nfig          self.embed_in = nn.Embedding(config.vocab_size, config.hidden_size)         self.layers = nn.Mod...

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_gpt_neox_japanese.py_docs.md)

