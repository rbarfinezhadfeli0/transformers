# Keywords: modeling_diffllama.py

**File**: `src/transformers/models/diffllama/modeling_diffllama.py`
**Keywords extracted**: 206

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, S...

[View in documentation](modeling_diffllama.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, DiffLlamaForCausalLM          >>> model = DiffLl...

[View in documentation](modeling_diffllama.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...kpointingLayer, ) from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_uti...

[View in documentation](modeling_diffllama.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation imp...

[View in documentation](modeling_diffllama.py_docs.md)

### `Callable`

Occurrences: 2

Context: ... License. import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlama`

Occurrences: 2

Context: ...aFlashAttention2(DiffLlamaAttention):     """     DiffLlama flash attention module. This module inherits from...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaAttention`

Occurrences: 9

Context: ...rn 0.8 - 0.6 * math.exp(-0.3 * layer_idx)   class DiffLlamaAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaAttention.forward`

Occurrences: 1

Context: ...dapt to     SDPA API.     """      # Adapted from DiffLlamaAttention.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaConfig`

Occurrences: 7

Context: ...model_inputs from .configuration_diffllama import DiffLlamaConfig   logger = logging.get_logger(__name__)   class D...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaDecoderLayer`

Occurrences: 4

Context: ...n2,     "sdpa": DiffLlamaSdpaAttention, }   class DiffLlamaDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaFlashAttention2`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class DiffLlamaFlashAttention2(DiffLlamaAttention):     """     DiffLlama flash ...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaForCausalLM`

Occurrences: 4

Context: ...ast_key_values,         )   @auto_docstring class DiffLlamaForCausalLM(DiffLlamaPreTrainedModel, GenerationMixin):     _...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaForQuestionAnswering`

Occurrences: 2

Context: ...tion, DiffLlamaPreTrainedModel):     pass   class DiffLlamaForQuestionAnswering(GenericForQuestionAnswering, DiffLlamaPreTrainedM...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaForSequenceClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class DiffLlamaForSequenceClassification(GenericForSequenceClassification, DiffLlamaPreTra...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaForTokenClassification`

Occurrences: 2

Context: ...`transformer` was used instead of `model`   class DiffLlamaForTokenClassification(GenericForTokenClassification, DiffLlamaPreTraine...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaMLP`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class DiffLlamaMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaModel`

Occurrences: 3

Context: ...lf.config.lambda_std_dev)   @auto_docstring class DiffLlamaModel(DiffLlamaPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaPreTrainedModel`

Occurrences: 7

Context: ...     return hidden_states   @auto_docstring class DiffLlamaPreTrainedModel(PreTrainedModel):     config: DiffLlamaConfig    ...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaRMSNorm`

Occurrences: 6

Context: ...ed to not cast the LayerNorms         # in fp32. (DiffLlamaRMSNorm handles it correctly)          input_dtype = quer...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaRotaryEmbedding`

Occurrences: 2

Context: ...self.up_proj(x))         return down_proj   class DiffLlamaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_diffllama.py_docs.md)

### `DiffLlamaSdpaAttention`

Occurrences: 2

Context: ..._output)         return attn_output, None   class DiffLlamaSdpaAttention(DiffLlamaAttention):     """     DiffLlama attent...

[View in documentation](modeling_diffllama.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import Generation...

[View in documentation](modeling_diffllama.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cache_position: Optional[torch.L...

[View in documentation](modeling_diffllama.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...namicCache, StaticCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_diffllama.py_docs.md)

### `GenericForQuestionAnswering`

Occurrences: 2

Context: ...op_left_mask from ...modeling_layers import (     GenericForQuestionAnswering,     GenericForSequenceClassification,     Generi...

[View in documentation](modeling_diffllama.py_docs.md)

### `GenericForSequenceClassification`

Occurrences: 2

Context: ...ers import (     GenericForQuestionAnswering,     GenericForSequenceClassification,     GenericForTokenClassification,     GradientC...

[View in documentation](modeling_diffllama.py_docs.md)

### `GenericForTokenClassification`

Occurrences: 2

Context: ...wering,     GenericForSequenceClassification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeli...

[View in documentation](modeling_diffllama.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ification,     GenericForTokenClassification,     GradientCheckpointingLayer, ) from ...modeling_outputs import BaseModelOutpu...

[View in documentation](modeling_diffllama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...coding=utf-8 # Copyright 2024 weak-kajuma and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modeling_diffllama.py_docs.md)

### `LayerNorms`

Occurrences: 1

Context: ... & inference so it is recommended to not cast the LayerNorms         # in fp32. (DiffLlamaRMSNorm handles it c...

[View in documentation](modeling_diffllama.py_docs.md)

### `LongTensor`

Occurrences: 16

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_diffllama.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._size, self.padding_idx)         self.layers = nn.ModuleList(             [DiffLlamaDecoderLayer(config, layer...

[View in documentation](modeling_diffllama.py_docs.md)

### `Optional`

Occurrences: 42

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_diffllama.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_diffllama.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_diffllama.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...OutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_diffllama.py_docs.md)

### `RoCm`

Occurrences: 1

Context: ... TODO: Should be removed once Flash Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 genera...

[View in documentation](modeling_diffllama.py_docs.md)

### `StaticCache`

Occurrences: 2

Context: ...N from ...cache_utils import Cache, DynamicCache, StaticCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_diffllama.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_diffllama.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_diffllama.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...(past_key_values, StaticCache):             raise ValueError(                 "`static` cache implementation i...

[View in documentation](modeling_diffllama.py_docs.md)

### `__init__`

Occurrences: 16

Context: ..._name__)   class DiffLlamaMLP(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_diffllama.py_docs.md)

### `_flash_attention_forward`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import _flash_attention_forward, flash_attn_supports_top_left_mask from ...modeli...

[View in documentation](modeling_diffllama.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...amaAttention,     }      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_diffllama.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ..._size, self.hidden_size, bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_diffllama.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 4

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_diffllama.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...size, self.num_heads * self.head_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size...

[View in documentation](modeling_diffllama.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...creating this class."             )          self.attention_dropout = config.attention_dropout         self.hidden_si...

[View in documentation](modeling_diffllama.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_diffllama.py_docs.md)

### `attention_mask`

Occurrences: 19

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_diffllama.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_diffllama.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...tic` cache implementation is not compatible with `attn_implementation==flash_attention_2` "                 "make sure ...

[View in documentation](modeling_diffllama.py_docs.md)

### `attn_mask`

Occurrences: 2

Context: ....2) bugged with non-contiguous inputs with custom attn_mask,         # Reference: https://github.com/pytorch/...

[View in documentation](modeling_diffllama.py_docs.md)

### `attn_output`

Occurrences: 34

Context: ...= lambda_1 - lambda_2 + self.lambda_init          attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_diffllama.py_docs.md)

### `attn_weights`

Occurrences: 9

Context: ...states = value_states.repeat(1, 2, 1, 1)          attn_weights = torch.matmul(query_states, key_states.transpose...

[View in documentation](modeling_diffllama.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic ...

[View in documentation](modeling_diffllama.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...PreTrainedModel):     config: DiffLlamaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_diffllama.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_diffllama.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...sition_ids] and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k...

[View in documentation](modeling_diffllama.py_docs.md)

### `cache_kwargs`

Occurrences: 6

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_diffllama.py_docs.md)

### `cache_position`

Occurrences: 26

Context: ... = None,         use_cache: bool = False,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_diffllama.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, StaticCache from ...g...

[View in documentation](modeling_diffllama.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ...utils.generic import check_model...

[View in documentation](modeling_diffllama.py_docs.md)

### `causal_mask`

Occurrences: 10

Context: ...o matter the length, we just slice it             causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_diffllama.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...eturn_tuple, logging from ...utils.generic import check_model_inputs from .configuration_diffllama import DiffLlamaCon...

[View in documentation](modeling_diffllama.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "What is your favorite condimen...

[View in documentation](modeling_diffllama.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...# limitations under the License. import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_diffllama.py_docs.md)

### `colwise_rep`

Occurrences: 1

Context: ...embed_tokens.weight"}     _tp_plan = {"lm_head": "colwise_rep"}     _pp_plan = {"lm_head": (["hidden_states"], ...

[View in documentation](modeling_diffllama.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_diffllama.py_docs.md)

### `configuration_diffllama`

Occurrences: 1

Context: ... ...utils.generic import check_model_inputs from .configuration_diffllama import DiffLlamaConfig   logger = logging.get_log...

[View in documentation](modeling_diffllama.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import _fl...

[View in documentation](modeling_diffllama.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modeling_diffllama.py_docs.md)

### `device_type`

Occurrences: 5

Context: ...anded = position_ids[:, None, :].float()          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_diffllama.py_docs.md)

### `down_proj`

Occurrences: 4

Context: ... self.intermediate_size, bias=False)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_diffllama.py_docs.md)

### `dropout_p`

Occurrences: 1

Context: ...s,             attn_mask=causal_mask,             dropout_p=self.attention_dropout if self.training else 0.0,...

[View in documentation](modeling_diffllama.py_docs.md)

### `dropout_rate`

Occurrences: 3

Context: ...ue_states = value_states.transpose(1, 2)          dropout_rate = self.attention_dropout if self.training else 0....

[View in documentation](modeling_diffllama.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_diffllama.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...SNorm(2 * self.head_dim, eps=config.rms_norm_eps, elementwise_affine=False)      def forward(         self,         hi...

[View in documentation](modeling_diffllama.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_diffllama.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_diffllama.py_docs.md)

### `flash_attn`

Occurrences: 3

Context: ...sh Attention for RoCm is bumped to 2.1.         # flash_attn<2.1 generates top-left aligned causal mask, while...

[View in documentation](modeling_diffllama.py_docs.md)

### `flash_attn_supports_top_left_mask`

Occurrences: 2

Context: ..._attention_utils import _flash_attention_forward, flash_attn_supports_top_left_mask from ...modeling_layers import (     GenericForQu...

[View in documentation](modeling_diffllama.py_docs.md)

### `forward`

Occurrences: 13

Context: ... self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = self.down_proj(self...

[View in documentation](modeling_diffllama.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ausalLM          >>> model = DiffLlamaForCausalLM.from_pretrained("google/diffllama-7b")         >>> tokenizer = Au...

[View in documentation](modeling_diffllama.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_diffllama.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_diffllama.py_docs.md)

### `get_autocast_dtype`

Occurrences: 2

Context: ...       target_dtype = (                     torch.get_autocast_dtype(device_type)                     if hasattr(torch...

[View in documentation](modeling_diffllama.py_docs.md)

### `get_autocast_gpu_dtype`

Occurrences: 1

Context: ...t_autocast_dtype")                     else torch.get_autocast_gpu_dtype()                 )             # Handle the case...

[View in documentation](modeling_diffllama.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ffllama import DiffLlamaConfig   logger = logging.get_logger(__name__)   class DiffLlamaMLP(nn.Module):     de...

[View in documentation](modeling_diffllama.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_diffllama.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...fLlamaRotaryEmbedding(config=config)         self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_diffllama.py_docs.md)

### `head_dim`

Occurrences: 32

Context: ...ters["rope_theta"]         dim = getattr(config, "head_dim", None) or config.hidden_size // config.num_atten...

[View in documentation](modeling_diffllama.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ..., bias=False)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, x):         down_proj = s...

[View in documentation](modeling_diffllama.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...pe         # batch_size x seq_length x head_dim x hidden_dim         # therefore we just need to keep the orig...

[View in documentation](modeling_diffllama.py_docs.md)

### `hidden_size`

Occurrences: 22

Context: ...nit__()         self.config = config         self.hidden_size = config.hidden_size         self.intermediate_si...

[View in documentation](modeling_diffllama.py_docs.md)

### `hidden_states`

Occurrences: 59

Context: ... sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     "...

[View in documentation](modeling_diffllama.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_diffllama.py_docs.md)

### `input_dtype`

Occurrences: 4

Context: ... (DiffLlamaRMSNorm handles it correctly)          input_dtype = query_states.dtype         device_type = query_...

[View in documentation](modeling_diffllama.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_diffllama.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_diffllama.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...     self.mlp = DiffLlamaMLP(config)         self.input_layernorm = DiffLlamaRMSNorm(config.hidden_size, eps=config...

[View in documentation](modeling_diffllama.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         cach...

[View in documentation](modeling_diffllama.py_docs.md)

### `intermediate_size`

Occurrences: 5

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_diffllama.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...   class DiffLlamaRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_diffllama.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ...)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None, :, None].float().expand(pos...

[View in documentation](modeling_diffllama.py_docs.md)

### `is_autocast_enabled`

Occurrences: 1

Context: ...nput_dtype == torch.float32:             if torch.is_autocast_enabled():                 target_dtype = (              ...

[View in documentation](modeling_diffllama.py_docs.md)

### `is_causal`

Occurrences: 9

Context: ...ngs = config.max_position_embeddings         self.is_causal = True          self.q_proj = nn.Linear(self.hidd...

[View in documentation](modeling_diffllama.py_docs.md)

### `k_embed`

Occurrences: 2

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_diffllama.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_diffllama.py_docs.md)

### `k_seqlen`

Occurrences: 1

Context: ...eware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) produces a wr...

[View in documentation](modeling_diffllama.py_docs.md)

### `key_states`

Occurrences: 37

Context: ...query_states = self.q_proj(hidden_states)         key_states = self.k_proj(hidden_states)         value_states...

[View in documentation](modeling_diffllama.py_docs.md)

### `lambda_full`

Occurrences: 6

Context: ...             query_states.dtype         )         lambda_full = lambda_1 - lambda_2 + self.lambda_init         ...

[View in documentation](modeling_diffllama.py_docs.md)

### `lambda_init`

Occurrences: 7

Context: ...n_size, bias=config.attention_bias)          self.lambda_init = lambda_init_fn(layer_idx)         self.lambda_q...

[View in documentation](modeling_diffllama.py_docs.md)

### `lambda_init_fn`

Occurrences: 2

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def lambda_init_fn(layer_idx):     return 0.8 - 0.6 * math.exp(-0.3 ...

[View in documentation](modeling_diffllama.py_docs.md)

### `lambda_std_dev`

Occurrences: 8

Context: ...f.lambda_q1 = nn.Parameter(torch.normal(0, config.lambda_std_dev, size=(self.head_dim,)))         self.lambda_k1 =...

[View in documentation](modeling_diffllama.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_diffllama.py_docs.md)

### `layer_idx`

Occurrences: 17

Context: ...ads * n_rep, slen, head_dim)   def lambda_init_fn(layer_idx):     return 0.8 - 0.6 * math.exp(-0.3 * layer_id...

[View in documentation](modeling_diffllama.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "model.embed_tokens.weight"}     _tp_pla...

[View in documentation](modeling_diffllama.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_diffllama.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_diffllama.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modeling_diffllama.py_docs.md)

### `math`

Occurrences: 3

Context: ...sions and # limitations under the License. import math from collections.abc import Callable from typing ...

[View in documentation](modeling_diffllama.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_diffllama.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_diffllama.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_diffllama.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import _flash_attention_forward, flash_attn_suppo...

[View in documentation](modeling_diffllama.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...orward, flash_attn_supports_top_left_mask from ...modeling_layers import (     GenericForQuestionAnswering,     Gen...

[View in documentation](modeling_diffllama.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...cation,     GradientCheckpointingLayer, ) from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modeling_diffllama.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_diffllama.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modeling_diffllama.py_docs.md)

### `modular_diffllama`

Occurrences: 2

Context: ... generated from src/transformers/models/diffllama/modular_diffllama.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_diffllama.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_diffllama.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_diffllama.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this...

[View in documentation](modeling_diffllama.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ...elf.hidden_size = config.hidden_size         self.num_heads = config.num_attention_heads         self.head_di...

[View in documentation](modeling_diffllama.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = DiffLlamaRMSNorm(...

[View in documentation](modeling_diffllama.py_docs.md)

### `num_key_value_groups`

Occurrences: 5

Context: ...e_heads = config.num_key_value_heads         self.num_key_value_groups = self.num_heads // self.num_key_value_heads     ...

[View in documentation](modeling_diffllama.py_docs.md)

### `num_key_value_heads`

Occurrences: 15

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_diffllama.py_docs.md)

### `o_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modeling_diffllama.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_diffllama.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_diffllama.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_diffllama.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_diffllama.py_docs.md)

### `past_key_values`

Occurrences: 30

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         use_cache: bool ...

[View in documentation](modeling_diffllama.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_diffllama.py_docs.md)

### `position_embeddings`

Occurrences: 12

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_diffllama.py_docs.md)

### `position_ids`

Occurrences: 33

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         inv_freq_expanded = self.inv_freq[None,...

[View in documentation](modeling_diffllama.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...osition_ids.shape[0], -1, 1).to(x.device)         position_ids_expanded = position_ids[:, None, :].float()          devic...

[View in documentation](modeling_diffllama.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = DiffLlamaRMSNorm(config.hidden_size, eps=config...

[View in documentation](modeling_diffllama.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_diffllama.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_diffllama.py_docs.md)

### `q_embed`

Occurrences: 2

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_diffllama.py_docs.md)

### `q_len`

Occurrences: 18

Context: ...bsz, target_len, _ = hidden_states.size()         q_len = target_len          query_states = self.q_proj(...

[View in documentation](modeling_diffllama.py_docs.md)

### `q_proj`

Occurrences: 5

Context: ...dings         self.is_causal = True          self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_diffllama.py_docs.md)

### `q_seqlen`

Occurrences: 2

Context: ...         # Beware that with flash_attn<2.1, using q_seqlen != k_seqlen (except for the case q_seqlen == 1) p...

[View in documentation](modeling_diffllama.py_docs.md)

### `query_states`

Occurrences: 36

Context: ...states.size()         q_len = target_len          query_states = self.q_proj(hidden_states)         key_states =...

[View in documentation](modeling_diffllama.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: DiffLlamaConfig,...

[View in documentation](modeling_diffllama.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_diffllama.py_docs.md)

### `repeat_kv`

Occurrences: 5

Context: ..._half(k) * sin)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_diffllama.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ondiment?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modeling_diffllama.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...upnorm = nn.RMSNorm(2 * self.head_dim, eps=config.rms_norm_eps, elementwise_affine=False)      def forward(     ...

[View in documentation](modeling_diffllama.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_diffllama.py_docs.md)

### `rope_parameters`

Occurrences: 2

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_diffllama.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_diffllama.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_diffllama.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = DiffLlamaRotaryEmbedding(config=config)        ...

[View in documentation](modeling_diffllama.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_diffllama.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 2

Context: ...fLlama attention module using torch.nn.functional.scaled_dot_product_attention. This module inherits from     `DiffLlamaAttentio...

[View in documentation](modeling_diffllama.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...lf.hidden_size = config.hidden_size          self.self_attn = DIFFLLAMA_ATTENTION_CLASSES[config._attn_implem...

[View in documentation](modeling_diffllama.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_diffllama.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...he input to have the shape         # batch_size x seq_length x head_dim x hidden_dim         # therefore we ju...

[View in documentation](modeling_diffllama.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ... Flash Attention requires the layout [batch_size, sequence_length, num_heads, head_dim]. We would need to refactor ...

[View in documentation](modeling_diffllama.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_diffllama.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_diffllama.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...ds,             dropout=dropout_rate,             sliding_window=getattr(self, "sliding_window", None),           ...

[View in documentation](modeling_diffllama.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ffLlamaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["DiffLlamaDecoder...

[View in documentation](modeling_diffllama.py_docs.md)

### `target_dtype`

Occurrences: 7

Context: ...  if torch.is_autocast_enabled():                 target_dtype = (                     torch.get_autocast_dtype(...

[View in documentation](modeling_diffllama.py_docs.md)

### `target_len`

Occurrences: 2

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, target_len, _ = hidden_states.size()         q_len = target_...

[View in documentation](modeling_diffllama.py_docs.md)

### `torch`

Occurrences: 117

Context: ...llable from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_diffllama.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...   This file was automatically generated from src/transformers/models/diffllama/modular_diffllama.py. #         ...

[View in documentation](modeling_diffllama.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_diffllama.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_diffllama.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_diffllama.py_docs.md)

### `use_cache`

Occurrences: 11

Context: ... past_key_values: Optional[Cache] = None,         use_cache: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_diffllama.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_diffllama.py_docs.md)

### `use_top_left_mask`

Occurrences: 2

Context: ...etattr(self, "sliding_window", None),             use_top_left_mask=self._flash_attn_uses_top_left_mask,             ...

[View in documentation](modeling_diffllama.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...ead_dim, bias=config.attention_bias)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_diffllama.py_docs.md)

### `value_states`

Occurrences: 36

Context: ...  key_states = self.k_proj(hidden_states)         value_states = self.v_proj(hidden_states)          query_state...

[View in documentation](modeling_diffllama.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_diffllama.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_diffllama.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_diffllama.py_docs.md)

