# Keywords: modeling_minimax.py

**File**: `src/transformers/models/minimax/modeling_minimax.py`
**Keywords extracted**: 283

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_minimax.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_minimax.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, MiniMaxForCausalLM          >>> model = MiniMaxF...

[View in documentation](modeling_minimax.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_minimax.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...s under the License.  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_minimax.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_minimax.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 4

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import (     GenericForQu...

[View in documentation](modeling_minimax.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...npack[FlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_minimax.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_minimax.py_docs.md)

### `GenericForQuestionAnswering`

Occurrences: 2

Context: ...entionKwargs from ...modeling_layers import (     GenericForQuestionAnswering,     GenericForSequenceClassification,     Generi...

[View in documentation](modeling_minimax.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...ers import (     GenericForQuestionAnswering,     GenericForSequenceClassification,     GenericForTokenClassification,     GradientC...

[View in documentation](modeling_minimax.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...wering,     GenericForSequenceClassification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeli...

[View in documentation](modeling_minimax.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeling_outputs import MoeCausalLMOut...

[View in documentation](modeling_minimax.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨 # coding=utf-8 # Copyright 2025 MiniMaxAI and HuggingFace Inc. teams. All rights reserved. # # # Licensed u...

[View in documentation](modeling_minimax.py_docs.md)

### `LongTensor`

Occurrences: 12

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMax`

Occurrences: 3

Context: ...:             raise ValueError(                 f"MiniMax uses cache of its own and is not compatible with ...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class MiniMaxAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxCache`

Occurrences: 5

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class MiniMaxCache(DynamicCache):     def __init__(self):         su...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxConfig`

Occurrences: 9

Context: ...k_model_inputs from .configuration_minimax import MiniMaxConfig   @use_kernel_forward_from_hub("RMSNorm") class M...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxDecoderLayer`

Occurrences: 4

Context: ... hidden_dim)         return hidden_states   class MiniMaxDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxExperts`

Occurrences: 3

Context: ...     return router_scores, router_indices   class MiniMaxExperts(nn.Module):     """Collection of expert weights s...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxForCausalLM`

Occurrences: 4

Context: ...verall_loss * num_experts   @auto_docstring class MiniMaxForCausalLM(MiniMaxPreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxForQuestionAnswering`

Occurrences: 2

Context: ...cation, MiniMaxPreTrainedModel):     pass   class MiniMaxForQuestionAnswering(GenericForQuestionAnswering, MiniMaxPreTrainedMod...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxForSequenceClassification`

Occurrences: 2

Context: ...r_logits=outputs.router_logits,         )   class MiniMaxForSequenceClassification(GenericForSequenceClassification, MiniMaxPreTrain...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxForTokenClassification`

Occurrences: 2

Context: ...cation, MiniMaxPreTrainedModel):     pass   class MiniMaxForTokenClassification(GenericForTokenClassification, MiniMaxPreTrainedM...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxLightningAttention`

Occurrences: 3

Context: ...iMaxCache doesnot support `crop` method")   class MiniMaxLightningAttention(nn.Module):     def __init__(self, config: MiniMa...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxModel`

Occurrences: 3

Context: ...eight, mean=0.0, std=std)   @auto_docstring class MiniMaxModel(MiniMaxPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxPreTrainedModel`

Occurrences: 7

Context: ...     return hidden_states   @auto_docstring class MiniMaxPreTrainedModel(PreTrainedModel):     config: MiniMaxConfig     b...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxRMSNorm`

Occurrences: 6

Context: ...g   @use_kernel_forward_from_hub("RMSNorm") class MiniMaxRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxRotaryEmbedding`

Occurrences: 2

Context: ...   return attn_output, attn_weights_inter   class MiniMaxRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxSparseMoeBlock`

Occurrences: 2

Context: ...ype))          return final_hidden_states   class MiniMaxSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_minimax.py_docs.md)

### `MiniMaxTopKRouter`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class MiniMaxTopKRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_minimax.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [MiniMaxDecoderLayer(config, layer_i...

[View in documentation](modeling_minimax.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...kpointingLayer, ) from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_minimax.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 4

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_minimax.py_docs.md)

### `Optional`

Occurrences: 39

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_minimax.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...ng, can_return_tuple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_minimax i...

[View in documentation](modeling_minimax.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_minimax.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_minimax.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_minimax.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...   def crop(self, max_length: int):         raise RuntimeError("MiniMaxCache doesnot support `crop` method")   c...

[View in documentation](modeling_minimax.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.g...

[View in documentation](modeling_minimax.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_minimax.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_minimax.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...MSNorm") class MiniMaxRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_minimax.py_docs.md)

### `__len__`

Occurrences: 2

Context: ...ear_cache[layer_idx]         return None      def __len__(self):         return max(super().__len__(), len(...

[View in documentation](modeling_minimax.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ngAttention],     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_minimax.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ...self.block_size = config.block_size          self.act_fn = ACT2FN[config.hidden_act]         self.norm = M...

[View in documentation](modeling_minimax.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_minimax.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_minimax.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_minimax.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_minimax.py_docs.md)

### `attention_mask`

Occurrences: 31

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modeling_minimax.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_minimax.py_docs.md)

### `attn_alpha_factor`

Occurrences: 3

Context: ...ningAttention(config, layer_idx)             self.attn_alpha_factor = config.linear_attn_alpha_factor             sel...

[View in documentation](modeling_minimax.py_docs.md)

### `attn_beta_factor`

Occurrences: 3

Context: ... config.linear_attn_alpha_factor             self.attn_beta_factor = config.linear_attn_beta_factor         else:   ...

[View in documentation](modeling_minimax.py_docs.md)

### `attn_output`

Occurrences: 27

Context: ..._mask.unsqueeze(1).unsqueeze(-1), 0)              attn_output = []             for i in range(num_blocks):     ...

[View in documentation](modeling_minimax.py_docs.md)

### `attn_output_inter`

Occurrences: 2

Context: ... inter: Q @ ( K.T @ V ) -> Q * KV                 attn_output_inter = torch.matmul(current_query_states * current_que...

[View in documentation](modeling_minimax.py_docs.md)

### `attn_output_intra`

Occurrences: 2

Context: ...ent_key_states.transpose(-1, -2))                 attn_output_intra = torch.matmul(attn_weights_intra * current_diago...

[View in documentation](modeling_minimax.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_minimax.py_docs.md)

### `attn_weights_inter`

Occurrences: 13

Context: ...# calculated (K.T @ V) and saved as cache         attn_weights_inter = None         if past_key_values is not None:   ...

[View in documentation](modeling_minimax.py_docs.md)

### `attn_weights_intra`

Occurrences: 2

Context: ... intra: ( Q @ K.T ) @ V -> QK * V                 attn_weights_intra = torch.matmul(current_query_states, current_key_...

[View in documentation](modeling_minimax.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import Ou...

[View in documentation](modeling_minimax.py_docs.md)

### `aux_loss`

Occurrences: 5

Context: ...gits, labels, self.vocab_size, **kwargs)          aux_loss = None         if output_router_logits:          ...

[View in documentation](modeling_minimax.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(PreTrainedModel):     config: MiniMaxConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_minimax.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_minimax.py_docs.md)

### `batch_repeat_interleave`

Occurrences: 2

Context: ...per().__len__(), len(self.linear_cache))      def batch_repeat_interleave(self, repeats: int):         for layer_idx in ran...

[View in documentation](modeling_minimax.py_docs.md)

### `batch_select_indices`

Occurrences: 2

Context: ...er_idx].batch_repeat_interleave(repeats)      def batch_select_indices(self, indices: torch.Tensor):         for layer_i...

[View in documentation](modeling_minimax.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ....Tensor], Optional[tuple[torch.Tensor]]]:         batch_size, seq_len, hidden_size = hidden_states.shape      ...

[View in documentation](modeling_minimax.py_docs.md)

### `block_decay`

Occurrences: 2

Context: ..._block_size, :current_block_size]                 block_decay = torch.exp(-self.slope_rate * current_block_size...

[View in documentation](modeling_minimax.py_docs.md)

### `block_size`

Occurrences: 8

Context: ...en_layers = config.num_hidden_layers         self.block_size = config.block_size          self.act_fn = ACT2FN...

[View in documentation](modeling_minimax.py_docs.md)

### `block_size_range`

Occurrences: 5

Context: ...     def decay_factors(self, slope_rate):         block_size_range = torch.arange(self.block_size) + 1          quer...

[View in documentation](modeling_minimax.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_minimax.py_docs.md)

### `cache_position`

Occurrences: 19

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_minimax.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_minimax.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple from ...utils.generic import OutputRecorder, chec...

[View in documentation](modeling_minimax.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_minimax.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...uple from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_minimax import MiniMaxConfig ...

[View in documentation](modeling_minimax.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modeling_minimax.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_minimax.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_minimax.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_minimax.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_minimax.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_minimax.py_docs.md)

### `configuration_minimax`

Occurrences: 1

Context: ...c import OutputRecorder, check_model_inputs from .configuration_minimax import MiniMaxConfig   @use_kernel_forward_from_h...

[View in documentation](modeling_minimax.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_minimax.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_minimax.py_docs.md)

### `crop`

Occurrences: 2

Context: ...layer_idx].batch_select_indices(indices)      def crop(self, max_length: int):         raise RuntimeErro...

[View in documentation](modeling_minimax.py_docs.md)

### `current_attn_output`

Occurrences: 4

Context: ...         # final attention output                 current_attn_output = attn_output_inter + attn_output_intra          ...

[View in documentation](modeling_minimax.py_docs.md)

### `current_attn_weights_inter`

Occurrences: 2

Context: ... = value_states[:, :, i : i + 1]                  current_attn_weights_inter = torch.matmul(current_key_states.transpose(-1, -...

[View in documentation](modeling_minimax.py_docs.md)

### `current_block_size`

Occurrences: 6

Context: ...t_idx + self.block_size, seq_len)                 current_block_size = end_idx - start_idx                  current_qu...

[View in documentation](modeling_minimax.py_docs.md)

### `current_diagonal_decay`

Occurrences: 2

Context: ...ey_decay[:, -current_block_size:]                 current_diagonal_decay = self.diagonal_decay[:, :, :current_block_size, ...

[View in documentation](modeling_minimax.py_docs.md)

### `current_hidden_states`

Occurrences: 6

Context: ...up_proj[expert_idx]).chunk(2, dim=-1)             current_hidden_states = self.act_fn(gate) * up             current_hidd...

[View in documentation](modeling_minimax.py_docs.md)

### `current_key_decay`

Occurrences: 2

Context: ...ery_decay[:, :current_block_size]                 current_key_decay = self.key_decay[:, -current_block_size:]        ...

[View in documentation](modeling_minimax.py_docs.md)

### `current_key_states`

Occurrences: 5

Context: ...y_states[:, :, start_idx:end_idx]                 current_key_states = key_states[:, :, start_idx:end_idx]            ...

[View in documentation](modeling_minimax.py_docs.md)

### `current_query_decay`

Occurrences: 2

Context: ..._states[:, :, start_idx:end_idx]                  current_query_decay = self.query_decay[:, :current_block_size]       ...

[View in documentation](modeling_minimax.py_docs.md)

### `current_query_states`

Occurrences: 5

Context: ...block_size = end_idx - start_idx                  current_query_states = query_states[:, :, start_idx:end_idx]          ...

[View in documentation](modeling_minimax.py_docs.md)

### `current_state`

Occurrences: 2

Context: ... torch.where(expert_mask[expert_idx])             current_state = hidden_states[token_idx]             gate, up =...

[View in documentation](modeling_minimax.py_docs.md)

### `current_value_states`

Occurrences: 5

Context: ...y_states[:, :, start_idx:end_idx]                 current_value_states = value_states[:, :, start_idx:end_idx]          ...

[View in documentation](modeling_minimax.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPast = self.m...

[View in documentation](modeling_minimax.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_minimax.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelOutputWithPas...

[View in documentation](modeling_minimax.py_docs.md)

### `decay_factors`

Occurrences: 2

Context: ...    query_decay, key_decay, diagonal_decay = self.decay_factors(slope_rate)          self.register_buffer("slope_...

[View in documentation](modeling_minimax.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers:             if decoder_layer.laye...

[View in documentation](modeling_minimax.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_minimax.py_docs.md)

### `diagonal_decay`

Occurrences: 15

Context: ....get_slope_rate()         query_decay, key_decay, diagonal_decay = self.decay_factors(slope_rate)          self.re...

[View in documentation](modeling_minimax.py_docs.md)

### `down_proj`

Occurrences: 3

Context: ....intermediate_dim, self.hidden_dim))         self.down_proj = nn.Parameter(torch.empty(self.num_experts, self...

[View in documentation](modeling_minimax.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_minimax.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_minimax.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_minimax.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...ter_noise > 0:             hidden_states *= torch.empty_like(hidden_states).uniform_(1.0 - self.jitter_noise, ...

[View in documentation](modeling_minimax.py_docs.md)

### `end_idx`

Occurrences: 5

Context: ...  start_idx = i * self.block_size                 end_idx = min(start_idx + self.block_size, seq_len)      ...

[View in documentation](modeling_minimax.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_minimax.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...t_mask = expert_mask.permute(2, 1, 0)             expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_minimax.py_docs.md)

### `expert_idx`

Occurrences: 8

Context: ...mask.sum(dim=(-1, -2)), 0).nonzero()          for expert_idx in expert_hit:             expert_idx = expert_id...

[View in documentation](modeling_minimax.py_docs.md)

### `expert_mask`

Occurrences: 9

Context: ...hape[1]         with torch.no_grad():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_cl...

[View in documentation](modeling_minimax.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_minimax.py_docs.md)

### `final_hidden_states`

Occurrences: 4

Context: ...hts: torch.Tensor,     ) -> torch.Tensor:         final_hidden_states = torch.zeros_like(hidden_states)         num_exp...

[View in documentation](modeling_minimax.py_docs.md)

### `forward`

Occurrences: 11

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_minimax.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...rCausalLM          >>> model = MiniMaxForCausalLM.from_pretrained("MiniMaxAI/MiniMax-Text-01-hf")         >>> token...

[View in documentation](modeling_minimax.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...yers:             if decoder_layer.layer_type == "full_attention":                 input_attention_mask = causal_m...

[View in documentation](modeling_minimax.py_docs.md)

### `full_attn_alpha_factor`

Occurrences: 1

Context: ..._idx)             self.attn_alpha_factor = config.full_attn_alpha_factor             self.attn_beta_factor = config.full_a...

[View in documentation](modeling_minimax.py_docs.md)

### `full_attn_beta_factor`

Occurrences: 1

Context: ...factor             self.attn_beta_factor = config.full_attn_beta_factor      def forward(         self,         hidden_st...

[View in documentation](modeling_minimax.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...es,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_minimax.py_docs.md)

### `gate_up_proj`

Occurrences: 3

Context: ...diate_dim = config.intermediate_size         self.gate_up_proj = nn.Parameter(torch.empty(self.num_experts, 2 * ...

[View in documentation](modeling_minimax.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_minimax.py_docs.md)

### `get_linear_cache`

Occurrences: 2

Context: ...f.linear_cache[layer_idx] = linear_cache      def get_linear_cache(self, layer_idx: int):         if layer_idx < len...

[View in documentation](modeling_minimax.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_minimax.py_docs.md)

### `get_slope_rate`

Occurrences: 2

Context: ....head_dim, bias=False)          slope_rate = self.get_slope_rate()         query_decay, key_decay, diagonal_decay ...

[View in documentation](modeling_minimax.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...iniMaxRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_minimax.py_docs.md)

### `head_dim`

Occurrences: 28

Context: ...)         self.layer_idx = layer_idx         self.head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modeling_minimax.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...g.block_size          self.act_fn = ACT2FN[config.hidden_act]         self.norm = MiniMaxRMSNorm(self.head_dim...

[View in documentation](modeling_minimax.py_docs.md)

### `hidden_dim`

Occurrences: 8

Context: ...m_experts = config.num_local_experts         self.hidden_dim = config.hidden_size         self.weight = nn.Par...

[View in documentation](modeling_minimax.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_minimax.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ...MiniMaxRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         MiniMaxRMSNorm is...

[View in documentation](modeling_minimax.py_docs.md)

### `hidden_states`

Occurrences: 73

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_minimax.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...expert_idx, None]             final_hidden_states.index_add_(0, token_idx, current_hidden_states.to(final_hidd...

[View in documentation](modeling_minimax.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_minimax.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...)._init_weights(module)         std = self.config.initializer_range         if isinstance(module, MiniMaxExperts):   ...

[View in documentation](modeling_minimax.py_docs.md)

### `input_attention_mask`

Occurrences: 3

Context: ...r.layer_type == "full_attention":                 input_attention_mask = causal_mask             else:                 #...

[View in documentation](modeling_minimax.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_minimax.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...tion(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_minimax.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...l_inputs()     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_minimax.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ... MiniMaxAttention(config, layer_idx)         self.input_layernorm = MiniMaxRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_minimax.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_minimax.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ...ey_values: Optional[MiniMaxCache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_minimax.py_docs.md)

### `intermediate_dim`

Occurrences: 3

Context: ...self.hidden_dim = config.hidden_size         self.intermediate_dim = config.intermediate_size         self.gate_up_p...

[View in documentation](modeling_minimax.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ...idden_size         self.intermediate_dim = config.intermediate_size         self.gate_up_proj = nn.Parameter(torch.em...

[View in documentation](modeling_minimax.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...er   class MiniMaxRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_minimax.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_minimax.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...n_dropout = config.attention_dropout         self.is_causal = True         self.q_proj = nn.Linear(config.hid...

[View in documentation](modeling_minimax.py_docs.md)

### `jitter_noise`

Occurrences: 4

Context: ...f.top_k = config.num_experts_per_tok         self.jitter_noise = config.router_jitter_noise         self.gate = ...

[View in documentation](modeling_minimax.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_minimax.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...n_heads * self.head_dim, bias=False)         self.k_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_minimax.py_docs.md)

### `key_decay`

Occurrences: 6

Context: ...rate = self.get_slope_rate()         query_decay, key_decay, diagonal_decay = self.decay_factors(slope_rate) ...

[View in documentation](modeling_minimax.py_docs.md)

### `key_states`

Occurrences: 14

Context: ..._heads, 3 * self.head_dim)          query_states, key_states, value_states = torch.split(qkv_states, self.head...

[View in documentation](modeling_minimax.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_minimax.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_minimax.py_docs.md)

### `layer_idx`

Occurrences: 35

Context: ...orch.Tensor] = []      def set_linear_cache(self, layer_idx, linear_cache):         # There may be skipped la...

[View in documentation](modeling_minimax.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...router_logits": OutputRecorder(MiniMaxTopKRouter, layer_name="mlp.gate", index=0),         "hidden_states": Mi...

[View in documentation](modeling_minimax.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: MoeModelO...

[View in documentation](modeling_minimax.py_docs.md)

### `layer_type`

Occurrences: 3

Context: ...          self.layer_idx = layer_idx         self.layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modeling_minimax.py_docs.md)

### `layer_types`

Occurrences: 2

Context: ..._idx = layer_idx         self.layer_type = config.layer_types[layer_idx] if hasattr(config, "layer_types") else...

[View in documentation](modeling_minimax.py_docs.md)

### `linear_attention`

Occurrences: 1

Context: ...seMoeBlock(config)         if self.layer_type == "linear_attention":             self.self_attn = MiniMaxLightningAt...

[View in documentation](modeling_minimax.py_docs.md)

### `linear_attn_alpha_factor`

Occurrences: 1

Context: ..._idx)             self.attn_alpha_factor = config.linear_attn_alpha_factor             self.attn_beta_factor = config.linear...

[View in documentation](modeling_minimax.py_docs.md)

### `linear_attn_beta_factor`

Occurrences: 1

Context: ...factor             self.attn_beta_factor = config.linear_attn_beta_factor         else:             self.self_attn = MiniMa...

[View in documentation](modeling_minimax.py_docs.md)

### `linear_cache`

Occurrences: 14

Context: ...__(self):         super().__init__()         self.linear_cache: list[torch.Tensor] = []      def set_linear_cach...

[View in documentation](modeling_minimax.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_minimax.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ... past_key_values=past_key_values,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_minimax.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_minimax.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits, labels, self.vocab_size, **kwargs)       ...

[View in documentation](modeling_minimax.py_docs.md)

### `mask_function`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          mask_function = create_causal_mask if self.config.sliding_windo...

[View in documentation](modeling_minimax.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...ensor                 value_states = value_states.masked_fill(~attention_mask.unsqueeze(1).unsqueeze(-1), 0)   ...

[View in documentation](modeling_minimax.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_minimax.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...batch_select_indices(indices)      def crop(self, max_length: int):         raise RuntimeError("MiniMaxCache d...

[View in documentation](modeling_minimax.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_minimax.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_minimax.py_docs.md)

### `mlp_alpha_factor`

Occurrences: 3

Context: ...ttr(config, "layer_types") else None         self.mlp_alpha_factor = config.mlp_alpha_factor         self.mlp_beta_f...

[View in documentation](modeling_minimax.py_docs.md)

### `mlp_beta_factor`

Occurrences: 3

Context: ...pha_factor = config.mlp_alpha_factor         self.mlp_beta_factor = config.mlp_beta_factor         self.mlp = MiniM...

[View in documentation](modeling_minimax.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_minimax.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import (     GenericForQuestionAnswering,     Gen...

[View in documentation](modeling_minimax.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...cation,     GradientCheckpointingLayer, ) from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modeling_minimax.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_minimax.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_minimax.py_docs.md)

### `modular_minimax`

Occurrences: 2

Context: ...ly generated from src/transformers/models/minimax/modular_minimax.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_minimax.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_minimax.py_docs.md)

### `next_attn_weights_inter`

Occurrences: 2

Context: ...hts_inter for next block or cache                 next_attn_weights_inter = torch.matmul(                     (current_key_...

[View in documentation](modeling_minimax.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_minimax.py_docs.md)

### `num_attention_heads`

Occurrences: 18

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         self.num_attention_heads = config.num_att...

[View in documentation](modeling_minimax.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...eq_len, hidden_size = hidden_states.shape         num_blocks = (seq_len + self.block_size - 1) // self.block_s...

[View in documentation](modeling_minimax.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...t_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)             expert_mask = expert...

[View in documentation](modeling_minimax.py_docs.md)

### `num_experts`

Occurrences: 20

Context: ...f.top_k = config.num_experts_per_tok         self.num_experts = config.num_local_experts         self.hidden_di...

[View in documentation](modeling_minimax.py_docs.md)

### `num_experts_per_tok`

Occurrences: 5

Context: ...   super().__init__()         self.top_k = config.num_experts_per_tok         self.num_experts = config.num_local_exper...

[View in documentation](modeling_minimax.py_docs.md)

### `num_hidden_layers`

Occurrences: 8

Context: ...n_heads = config.num_attention_heads         self.num_hidden_layers = config.num_hidden_layers         self.block_siz...

[View in documentation](modeling_minimax.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_minimax.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_minimax.py_docs.md)

### `num_local_experts`

Occurrences: 3

Context: ...experts_per_tok         self.num_experts = config.num_local_experts         self.hidden_dim = config.hidden_size     ...

[View in documentation](modeling_minimax.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.o_proj = nn.Linear(config.num_attention_heads * self.hea...

[View in documentation](modeling_minimax.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...():             expert_mask = torch.nn.functional.one_hot(top_k_index, num_classes=num_experts + 1)        ...

[View in documentation](modeling_minimax.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_minimax.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_minimax.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ads * self.head_dim * 3, bias=False)         self.out_proj = nn.Linear(self.num_attention_heads * self.head_...

[View in documentation](modeling_minimax.py_docs.md)

### `output_gate`

Occurrences: 2

Context: ...dim, config.hidden_size, bias=False)         self.output_gate = nn.Linear(config.hidden_size, self.num_attentio...

[View in documentation](modeling_minimax.py_docs.md)

### `output_router_logits`

Occurrences: 8

Context: ...        use_cache: Optional[bool] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_minimax.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_minimax.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_minimax.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_minimax.py_docs.md)

### `past_key_values`

Occurrences: 31

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_minimax.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_minimax.py_docs.md)

### `position_embeddings`

Occurrences: 9

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_minimax.py_docs.md)

### `position_ids`

Occurrences: 25

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_minimax.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_minimax.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = MiniMaxRMSNorm(config.hidden_size, eps=config.r...

[View in documentation](modeling_minimax.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     def forward(    ...

[View in documentation](modeling_minimax.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_minimax.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_minimax.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ropout         self.is_causal = True         self.q_proj = nn.Linear(config.hidden_size, config.num_attent...

[View in documentation](modeling_minimax.py_docs.md)

### `qkv_proj`

Occurrences: 2

Context: ...head_dim * self.num_attention_heads)         self.qkv_proj = nn.Linear(config.hidden_size, self.num_attentio...

[View in documentation](modeling_minimax.py_docs.md)

### `qkv_states`

Occurrences: 4

Context: ... self.block_size - 1) // self.block_size          qkv_states = self.act_fn(self.qkv_proj(hidden_states))      ...

[View in documentation](modeling_minimax.py_docs.md)

### `query_decay`

Occurrences: 6

Context: ...       slope_rate = self.get_slope_rate()         query_decay, key_decay, diagonal_decay = self.decay_factors(s...

[View in documentation](modeling_minimax.py_docs.md)

### `query_states`

Occurrences: 9

Context: ....num_attention_heads, 3 * self.head_dim)          query_states, key_states, value_states = torch.split(qkv_state...

[View in documentation](modeling_minimax.py_docs.md)

### `register_buffer`

Occurrences: 6

Context: ...ay = self.decay_factors(slope_rate)          self.register_buffer("slope_rate", slope_rate)         self.register_b...

[View in documentation](modeling_minimax.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...r_cache[layer_idx] = self.linear_cache[layer_idx].repeat_interleave(repeats, dim=0)             else:                ...

[View in documentation](modeling_minimax.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_minimax.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_minimax.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...m = MiniMaxRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = MiniMaxR...

[View in documentation](modeling_minimax.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_minimax.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_minimax.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_minimax.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_minimax.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = MiniMaxRotaryEmbedding(config=config)         s...

[View in documentation](modeling_minimax.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_minimax.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 3

Context: ...size, config.vocab_size, bias=False)         self.router_aux_loss_coef = config.router_aux_loss_coef         self.num_ex...

[View in documentation](modeling_minimax.py_docs.md)

### `router_indices`

Occurrences: 3

Context: ...logits.float(), dim=-1)         router_top_value, router_indices = torch.topk(router_logits, self.top_k, dim=-1)  ...

[View in documentation](modeling_minimax.py_docs.md)

### `router_jitter_noise`

Occurrences: 1

Context: ...xperts_per_tok         self.jitter_noise = config.router_jitter_noise         self.gate = MiniMaxTopKRouter(config)    ...

[View in documentation](modeling_minimax.py_docs.md)

### `router_logits`

Occurrences: 9

Context: ...idden_states.reshape(-1, self.hidden_dim)         router_logits = F.linear(hidden_states, self.weight)  # (seq_le...

[View in documentation](modeling_minimax.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_minimax.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_minimax.py_docs.md)

### `router_scores`

Occurrences: 2

Context: ...outer_top_value.sum(dim=-1, keepdim=True)         router_scores = torch.zeros_like(router_logits).scatter_(1, rou...

[View in documentation](modeling_minimax.py_docs.md)

### `router_top_value`

Occurrences: 4

Context: ...al.softmax(router_logits.float(), dim=-1)         router_top_value, router_indices = torch.topk(router_logits, self....

[View in documentation](modeling_minimax.py_docs.md)

### `routing_weights`

Occurrences: 4

Context: ...vice) for layer_gate in gate_logits], dim=0)      routing_weights = torch.nn.functional.softmax(concatenated_gate_l...

[View in documentation](modeling_minimax.py_docs.md)

### `selected_experts`

Occurrences: 2

Context: ...softmax(concatenated_gate_logits, dim=-1)      _, selected_experts = torch.topk(routing_weights, top_k, dim=-1)     ...

[View in documentation](modeling_minimax.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = MiniMaxAttention(config, layer_idx)         sel...

[View in documentation](modeling_minimax.py_docs.md)

### `seq_len`

Occurrences: 13

Context: ...tional[tuple[torch.Tensor]]]:         batch_size, seq_len, hidden_size = hidden_states.shape         num_bl...

[View in documentation](modeling_minimax.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ...[torch.Tensor, torch.Tensor]:         batch_size, sequence_length, hidden_dim = hidden_states.shape         if self...

[View in documentation](modeling_minimax.py_docs.md)

### `set_linear_cache`

Occurrences: 2

Context: ...lf.linear_cache: list[torch.Tensor] = []      def set_linear_cache(self, layer_idx, linear_cache):         # There m...

[View in documentation](modeling_minimax.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_minimax.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_minimax.py_docs.md)

### `sliding_window`

Occurrences: 3

Context: ...ut,             scaling=self.scaling,             sliding_window=getattr(self.config, "sliding_window", None),  # ...

[View in documentation](modeling_minimax.py_docs.md)

### `slope_rate`

Occurrences: 10

Context: ...ntion_heads * self.head_dim, bias=False)          slope_rate = self.get_slope_rate()         query_decay, key_...

[View in documentation](modeling_minimax.py_docs.md)

### `start_idx`

Occurrences: 6

Context: ...      for i in range(num_blocks):                 start_idx = i * self.block_size                 end_idx = m...

[View in documentation](modeling_minimax.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...MiniMaxConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["MiniMaxDecoderLa...

[View in documentation](modeling_minimax.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ..._experts:                 continue             _, token_idx = torch.where(expert_mask[expert_idx])           ...

[View in documentation](modeling_minimax.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_minimax.py_docs.md)

### `top_k`

Occurrences: 9

Context: ... config):         super().__init__()         self.top_k = config.num_experts_per_tok         self.num_exp...

[View in documentation](modeling_minimax.py_docs.md)

### `top_k_index`

Occurrences: 4

Context: ...elf,         hidden_states: torch.Tensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tenso...

[View in documentation](modeling_minimax.py_docs.md)

### `top_k_weights`

Occurrences: 5

Context: ...ensor,         top_k_index: torch.Tensor,         top_k_weights: torch.Tensor,     ) -> torch.Tensor:         fin...

[View in documentation](modeling_minimax.py_docs.md)

### `torch`

Occurrences: 128

Context: ...llable from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_minimax.py_docs.md)

### `torch.nn.functional`

Occurrences: 5

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_minimax.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/minimax/modular_minimax.py. #             ...

[View in documentation](modeling_minimax.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_minimax.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_minimax.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_minimax.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_minimax.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...e_heads * self.head_dim, bias=False)         self.v_proj = nn.Linear(config.hidden_size, config.num_key_va...

[View in documentation](modeling_minimax.py_docs.md)

### `value_states`

Occurrences: 14

Context: ...self.head_dim)          query_states, key_states, value_states = torch.split(qkv_states, self.head_dim, dim=3)  ...

[View in documentation](modeling_minimax.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_minimax.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_minimax.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...m=-1, keepdim=True)         router_scores = torch.zeros_like(router_logits).scatter_(1, router_indices, router...

[View in documentation](modeling_minimax.py_docs.md)

