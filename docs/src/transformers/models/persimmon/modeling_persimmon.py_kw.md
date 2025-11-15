# Keywords: modeling_persimmon.py

**File**: `src/transformers/models/persimmon/modeling_persimmon.py`
**Keywords extracted**: 216

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_persimmon.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...amic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_persimmon.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_persimmon.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, PersimmonForCausalLM          >>> model = Persim...

[View in documentation](modeling_persimmon.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...ingLayer, ) from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalLMOutputWithPast, ) from ...modeling_r...

[View in documentation](modeling_persimmon.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_persimmon.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_persimmon.py_docs.md)

### `Callable`

Occurrences: 3

Context: ... Persimmon model."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_persimmon.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_persimmon.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 4

Context: ...ter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import (     GenericForSe...

[View in documentation](modeling_persimmon.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_persimmon.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_persimmon.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...entionKwargs from ...modeling_layers import (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientC...

[View in documentation](modeling_persimmon.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...mport (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeli...

[View in documentation](modeling_persimmon.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeling_outputs import (     BaseMode...

[View in documentation](modeling_persimmon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2023 EleutherAI and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modeling_persimmon.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...f.qk_layernorm:             self.q_layernorm = nn.LayerNorm(                 config.hidden_size // self.num_h...

[View in documentation](modeling_persimmon.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Persimmon class PersimmonRotaryEmbedd...

[View in documentation](modeling_persimmon.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_persimmon.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [PersimmonDecoderLayer(config, layer...

[View in documentation](modeling_persimmon.py_docs.md)

### `Optional`

Occurrences: 40

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_persimmon.py_docs.md)

### `PersimmonAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class PersimmonAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_persimmon.py_docs.md)

### `PersimmonConfig`

Occurrences: 8

Context: ...ble, logging from .configuration_persimmon import PersimmonConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_persimmon.py_docs.md)

### `PersimmonDecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class PersimmonDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_persimmon.py_docs.md)

### `PersimmonForCausalLM`

Occurrences: 4

Context: ...            )          return causal_mask   class PersimmonForCausalLM(PersimmonPreTrainedModel, GenerationMixin):     _...

[View in documentation](modeling_persimmon.py_docs.md)

### `PersimmonForSequenceClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class PersimmonForSequenceClassification(GenericForSequenceClassification, PersimmonPreTra...

[View in documentation](modeling_persimmon.py_docs.md)

### `PersimmonForTokenClassification`

Occurrences: 2

Context: ...ification, PersimmonPreTrainedModel): ...   class PersimmonForTokenClassification(GenericForTokenClassification, PersimmonPreTraine...

[View in documentation](modeling_persimmon.py_docs.md)

### `PersimmonMLP`

Occurrences: 2

Context: ...gpt_neox.GPTNeoXMLP with GPTNeoX->Persimmon class PersimmonMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_persimmon.py_docs.md)

### `PersimmonModel`

Occurrences: 3

Context: ..._attention_backend = True   @auto_docstring class PersimmonModel(PersimmonPreTrainedModel):     """     Transforme...

[View in documentation](modeling_persimmon.py_docs.md)

### `PersimmonPreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class PersimmonPreTrainedModel(PreTrainedModel):     config: PersimmonConfig    ...

[View in documentation](modeling_persimmon.py_docs.md)

### `PersimmonRotaryEmbedding`

Occurrences: 2

Context: ....LlamaRotaryEmbedding with Llama->Persimmon class PersimmonRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_persimmon.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_persimmon.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_persimmon.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Persimmon model."""  from collections.abc import ...

[View in documentation](modeling_persimmon.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring, can_return_t...

[View in documentation](modeling_persimmon.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...num_heads) != self.hidden_size:             raise ValueError(                 f"hidden_size must be divisible ...

[View in documentation](modeling_persimmon.py_docs.md)

### `__init__`

Occurrences: 13

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, config: PersimmonConfig, device=None):     ...

[View in documentation](modeling_persimmon.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_persimmon.py_docs.md)

### `_split_heads`

Occurrences: 2

Context: ...t = nn.Dropout(config.attention_dropout)      def _split_heads(self, fused_qkv: torch.Tensor) -> tuple[torch.Ten...

[View in documentation](modeling_persimmon.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention_mask, inputs_embeds, cache...

[View in documentation](modeling_persimmon.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...s=position_ids)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_persimmon.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_persimmon.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 3

Context: ...ied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_persimmon.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...lementwise_affine=True             )         self.attention_dropout = nn.Dropout(config.attention_dropout)      def _...

[View in documentation](modeling_persimmon.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_persimmon.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_persimmon.py_docs.md)

### `attention_mask`

Occurrences: 38

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_persimmon.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_persimmon.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_persimmon.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_persimmon.py_docs.md)

### `attn_weights`

Occurrences: 12

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_persimmon.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...ocessing_utils import Unpack from ...utils import auto_docstring, can_return_tuple, is_torch_flex_attn_available, ...

[View in documentation](modeling_persimmon.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: PersimmonConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_persimmon.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_persimmon.py_docs.md)

### `batch_size`

Occurrences: 25

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_persimmon.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ... to RoPE models with partial rotation             cache_kwargs = {                 "sin": sin,                 "...

[View in documentation](modeling_persimmon.py_docs.md)

### `cache_position`

Occurrences: 25

Context: ...= False,         use_cache: bool = False,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_persimmon.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_persimmon.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...mport Unpack from ...utils import auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from .conf...

[View in documentation](modeling_persimmon.py_docs.md)

### `causal_mask`

Occurrences: 23

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_persimmon.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         'human: Hey, what should I eat ...

[View in documentation](modeling_persimmon.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...the License. """PyTorch Persimmon model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_persimmon.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_persimmon.py_docs.md)

### `configuration_persimmon`

Occurrences: 1

Context: ...uple, is_torch_flex_attn_available, logging from .configuration_persimmon import PersimmonConfig   if is_torch_flex_attn_av...

[View in documentation](modeling_persimmon.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modeling_persimmon.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_persimmon.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modeling_persimmon.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for decoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_persimmon.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_persimmon.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ..._rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_persimmon.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...hidden_states)         return hidden_states   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_persimmon.py_docs.md)

### `elementwise_affine`

Occurrences: 2

Context: ...ize // self.num_heads, eps=config.layer_norm_eps, elementwise_affine=True             )             self.k_layernorm =...

[View in documentation](modeling_persimmon.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modeling_persimmon.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_persimmon.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_persimmon.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.final_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_persimmon.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_persimmon.py_docs.md)

### `forward`

Occurrences: 9

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded...

[View in documentation](modeling_persimmon.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ausalLM          >>> model = PersimmonForCausalLM.from_pretrained("adept/persimmon-8b-base")         >>> tokenizer ...

[View in documentation](modeling_persimmon.py_docs.md)

### `fused_qkv`

Occurrences: 11

Context: ...ig.attention_dropout)      def _split_heads(self, fused_qkv: torch.Tensor) -> tuple[torch.Tensor, torch.Tenso...

[View in documentation](modeling_persimmon.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_persimmon.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   # Copied from transformers.models.lla...

[View in documentation](modeling_persimmon.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_persimmon.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_persimmon.py_docs.md)

### `gpt_neox`

Occurrences: 1

Context: ...mbed, k_embed   # Copied from transformers.models.gpt_neox.modeling_gpt_neox.GPTNeoXMLP with GPTNeoX->Persim...

[View in documentation](modeling_persimmon.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...nRotaryEmbedding(config=self.config)         self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_persimmon.py_docs.md)

### `head_dim`

Occurrences: 24

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modeling_persimmon.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...fig.hidden_size)         self.act = ACT2FN[config.hidden_act]      def forward(self, hidden_states):         h...

[View in documentation](modeling_persimmon.py_docs.md)

### `hidden_dropout`

Occurrences: 1

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout)      def forward(         self,         hidden_s...

[View in documentation](modeling_persimmon.py_docs.md)

### `hidden_size`

Occurrences: 23

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(h...

[View in documentation](modeling_persimmon.py_docs.md)

### `hidden_states`

Occurrences: 45

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_states):         hidden_states = self.dense_h_to_4h(hidd...

[View in documentation](modeling_persimmon.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_persimmon.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...     self.mlp = PersimmonMLP(config)         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_persimmon.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_persimmon.py_docs.md)

### `inputs_embeds`

Occurrences: 13

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_persimmon.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...se_h_to_4h = nn.Linear(config.hidden_size, config.intermediate_size)         self.dense_4h_to_h = nn.Linear(config.in...

[View in documentation](modeling_persimmon.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...on class PersimmonRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_persimmon.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_persimmon.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ..._dim * config.partial_rotary_factor)         self.is_causal = True          if (self.head_dim * self.num_head...

[View in documentation](modeling_persimmon.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_persimmon.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ......utils import auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from .configuration_persimmon import Per...

[View in documentation](modeling_persimmon.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_persimmon.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_persimmon.py_docs.md)

### `k_layernorm`

Occurrences: 2

Context: ...ntwise_affine=True             )             self.k_layernorm = nn.LayerNorm(                 config.hidden_siz...

[View in documentation](modeling_persimmon.py_docs.md)

### `key_pass`

Occurrences: 2

Context: ... self.rotary_ndims :],         )         key_rot, key_pass = (             key_states[..., : self.rotary_ndi...

[View in documentation](modeling_persimmon.py_docs.md)

### `key_rot`

Occurrences: 4

Context: ...ates[..., self.rotary_ndims :],         )         key_rot, key_pass = (             key_states[..., : self....

[View in documentation](modeling_persimmon.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...ngth, num_heads, head_dim]         (query_states, key_states, value_states) = self._split_heads(fused_qkv)    ...

[View in documentation](modeling_persimmon.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_persimmon.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_persimmon.py_docs.md)

### `layer_idx`

Occurrences: 12

Context: ...      def __init__(self, config: PersimmonConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_persimmon.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ... config.hidden_size // self.num_heads, eps=config.layer_norm_eps, elementwise_affine=True             )           ...

[View in documentation](modeling_persimmon.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_persimmon.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modeling_persimmon.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      # Copi...

[View in documentation](modeling_persimmon.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_persimmon.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_persimmon.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_persimmon.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_persimmon.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_persimmon.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_persimmon.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_persimmon.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_persimmon.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_persimmon.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_fl...

[View in documentation](modeling_persimmon.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_persimmon.py_docs.md)

### `modeling_gpt_neox`

Occurrences: 1

Context: ...mbed   # Copied from transformers.models.gpt_neox.modeling_gpt_neox.GPTNeoXMLP with GPTNeoX->Persimmon class Persimmo...

[View in documentation](modeling_persimmon.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_persimmon.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import (     GenericForSequenceClassification,   ...

[View in documentation](modeling_persimmon.py_docs.md)

### `modeling_llama`

Occurrences: 4

Context: ...name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Persimmon class ...

[View in documentation](modeling_persimmon.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...cation,     GradientCheckpointingLayer, ) from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalL...

[View in documentation](modeling_persimmon.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...utWithPast,     CausalLMOutputWithPast, ) from ...modeling_rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rop...

[View in documentation](modeling_persimmon.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...NIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_persimmon.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...Selected in the range                 `[0, config.n_positions - 1]`.                 [What are position IDs?](....

[View in documentation](modeling_persimmon.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_persimmon.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modeling_persimmon.py_docs.md)

### `num_heads`

Occurrences: 20

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_persimmon.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.num_hidden_layers* layers. Each layer is a [`PersimmonDecoderLayer`...

[View in documentation](modeling_persimmon.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     # Ignore copy  ...

[View in documentation](modeling_persimmon.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_persimmon.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: bool = False,         use_cache: bool = False,  ...

[View in documentation](modeling_persimmon.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_persimmon.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_persimmon.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_persimmon.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_persimmon.py_docs.md)

### `partial_rotary_factor`

Occurrences: 5

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modeling_persimmon.py_docs.md)

### `partial_rotation_size`

Occurrences: 1

Context: ...sin,                 "cos": cos,                 "partial_rotation_size": self.rotary_ndims,                 "cache_posit...

[View in documentation](modeling_persimmon.py_docs.md)

### `past_key_values`

Occurrences: 31

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_persimmon.py_docs.md)

### `past_key_values_length`

Occurrences: 1

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 is_training=sel...

[View in documentation](modeling_persimmon.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_persimmon.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_persimmon.py_docs.md)

### `position_ids`

Occurrences: 26

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_persimmon.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_persimmon.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.post_attention_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_persimmon.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modeling_persimmon.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import auto_docstring...

[View in documentation](modeling_persimmon.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_persimmon.py_docs.md)

### `q_layernorm`

Occurrences: 2

Context: ...5          if self.qk_layernorm:             self.q_layernorm = nn.LayerNorm(                 config.hidden_siz...

[View in documentation](modeling_persimmon.py_docs.md)

### `q_len`

Occurrences: 2

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          # [batch_size,...

[View in documentation](modeling_persimmon.py_docs.md)

### `qk_layernorm`

Occurrences: 4

Context: ...ad_dim, self.hidden_size, bias=True)         self.qk_layernorm = config.qk_layernorm         self.scaling = self...

[View in documentation](modeling_persimmon.py_docs.md)

### `query_key_value`

Occurrences: 2

Context: ...`: {self.num_heads})."             )         self.query_key_value = nn.Linear(self.hidden_size, 3 * self.hidden_siz...

[View in documentation](modeling_persimmon.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_persimmon.py_docs.md)

### `query_pass`

Occurrences: 2

Context: ...cos, sin = position_embeddings         query_rot, query_pass = (             query_states[..., : self.rotary_n...

[View in documentation](modeling_persimmon.py_docs.md)

### `query_rot`

Occurrences: 4

Context: ...)          cos, sin = position_embeddings         query_rot, query_pass = (             query_states[..., : s...

[View in documentation](modeling_persimmon.py_docs.md)

### `query_states`

Occurrences: 9

Context: ...h_size, seq_length, num_heads, head_dim]         (query_states, key_states, value_states) = self._split_heads(fu...

[View in documentation](modeling_persimmon.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: PersimmonConfig,...

[View in documentation](modeling_persimmon.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...r dinner?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_persimmon.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_persimmon.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_persimmon.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modeling_persimmon.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_persimmon.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.rotary_emb = PersimmonRotaryEmbedding(config=self.config)   ...

[View in documentation](modeling_persimmon.py_docs.md)

### `rotary_ndims`

Occurrences: 6

Context: ... self.hidden_size // self.num_heads          self.rotary_ndims = int(self.head_dim * config.partial_rotary_facto...

[View in documentation](modeling_persimmon.py_docs.md)

### `rotate_half`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_persimmon.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_persimmon.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = PersimmonAttention(config=config, layer_idx=lay...

[View in documentation](modeling_persimmon.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_persimmon.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_persimmon.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...         fused_qkv (`torch.tensor`): [batch_size, seq_length, num_heads * 3 * head_dim]          Returns:     ...

[View in documentation](modeling_persimmon.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...    cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):                 Indices depicting...

[View in documentation](modeling_persimmon.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_persimmon.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...ling to float was ever done for Persimmon         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_persimmon.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_persimmon.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...rsimmonConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["PersimmonDecoder...

[View in documentation](modeling_persimmon.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_persimmon.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modeling_persimmon.py_docs.md)

### `three_times_hidden_size`

Occurrences: 1

Context: ..._dim]         """         batch_size, seq_length, three_times_hidden_size = fused_qkv.shape         fused_qkv = fused_qkv.v...

[View in documentation](modeling_persimmon.py_docs.md)

### `torch`

Occurrences: 90

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_persimmon.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_persimmon.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding ...

[View in documentation](modeling_persimmon.py_docs.md)

### `transformers.models.gpt_neox.modeling_gpt_neox.GPTNeoXMLP`

Occurrences: 1

Context: ... sin)     return q_embed, k_embed   # Copied from transformers.models.gpt_neox.modeling_gpt_neox.GPTNeoXMLP with GPTNeoX->Persimmon class PersimmonMLP(nn.Mod...

[View in documentation](modeling_persimmon.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_persimmon.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...ions=all_self_attns,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_persimmon.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaForCausalLM.__init__`

Occurrences: 1

Context: ...: "model.embed_tokens.weight"}      # Copied from transformers.models.llama.modeling_llama.LlamaForCausalLM.__init__ with LLAMA->PERSIMMON,Llama->Persimmon     def __...

[View in documentation](modeling_persimmon.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->Persimmon class PersimmonRotaryEmbedd...

[View in documentation](modeling_persimmon.py_docs.md)

### `transformers.models.llama.modeling_llama.apply_rotary_pos_emb`

Occurrences: 1

Context: ...turn torch.cat((-x2, x1), dim=-1)   # Copied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_persimmon.py_docs.md)

### `transformers.models.llama.modeling_llama.rotate_half`

Occurrences: 1

Context: ...e=x.dtype), sin.to(dtype=x.dtype)   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_persimmon.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_persimmon.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_persimmon.py_docs.md)

### `use_cache`

Occurrences: 20

Context: ...         output_attentions: bool = False,         use_cache: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_persimmon.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_persimmon.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...ads, head_dim]         (query_states, key_states, value_states) = self._split_heads(fused_qkv)          if self....

[View in documentation](modeling_persimmon.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_persimmon.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_persimmon.py_docs.md)

