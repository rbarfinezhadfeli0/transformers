# Keywords: modeling_recurrent_gemma.py

**File**: `src/transformers/models/recurrent_gemma/modeling_recurrent_gemma.py`
**Keywords extracted**: 228

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...generation import GenerationMixin from .....

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 2

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, RecurrentGemmaForCausalLM          >>> model = R...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithNoAttention, CausalLMOutput from ...modeling_rope_utils impor...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...tivations import ACT2FN from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ntionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Google Inc. HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 1

Context: ...ied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->RecurrentGemma class RecurrentGemmaRo...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `LongTensor`

Occurrences: 10

Context: ...orch.Tensor,         position_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [RecurrentGemmaDecoderLayer(config, ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `NaNs`

Occurrences: 1

Context: ...rivatives of         # `sqrt` in order to prevent NaNs during training in bfloat16. TODO a bit annoying ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `Optional`

Occurrences: 28

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch RecurrentGemma model."""  import math from collec...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemma`

Occurrences: 5

Context: ...s and # limitations under the License. """PyTorch RecurrentGemma model."""  import math from collections.abc impor...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaConfig`

Occurrences: 6

Context: ...racing from .configuration_recurrent_gemma import RecurrentGemmaConfig   logger = logging.get_logger(__name__) _MAX_SQRT...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaDecoderLayer`

Occurrences: 3

Context: ..._proj(gate * self.up_proj(hidden_states))   class RecurrentGemmaDecoderLayer(GradientCheckpointingLayer):     """Griffin and H...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaForCausalLM`

Occurrences: 4

Context: ...RecurrentGemma,llama->gemma @auto_docstring class RecurrentGemmaForCausalLM(RecurrentGemmaPreTrainedModel, GenerationMixin): ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaMlp`

Occurrences: 2

Context: ..."attention": RecurrentGemmaSdpaAttention}   class RecurrentGemmaMlp(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaModel`

Occurrences: 3

Context: ...ice, dtype):         pass   @auto_docstring class RecurrentGemmaModel(RecurrentGemmaPreTrainedModel):     def __init__(...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class RecurrentGemmaPreTrainedModel(PreTrainedModel):     config: RecurrentGemmaConfi...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaRMSNorm`

Occurrences: 5

Context: ...mma.GemmaRMSNorm with Gemma->RecurrentGemma class RecurrentGemmaRMSNorm(nn.Module):     def __init__(self, dim: int, eps:...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaRecurrentBlock`

Occurrences: 3

Context: ...n contextualized_states, recurrent_states   class RecurrentGemmaRecurrentBlock(nn.Module):     """Griffin and Hawk's recurrent b...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaRglru`

Occurrences: 3

Context: ...ad_output / torch.sqrt(clipped_x_times_4)   class RecurrentGemmaRglru(nn.Module):     """A Real-Gated Linear Recurrent ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaRotaryEmbedding`

Occurrences: 3

Context: ...aRotaryEmbedding with Llama->RecurrentGemma class RecurrentGemmaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `RecurrentGemmaSdpaAttention`

Occurrences: 3

Context: ..._key_value_heads * n_rep, slen, head_dim)   class RecurrentGemmaSdpaAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `SqrtBoundDerivative`

Occurrences: 2

Context: ... k_out, v_out         return k_out, v_out   class SqrtBoundDerivative(torch.autograd.Function):     """Computes a squar...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...if self.rope_type != "default":             raise ValueError(                 f"RecurrentGemmaRotaryEmbedding ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...a class RecurrentGemmaRMSNorm(nn.Module):     def __init__(self, dim: int, eps: float = 1e-6):         super...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ... with eager for now      @torch.no_grad()     def _init_weights(self, module):         std = math.sqrt(self.confi...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `_norm`

Occurrences: 2

Context: ....weight = nn.Parameter(torch.zeros(dim))      def _norm(self, x):         return x * torch.rsqrt(x.pow(2)...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `_rnn_scan`

Occurrences: 2

Context: ...)          hidden_states, recurrent_states = self._rnn_scan(             hidden_states=normalized_x,         ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `_setup_cache`

Occurrences: 5

Context: ...(attn_output)         return attn_output      def _setup_cache(self, batch_size, device, dtype=None):         if...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `_update_cache`

Occurrences: 2

Context: ...tion}             key_states, value_states = self._update_cache(key_states, value_states, **cache_kwargs)        ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(attention_mask, inputs_embeds, cache_position)   ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `a_square`

Occurrences: 2

Context: ...rent_gate = torch.exp(log_recurrent_gate)         a_square = torch.exp(2 * log_recurrent_gate)          # Ga...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `acc_dtype`

Occurrences: 8

Context: ...urrent_states: Union[torch.Tensor, None],         acc_dtype: torch.dtype = torch.float32,     ) -> tuple[torc...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ...rg_lru = RecurrentGemmaRglru(config)         self.act_fn = ACT2FN[config.hidden_activation]          self....

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...elf.normalizer.type(hidden_states.dtype)          all_hidden_states = () if output_hidden_states else None         fo...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 3

Context: ...ied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `attention_bias`

Occurrences: 3

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...nit__()         self.config = config         self.attention_dropout = config.attention_dropout         self.hidden_si...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `attention_mask`

Occurrences: 20

Context: ...n_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         cache_pos...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ....rope_type}"             )         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `attention_window_size`

Occurrences: 14

Context: ...batch_size, self.num_key_value_heads, self.config.attention_window_size, self.head_dim)         self.value_states = torch...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ...           value_states.contiguous(),             attn_mask=causal_mask,  # pretty much a must for sliding wi...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...al_mask[:, :, :, : key_states.shape[-2]]          attn_output = torch.nn.functional.scaled_dot_product_attentio...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.import_utils import is_tra...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `backward`

Occurrences: 2

Context: ...  return torch.sqrt(x)      @staticmethod     def backward(ctx, grad_output: torch.Tensor) -> torch.Tensor: ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ainedModel):     config: RecurrentGemmaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `block_width`

Occurrences: 8

Context: ...n_heads = config.num_attention_heads         self.block_width = config.lru_width // self.num_attention_heads   ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `cache_kwargs`

Occurrences: 4

Context: ...ache and hasattr(self, "key_states"):             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `cache_position`

Occurrences: 29

Context: ...tion_mask: Optional[torch.Tensor] = None,         cache_position: Optional[torch.LongTensor] = None,         use_c...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `cache_shape`

Occurrences: 3

Context: ...e if dtype is not None else torch.float32         cache_shape = (batch_size, self.num_key_value_heads, self.con...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `causal_mask`

Occurrences: 20

Context: ...value_states, self.num_key_value_groups)          causal_mask = attention_mask         if attention_mask is not...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `channel_pre_norm`

Occurrences: 2

Context: ...ayers_block_type[layer_idx]](config)         self.channel_pre_norm = RecurrentGemmaRMSNorm(config.hidden_size, eps=c...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "What is your favorite condimen...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...yTorch RecurrentGemma model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `configuration_recurrent_gemma`

Occurrences: 1

Context: ...rom ...utils.import_utils import is_tracing from .configuration_recurrent_gemma import RecurrentGemmaConfig   logger = logging.ge...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `contextualized_states`

Occurrences: 7

Context: ...ype(acc_dtype)              else:                 contextualized_states = recurrent_gate.type(acc_dtype) * recurrent_stat...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `conv_state`

Occurrences: 3

Context: ...en]             else:  # decoding                 conv_state = torch.cat((self.conv1d_state, x_branch), -1)   ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ..., self.intermediate_size, bias=True)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `dropout_p`

