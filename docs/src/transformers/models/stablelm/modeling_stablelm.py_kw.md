# Keywords: modeling_stablelm.py

**File**: `src/transformers/models/stablelm/modeling_stablelm.py`
**Keywords extracted**: 234

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ... from torch import nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_stablelm.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...amic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_stablelm.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import (     GenericForSe...

[View in documentation](modeling_stablelm.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, StableLmForCausalLM          >>> model = StableL...

[View in documentation](modeling_stablelm.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...ingLayer, ) from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalLMOutputWithPast, ) from ...modeling_r...

[View in documentation](modeling_stablelm.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_stablelm.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_stablelm.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...h StableLM model."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_stablelm.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_stablelm.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...nsor, torch.Tensor]] = None,     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_stablelm.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_stablelm.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...askConverter from ...modeling_layers import (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientC...

[View in documentation](modeling_stablelm.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...mport (     GenericForSequenceClassification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeli...

[View in documentation](modeling_stablelm.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeling_outputs import (     BaseMode...

[View in documentation](modeling_stablelm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2024 EleutherAI and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modeling_stablelm.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ... num_heads         self.norms = nn.ModuleList([nn.LayerNorm(dim, eps=eps, bias=bias) for _ in range(self.num_...

[View in documentation](modeling_stablelm.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->StableLm class StableLmRotaryEmbeddin...

[View in documentation](modeling_stablelm.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_stablelm.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...elf.num_heads = num_heads         self.norms = nn.ModuleList([nn.LayerNorm(dim, eps=eps, bias=bias) for _ in r...

[View in documentation](modeling_stablelm.py_docs.md)

### `Optional`

Occurrences: 40

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_stablelm.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_stablelm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_stablelm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch StableLM model."""  from collections.abc import C...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLm`

Occurrences: 5

Context: ...a.modeling_llama.LlamaRotaryEmbedding with Llama->StableLm class StableLmRotaryEmbedding(nn.Module):     inv...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLmAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class StableLmAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLmConfig`

Occurrences: 8

Context: ...able, logging from .configuration_stablelm import StableLmConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLmDecoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class StableLmDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLmForCausalLM`

Occurrences: 4

Context: ...ith PERSIMMON->STABLELM,Persimmon->StableLm class StableLmForCausalLM(StableLmPreTrainedModel, GenerationMixin):     _t...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLmForSequenceClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class StableLmForSequenceClassification(GenericForSequenceClassification, StableLmPreTrai...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLmForTokenClassification`

Occurrences: 2

Context: ...sification, StableLmPreTrainedModel): ...   class StableLmForTokenClassification(GenericForTokenClassification, StableLmPreTrained...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLmLayerNormPerHead`

Occurrences: 3

Context: ...self.up_proj(x))         return down_proj   class StableLmLayerNormPerHead(nn.Module):     def __init__(self, dim, num_heads...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLmMLP`

Occurrences: 2

Context: ...g_mistral.MistralMLP with Mistral->StableLm class StableLmMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLmModel`

Occurrences: 3

Context: ..._compile_fullgraph = True   @auto_docstring class StableLmModel(StableLmPreTrainedModel):     """     Transformer...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLmPreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class StableLmPreTrainedModel(PreTrainedModel):     config: StableLmConfig     ...

[View in documentation](modeling_stablelm.py_docs.md)

### `StableLmRotaryEmbedding`

Occurrences: 2

Context: ...a.LlamaRotaryEmbedding with Llama->StableLm class StableLmRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_stablelm.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_...

[View in documentation](modeling_stablelm.py_docs.md)

### `Unpack`

Occurrences: 2

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_stablelm.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...num_heads) != self.hidden_size:             raise ValueError(                 f"hidden_size must be divisible ...

[View in documentation](modeling_stablelm.py_docs.md)

### `__init__`

Occurrences: 15

Context: ...sor  # fix linting for `register_buffer`      def __init__(self, config: StableLmConfig, device=None):      ...

[View in documentation](modeling_stablelm.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_stablelm.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention_mask, inputs_embeds, cache...

[View in documentation](modeling_stablelm.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ..._size, self.hidden_size, bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_stablelm.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...s=position_ids)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_stablelm.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_stablelm.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 3

Context: ...ied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_stablelm.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...config.layer_norm_eps             )          self.attention_dropout = config.attention_dropout      def forward(     ...

[View in documentation](modeling_stablelm.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_stablelm.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_stablelm.py_docs.md)

### `attention_mask`

Occurrences: 38

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_stablelm.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_stablelm.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_stablelm.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_stablelm.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_stablelm.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, ...

[View in documentation](modeling_stablelm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: StableLmConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_stablelm.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_stablelm.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_stablelm.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ... to RoPE models with partial rotation             cache_kwargs = {                 "sin": sin,                 "...

[View in documentation](modeling_stablelm.py_docs.md)

### `cache_position`

Occurrences: 25

Context: ...= False,         use_cache: bool = False,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_stablelm.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...ort nn  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_stablelm.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from .conf...

[View in documentation](modeling_stablelm.py_docs.md)

### `causal_mask`

Occurrences: 23

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_stablelm.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         'human: Hey, what should I eat ...

[View in documentation](modeling_stablelm.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... the License. """PyTorch StableLM model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_stablelm.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_stablelm.py_docs.md)

### `configuration_stablelm`

Occurrences: 1

Context: ...uple, is_torch_flex_attn_available, logging from .configuration_stablelm import StableLmConfig   if is_torch_flex_attn_ava...

[View in documentation](modeling_stablelm.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modeling_stablelm.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_stablelm.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modeling_stablelm.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for decoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_stablelm.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_stablelm.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_stablelm.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ..._rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_stablelm.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...ied from transformers.models.llama.modeling_llama.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_stablelm.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modeling_stablelm.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_stablelm.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_stablelm.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_stablelm.py_docs.md)

### `forward`

Occurrences: 11

Context: ...h advanced RoPE types (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded...

[View in documentation](modeling_stablelm.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...CausalLM          >>> model = StableLmForCausalLM.from_pretrained("adept/persimmon-8b-base")         >>> tokenizer ...

[View in documentation](modeling_stablelm.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_stablelm.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_stablelm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)   # Copied from transformers.models.lla...

[View in documentation](modeling_stablelm.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_stablelm.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_stablelm.py_docs.md)

### `gpt_neox`

Occurrences: 1

Context: ...     )          # copied from transformers.models.gpt_neox.modeling_gpt_neox.GPTNeoXLayer.forward         if...

[View in documentation](modeling_stablelm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...tation = config._attn_implementation         self.gradient_checkpointing = False         self.rotary_emb = StableLmRotaryE...

[View in documentation](modeling_stablelm.py_docs.md)

### `head_dim`

Occurrences: 29

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modeling_stablelm.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ..., bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_stablelm.py_docs.md)

### `hidden_dropout`

Occurrences: 1

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout)      def forward(         self,         hidden_s...

[View in documentation](modeling_stablelm.py_docs.md)

### `hidden_size`

Occurrences: 25

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(h...

[View in documentation](modeling_stablelm.py_docs.md)

### `hidden_states`

Occurrences: 40

Context: ...in range(self.num_heads)])      def forward(self, hidden_states: torch.Tensor):         # Split along the num_hea...

[View in documentation](modeling_stablelm.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_stablelm.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...      self.mlp = StableLmMLP(config)         self.input_layernorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_stablelm.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_stablelm.py_docs.md)

### `inputs_embeds`

Occurrences: 13

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_stablelm.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_stablelm.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...eLm class StableLmRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_stablelm.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_stablelm.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ..._dim * config.partial_rotary_factor)         self.is_causal = True         self.scaling = self.head_dim**-0.5...

[View in documentation](modeling_stablelm.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_stablelm.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...sformersKwargs, auto_docstring, can_return_tuple, is_torch_flex_attn_available, logging from .configuration_stablelm import Stab...

[View in documentation](modeling_stablelm.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_stablelm.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_stablelm.py_docs.md)

### `k_layernorm`

Occurrences: 2

Context: ...eads, eps=config.layer_norm_eps)             self.k_layernorm = StableLmLayerNormPerHead(                 self....

[View in documentation](modeling_stablelm.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ....head_dim, bias=config.use_qkv_bias)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_stablelm.py_docs.md)

### `key_pass`

Occurrences: 2

Context: ... self.rotary_ndims :],         )         key_rot, key_pass = (             key_states[..., : self.rotary_ndi...

[View in documentation](modeling_stablelm.py_docs.md)

### `key_rot`

Occurrences: 4

Context: ...ates[..., self.rotary_ndims :],         )         key_rot, key_pass = (             key_states[..., : self....

[View in documentation](modeling_stablelm.py_docs.md)

### `key_states`

Occurrences: 14

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_stablelm.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_stablelm.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_stablelm.py_docs.md)

### `layer_idx`

Occurrences: 12

Context: ..."      def __init__(self, config: StableLmConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_stablelm.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...PerHead(self.head_dim, self.num_heads, eps=config.layer_norm_eps)             self.k_layernorm = StableLmLayerNorm...

[View in documentation](modeling_stablelm.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_stablelm.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modeling_stablelm.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      # Copi...

[View in documentation](modeling_stablelm.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_stablelm.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits,                 labels, ...

[View in documentation](modeling_stablelm.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_stablelm.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_stablelm.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_stablelm.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_stablelm.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_stablelm.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_stablelm.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_stablelm.py_docs.md)

### `mlp_output`

Occurrences: 8

Context: ...ln1(x))             # Fully Connected             mlp_output = self.mlp(hidden_states)             mlp_output ...

[View in documentation](modeling_stablelm.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modeling_stablelm.py_docs.md)

### `modeling_gpt_neox`

Occurrences: 1

Context: ...       # copied from transformers.models.gpt_neox.modeling_gpt_neox.GPTNeoXLayer.forward         if self.use_parallel...

[View in documentation](modeling_stablelm.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_stablelm.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import (     GenericForSequenceClassification,   ...

[View in documentation](modeling_stablelm.py_docs.md)

### `modeling_llama`

Occurrences: 6

Context: ...name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->StableLm class S...

[View in documentation](modeling_stablelm.py_docs.md)

### `modeling_mistral`

Occurrences: 1

Context: ...embed   # Copied from transformers.models.mistral.modeling_mistral.MistralMLP with Mistral->StableLm class StableLmM...

[View in documentation](modeling_stablelm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...cation,     GradientCheckpointingLayer, ) from ...modeling_outputs import (     BaseModelOutputWithPast,     CausalL...

[View in documentation](modeling_stablelm.py_docs.md)

### `modeling_persimmon`

Occurrences: 1

Context: ...ask   # Copied from transformers.models.persimmon.modeling_persimmon.PersimmonForCausalLM with PERSIMMON->STABLELM,Per...

[View in documentation](modeling_stablelm.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...utWithPast,     CausalLMOutputWithPast, ) from ...modeling_rope_utils import (     ROPE_INIT_FUNCTIONS,     dynamic_rop...

[View in documentation](modeling_stablelm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...NIT_FUNCTIONS,     dynamic_rope_update, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_stablelm.py_docs.md)

### `n_positions`

Occurrences: 1

Context: ...Selected in the range                 `[0, config.n_positions - 1]`.                  [What are position IDs?](...

[View in documentation](modeling_stablelm.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...eat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_stablelm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_stablelm.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modeling_stablelm.py_docs.md)

### `num_heads`

Occurrences: 19

Context: ...rmPerHead(nn.Module):     def __init__(self, dim, num_heads, eps=1e-5, bias=False):         super().__init__(...

[View in documentation](modeling_stablelm.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.num_hidden_layers* layers. Each layer is a [`StableLmDecoderLayer`]...

[View in documentation](modeling_stablelm.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_stablelm.py_docs.md)

### `num_key_value_heads`

Occurrences: 12

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_stablelm.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ....head_dim, bias=config.use_qkv_bias)         self.o_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modeling_stablelm.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     # Ignore copy  ...

[View in documentation](modeling_stablelm.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_stablelm.py_docs.md)

### `output_attentions`

Occurrences: 26

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: bool = False,         use_cache: bool = False,  ...

[View in documentation](modeling_stablelm.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_stablelm.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_stablelm.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_stablelm.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_stablelm.py_docs.md)

### `partial_rotary_factor`

Occurrences: 5

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modeling_stablelm.py_docs.md)

### `partial_rotation_size`

Occurrences: 1

Context: ...sin,                 "cos": cos,                 "partial_rotation_size": self.rotary_ndims,                 "cache_posit...

[View in documentation](modeling_stablelm.py_docs.md)

### `past_key_values`

Occurrences: 31

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_stablelm.py_docs.md)

### `past_key_values_length`

Occurrences: 1

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 is_training=sel...

[View in documentation](modeling_stablelm.py_docs.md)

### `past_seen_tokens`

Occurrences: 6

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_stablelm.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_stablelm.py_docs.md)

### `position_ids`

Occurrences: 29

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_stablelm.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_stablelm.py_docs.md)

### `post_attention_layernorm`

Occurrences: 3

Context: ...den_size, eps=config.layer_norm_eps)         self.post_attention_layernorm = None         if not self.use_parallel_residual:...

[View in documentation](modeling_stablelm.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modeling_stablelm.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_stablelm.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_stablelm.py_docs.md)

### `q_layernorm`

Occurrences: 2

Context: ...rm         if self.qk_layernorm:             self.q_layernorm = StableLmLayerNormPerHead(self.head_dim, self.nu...

[View in documentation](modeling_stablelm.py_docs.md)

### `q_len`

Occurrences: 5

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_stablelm.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...`: {self.num_heads})."             )         self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_stablelm.py_docs.md)

### `qk_layernorm`

Occurrences: 4

Context: ...size, self.hidden_size, bias=False)          self.qk_layernorm = config.qk_layernorm         if self.qk_layernor...

[View in documentation](modeling_stablelm.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modeling_stablelm.py_docs.md)

### `query_pass`

Occurrences: 2

Context: ...cos, sin = position_embeddings         query_rot, query_pass = (             query_states[..., : self.rotary_n...

[View in documentation](modeling_stablelm.py_docs.md)

### `query_rot`

Occurrences: 4

Context: ...)          cos, sin = position_embeddings         query_rot, query_pass = (             query_states[..., : s...

[View in documentation](modeling_stablelm.py_docs.md)

### `query_states`

Occurrences: 9

Context: ...    bsz, q_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modeling_stablelm.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: StableLmConfig, ...

[View in documentation](modeling_stablelm.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_stablelm.py_docs.md)

### `repeat_kv`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_stablelm.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...r dinner?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_stablelm.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_stablelm.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_stablelm.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modeling_stablelm.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_stablelm.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ... self.gradient_checkpointing = False         self.rotary_emb = StableLmRotaryEmbedding(config=self.config)    ...

[View in documentation](modeling_stablelm.py_docs.md)

### `rotary_ndims`

Occurrences: 6

Context: ...m_heads // self.num_key_value_heads          self.rotary_ndims = int(self.head_dim * config.partial_rotary_facto...

[View in documentation](modeling_stablelm.py_docs.md)

### `rotate_half`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_stablelm.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_stablelm.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = StableLmAttention(config, layer_idx=layer_idx) ...

[View in documentation](modeling_stablelm.py_docs.md)

### `self_attn_output`

Occurrences: 3

Context: ...(hidden_states)          # Self Attention         self_attn_output, self_attn_weights = self.self_attn(             ...

[View in documentation](modeling_stablelm.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...       # Self Attention         self_attn_output, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_stablelm.py_docs.md)

### `seq_len`

Occurrences: 9

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_stablelm.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...rotary_ndims :],         )         # [batch_size, seq_length, num_heads, head_dim // config.partial_rotary_fac...

[View in documentation](modeling_stablelm.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...    cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):                 Indices depicting...

[View in documentation](modeling_stablelm.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_stablelm.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...aling to float was ever done for StableLm         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_stablelm.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modeling_stablelm.py_docs.md)

### `states_per_heads`

Occurrences: 2

Context: ...h_size, 1, seq_len, head_dim] * num_heads         states_per_heads = torch.split(hidden_states, 1, dim=1)         # ...

[View in documentation](modeling_stablelm.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...tableLmConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["StableLmDecoderL...

[View in documentation](modeling_stablelm.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_stablelm.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modeling_stablelm.py_docs.md)

### `torch`

Occurrences: 91

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ...activations import ...

[View in documentation](modeling_stablelm.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers`

Occurrences: 13

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding ...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers.models.gpt_neox.modeling_gpt_neox.GPTNeoXLayer.forward`

Occurrences: 1

Context: ...tion_embeddings,         )          # copied from transformers.models.gpt_neox.modeling_gpt_neox.GPTNeoXLayer.forward         if self.use_parallel_residual:           ...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...ions=all_self_attns,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaForCausalLM.__init__`

Occurrences: 1

Context: ...: "model.embed_tokens.weight"}      # Copied from transformers.models.llama.modeling_llama.LlamaForCausalLM.__init__ with LLAMA->STABLELM,Llama->StableLm     def __in...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->StableLm class StableLmRotaryEmbeddin...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers.models.llama.modeling_llama.apply_rotary_pos_emb`

Occurrences: 1

Context: ...turn torch.cat((-x2, x1), dim=-1)   # Copied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers.models.llama.modeling_llama.eager_attention_forward`

Occurrences: 1

Context: ...ue_heads * n_rep, slen, head_dim)   # Copied from transformers.models.llama.modeling_llama.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers.models.llama.modeling_llama.repeat_kv`

Occurrences: 1

Context: ...norms, states_per_heads)], dim=1)   # Copied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers.models.llama.modeling_llama.rotate_half`

Occurrences: 1

Context: ...e=x.dtype), sin.to(dtype=x.dtype)   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers.models.mistral.modeling_mistral.MistralMLP`

Occurrences: 1

Context: ... sin)     return q_embed, k_embed   # Copied from transformers.models.mistral.modeling_mistral.MistralMLP with Mistral->StableLm class StableLmMLP(nn.Modul...

[View in documentation](modeling_stablelm.py_docs.md)

### `transformers.models.persimmon.modeling_persimmon.PersimmonForCausalLM`

Occurrences: 1

Context: ...    )          return causal_mask   # Copied from transformers.models.persimmon.modeling_persimmon.PersimmonForCausalLM with PERSIMMON->STABLELM,Persimmon->StableLm clas...

[View in documentation](modeling_stablelm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_stablelm.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_stablelm.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_stablelm.py_docs.md)

### `use_cache`

Occurrences: 20

Context: ...         output_attentions: bool = False,         use_cache: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_stablelm.py_docs.md)

### `use_parallel_residual`

Occurrences: 4

Context: ...dx: int):         super().__init__()         self.use_parallel_residual = config.use_parallel_residual         self.hidde...

[View in documentation](modeling_stablelm.py_docs.md)

### `use_qkv_bias`

Occurrences: 3

Context: ...size, self.num_heads * self.head_dim, bias=config.use_qkv_bias)         self.k_proj = nn.Linear(self.hidden_size...

[View in documentation](modeling_stablelm.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_stablelm.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ....head_dim, bias=config.use_qkv_bias)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_stablelm.py_docs.md)

### `value_states`

Occurrences: 8

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_stablelm.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_stablelm.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_stablelm.py_docs.md)