Occurrences: 1

Context: ...ch a must for sliding window backend!             dropout_p=self.attention_dropout if self.training else 0.0,...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...CausalLMOutput from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...t_gate_bias)              recurrent_param = torch.empty_like(module.recurrent_param).uniform_(0.9**2 + 1e-8, 0...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...loat())         return output.type_as(x)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...al = torch.full((sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=device)         ca...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `final_norm`

Occurrences: 2

Context: ...config.num_hidden_layers)]         )         self.final_norm = RecurrentGemmaRMSNorm(config.hidden_size, eps=c...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `final_w_init_variance_scale`

Occurrences: 2

Context: ...n_size))              std = math.sqrt(self.config.final_w_init_variance_scale / self.config.hidden_size)             init.norma...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `forward`

Occurrences: 11

Context: ...ow(2).mean(-1, keepdim=True) + self.eps)      def forward(self, x):         output = self._norm(x.float()) ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...LM          >>> model = RecurrentGemmaForCausalLM.from_pretrained("google/recurrentgemma-2b")         >>> tokenizer...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...size = config.intermediate_size // 2         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `gated_inputs`

Occurrences: 2

Context: ...ecurrent_gate)          # Gate the input.         gated_inputs = activations * input_gate          # Apply gamma...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ma import RecurrentGemmaConfig   logger = logging.get_logger(__name__) _MAX_SQRT_GRADIENT = 1000.0   # Copied ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `grad_output`

Occurrences: 2

Context: ....sqrt(x)      @staticmethod     def backward(ctx, grad_output: torch.Tensor) -> torch.Tensor:         """The ba...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.gradient_checkpointing = False          self.register_buffer(           ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `head_dim`

Occurrences: 22

Context: ...ttr(config, "partial_rotary_factor", 1.0)         head_dim = getattr(config, "head_dim", None) or config.hid...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `hidden_activation`

Occurrences: 2

Context: ...Rglru(config)         self.act_fn = ACT2FN[config.hidden_activation]          self.conv1d_state = None      def forwa...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `hidden_size`

Occurrences: 31

Context: ...dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(h...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `hidden_states`

Occurrences: 64

Context: ...dels.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.import_utils import is_tracing from .configuration_recurrent_g...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `in_features`

Occurrences: 3

Context: ...fig.hidden_size         self.linear_y = nn.Linear(in_features=config.hidden_size, out_features=config.lru_width...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `input_gate`

Occurrences: 2

Context: ... :], reshape_act, self.input_gate_weight)         input_gate = torch.sigmoid(res.transpose(0, 1).reshape(batch...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `input_gate_bias`

Occurrences: 3

Context: ..._width, self.block_width])         )         self.input_gate_bias = nn.Parameter(torch.empty([self.num_attention_he...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `input_gate_weight`

Occurrences: 3

Context: ...ter(torch.empty([config.lru_width]))         self.input_gate_weight = nn.Parameter(             torch.empty([self.num...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `input_states`

Occurrences: 4

Context: ...te = None      def forward(         self,         input_states: torch.Tensor,         position_ids: torch.Tensor...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...    def _update_causal_mask(self, attention_mask, input_tensor, cache_position):         dtype, device = input_t...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `inputs_embeds`

Occurrences: 11

Context: ...ition: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `inputs_normalized`

Occurrences: 2

Context: ...]]:         raw_activations = activations         inputs_normalized = self.temporal_pre_norm(raw_activations)  # RMSN...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size // 2         self.gate...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...ass RecurrentGemmaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...string, logging from ...utils.import_utils import is_tracing from .configuration_recurrent_gemma import Recurr...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `k_out`

Occurrences: 8

Context: ...> device sync? in compile, use tensor             k_out = key_states[:, :, -self.config.attention_window_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `k_proj`

Occurrences: 3

Context: ...ead_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ..._width,             config.lru_width,             kernel_size=config.conv1d_width,             groups=config.lr...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `key_pass`

Occurrences: 2

Context: ....partial_rotary_factor), dim=-1)         key_rot, key_pass = torch.chunk(key_states, int(1 / self.partial_ro...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `key_rot`

Occurrences: 4

Context: ...(1 / self.partial_rotary_factor), dim=-1)         key_rot, key_pass = torch.chunk(key_states, int(1 / self....

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `key_states`

Occurrences: 19

Context: ...query_states = self.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...eturn BaseModelOutputWithNoAttention(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...esidual block."""      def __init__(self, config, layer_idx):         super().__init__()         self.tempora...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `layers_block_type`

Occurrences: 1

Context: ...lf.temporal_block = TEMPORAL_BLOCK_CLASSES[config.layers_block_type[layer_idx]](config)         self.channel_pre_norm...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `linear_out`

Occurrences: 4

Context: ...size, out_features=config.lru_width)         self.linear_out = nn.Linear(in_features=config.lru_width, out_fea...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `linear_x`

Occurrences: 4

Context: ...size, out_features=config.lru_width)         self.linear_x = nn.Linear(in_features=config.hidden_size, out_f...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `linear_y`

Occurrences: 4

Context: ...elf.hidden_size = config.hidden_size         self.linear_y = nn.Linear(in_features=config.hidden_size, out_f...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}      def __...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `log_recurrent_gate`

Occurrences: 3

Context: ...pute the parameter `A` of the recurrence.         log_recurrent_gate = -8.0 * recurrent_gate * nn.functional.softplus(...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `logits_soft_cap`

Occurrences: 2

Context: ...O remove if always done.         # if self.config.logits_soft_cap is not None:         cap = self.config.logits_sof...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `lru_width`

Occurrences: 16

Context: ...attention_heads         self.block_width = config.lru_width // self.num_attention_heads          self.recurre...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ttention_mask[:, -target_length:]                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...., :mask_length] = causal_mask[..., :mask_length].masked_fill(padding_mask, min_dtype)          if attention_ma...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `math`

Occurrences: 10

Context: ...ense. """PyTorch RecurrentGemma model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `min_dtype`

Occurrences: 4

Context: ...= input_tensor.dtype, input_tensor.device         min_dtype = torch.finfo(dtype).min         sequence_length ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `mlp_block`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.mlp_block = RecurrentGemmaMlp(config)      def forward(    ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `modeling_gemma`

Occurrences: 1

Context: ... 1000.0   # Copied from transformers.models.gemma.modeling_gemma.GemmaRMSNorm with Gemma->RecurrentGemma class Rec...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `modeling_llama`

Occurrences: 5

Context: ...f.eps}"   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->RecurrentGemma c...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithNoAttention, CausalLMOu...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...odelOutputWithNoAttention, CausalLMOutput from ...modeling_rope_utils import dynamic_rope_update from ...modeling_utils...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_rope_utils import dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...eat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `normalized_x`

Occurrences: 2

Context: ... multiplier = reset + ~reset * multiplier         normalized_x = gated_inputs * multiplier.type(activations.dtyp...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `num_attention_heads`

Occurrences: 17

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.final_norm = RecurrentGe...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `num_key_value_groups`

Occurrences: 3

Context: ...e_heads = config.num_key_value_heads         self.num_key_value_groups = self.num_attention_heads // self.num_key_value_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `num_key_value_heads`

Occurrences: 12

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `o_proj`

Occurrences: 3

Context: ...ead_dim, bias=config.attention_bias)         self.o_proj = nn.Linear(self.num_attention_heads * self.head_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     # Ignore copy  ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `out_features`

Occurrences: 3

Context: ...ear_y = nn.Linear(in_features=config.hidden_size, out_features=config.lru_width)         self.linear_x = nn.Line...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ...        use_cache: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `padding_idx`

Occurrences: 4

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[..., :mask_length].eq(0.0) * attent...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `partial_rotary_factor`

Occurrences: 7

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `position_ids`

Occurrences: 27

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `q_len`

Occurrences: 5

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `q_proj`

Occurrences: 3

Context: ...ctor = config.partial_rotary_factor          self.q_proj = nn.Linear(self.hidden_size, self.num_attention_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `query_pass`

Occurrences: 2

Context: ...    # Partial rotary embedding         query_rot, query_pass = torch.chunk(query_states, int(1 / self.partial_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `query_rot`

Occurrences: 4

Context: ..._ids)          # Partial rotary embedding         query_rot, query_pass = torch.chunk(query_states, int(1 / s...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...    bsz, q_len, _ = hidden_states.size()          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `raw_activations`

Occurrences: 3

Context: ...e[torch.Tensor, dict[str, torch.Tensor]]:         raw_activations = activations         inputs_normalized = self.te...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `recurrent_gate`

Occurrences: 13

Context: ... reshape_act, self.recurrent_gate_weight)         recurrent_gate = torch.sigmoid(res.transpose(0, 1).reshape(batch...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `recurrent_gate_bias`

Occurrences: 3

Context: ..._width, self.block_width])         )         self.recurrent_gate_bias = nn.Parameter(torch.empty([self.num_attention_he...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `recurrent_gate_weight`

Occurrences: 3

Context: ...ttention_heads, self.block_width]))          self.recurrent_gate_weight = nn.Parameter(             torch.empty([self.num...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `recurrent_param`

Occurrences: 7

Context: ...u_width // self.num_attention_heads          self.recurrent_param = nn.Parameter(torch.empty([config.lru_width]))  ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `recurrent_states`

Occurrences: 20

Context: ...attention_heads, self.block_width]))         self.recurrent_states = None      def forward(         self,         ac...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `register_buffer`

Occurrences: 3

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      # Ignore copy     def __init__(self, config...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `repeat_kv`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `reset_cache`

Occurrences: 1

Context: ...block._setup_cache(batch, device, dtype)      def reset_cache(self, batch, device, dtype):         pass   @auto...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `reshape_act`

Occurrences: 5

Context: ...   reset = position_ids[:, :, None] == 0          reshape_act = activations.reshape(batch_size * seq_len, self....

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `residual_block`

Occurrences: 2

Context: ... if output_hidden_states else None         for i, residual_block in enumerate(self.layers):             if output_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `return_dict`

Occurrences: 12

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ondiment?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `rg_lru`

Occurrences: 3

Context: ...g=config.conv1d_width - 1,         )         self.rg_lru = RecurrentGemmaRglru(config)         self.act_fn...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...urrentGemmaRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.temporal_block = TEMPORAL_BLOCK_CLA...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `rope_init_fn`

Occurrences: 2

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...t__()          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...ad_dim, self.hidden_size, bias=True)         self.rotary_emb = RecurrentGemmaRotaryEmbedding(config=config)   ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `rotate_half`

Occurrences: 4

Context: ...ied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `save_for_backward`

Occurrences: 1

Context: ...rd pass, which is a normal `sqrt`."""         ctx.save_for_backward(x)         return torch.sqrt(x)      @staticmetho...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `saved_tensors`

Occurrences: 1

Context: ... clips the `sqrt` gradient."""         (x,) = ctx.saved_tensors         clipped_x_times_4 = torch.clip(4.0 * x, m...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 2

Context: ...e[-2]]          attn_output = torch.nn.functional.scaled_dot_product_attention(             query_states.contiguous(),          ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `seq_len`

Occurrences: 12

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...       min_dtype = torch.finfo(dtype).min         sequence_length = input_tensor.shape[1]         target_length = m...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ntGemmaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["RecurrentGemmaDe...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `target_length`

Occurrences: 4

Context: ...  sequence_length = input_tensor.shape[1]         target_length = max(self.config.attention_window_size, sequence...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `temporal_block`

Occurrences: 3

Context: ...idden_size, eps=config.rms_norm_eps)         self.temporal_block = TEMPORAL_BLOCK_CLASSES[config.layers_block_type...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `temporal_pre_norm`

Occurrences: 2

Context: ...yer_idx):         super().__init__()         self.temporal_pre_norm = RecurrentGemmaRMSNorm(config.hidden_size, eps=c...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `to_shift`

Occurrences: 4

Context: ...f.config.attention_window_size - 1`.         The `to_shift` is only true once we are above attention_window_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `torch`

Occurrences: 116

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...me__) _MAX_SQRT_GRADIENT = 1000.0   # Copied from transformers.models.gemma.modeling_gemma.GemmaRMSNorm with Gem...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `transformers.models.gemma.modeling_gemma.GemmaRMSNorm`

Occurrences: 1

Context: ...me__) _MAX_SQRT_GRADIENT = 1000.0   # Copied from transformers.models.gemma.modeling_gemma.GemmaRMSNorm with Gemma->RecurrentGemma class RecurrentGemmaRM...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaForCausalLM`

Occurrences: 1

Context: ...ausal_mask   # TODO: re-enable check: Copied from transformers.models.llama.modeling_llama.LlamaForCausalLM with LLAMA->RECURRENTGEMMA,Llama->RecurrentGemma,...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `transformers.models.llama.modeling_llama.LlamaRotaryEmbedding`

Occurrences: 1

Context: ...f.weight.shape)}, eps={self.eps}"   # Copied from transformers.models.llama.modeling_llama.LlamaRotaryEmbedding with Llama->RecurrentGemma class RecurrentGemmaRo...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `transformers.models.llama.modeling_llama.apply_rotary_pos_emb`

Occurrences: 1

Context: ...turn torch.cat((-x2, x1), dim=-1)   # Copied from transformers.models.llama.modeling_llama.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `transformers.models.llama.modeling_llama.repeat_kv`

Occurrences: 1

Context: ... sin)     return q_embed, k_embed   # Copied from transformers.models.llama.modeling_llama.repeat_kv def repeat_kv(hidden_states: torch.Tensor, n_rep:...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `transformers.models.llama.modeling_llama.rotate_half`

Occurrences: 1

Context: ...e=x.dtype), sin.to(dtype=x.dtype)   # Copied from transformers.models.llama.modeling_llama.rotate_half def rotate_half(x):     """Rotates half the hidde...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...(1.0 + self.weight.float())         return output.type_as(x)      def extra_repr(self):         return f"{t...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ..., self.intermediate_size, bias=True)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `use_cache`

Occurrences: 21

Context: ...ition: Optional[torch.LongTensor] = None,         use_cache: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `v_out`

Occurrences: 8

Context: ...lf.config.attention_window_size :, :]             v_out = value_states[:, :, -self.config.attention_windo...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `v_proj`

Occurrences: 3

Context: ...ead_dim, bias=config.attention_bias)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `value_states`

Occurrences: 17

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          query_state...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `w_init_variance_scale`

Occurrences: 2

Context: ...elf, module):         std = math.sqrt(self.config.w_init_variance_scale / self.config.conv1d_width)         if isinstance...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...d self.training and use_cache:             logger.warning_once(                 "`use_cache=True` is incompatibl...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `x_branch`

Occurrences: 16

Context: ...        y_branch = self.act_fn(y_branch)          x_branch = self.linear_x(input_states)         x_branch = ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `y_branch`

Occurrences: 4

Context: ...      _, seq_len, _ = input_states.shape          y_branch = self.linear_y(input_states)         y_branch = ...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...evice)              contextualized_states = torch.zeros_like(hidden_states)             for t in range(hidden_...

[View in documentation](modeling_recurrent_gemma.py_docs.md)

