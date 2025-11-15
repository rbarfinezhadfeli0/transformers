# Keywords: modular_qwen3_next.py

**File**: `src/transformers/models/qwen3_next/modular_qwen3_next.py`
**Keywords extracted**: 287

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache from ...masking_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, Qwen3NextForCausalLM          >>> model = Qwen3N...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...masking_utils import create_causal_mask f...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...Qwen3-Next model."""  from collections.abc import Callable from typing import Any, Optional, Union  import t...

[View in documentation](modular_qwen3_next.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import MoeCausalLMOutput...

[View in documentation](modular_qwen3_next.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...tates.dtype)     return out   def l2norm(x: torch.FloatTensor, dim: int = -1, eps: float = 1e-6):     """This f...

[View in documentation](modular_qwen3_next.py_docs.md)

### `FusedRMSNormGated`

Occurrences: 4

Context: ...ttention_available():     from fla.modules import FusedRMSNormGated     from fla.ops.gated_delta_rule import chunk_ga...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Gemma2RotaryEmbedding`

Occurrences: 2

Context: ...tary_pos_emb from ..gemma2.modeling_gemma2 import Gemma2RotaryEmbedding from ..gemma3.modeling_gemma3 import Gemma3RMSNor...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Gemma3RMSNorm`

Occurrences: 2

Context: ...aryEmbedding from ..gemma3.modeling_gemma3 import Gemma3RMSNorm from ..llama.modeling_llama import (     LlamaFor...

[View in documentation](modular_qwen3_next.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2025 The Qwen team, Alibaba Group and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_qwen3_next.py_docs.md)

### `LlamaForQuestionAnswering`

Occurrences: 2

Context: ...3RMSNorm from ..llama.modeling_llama import (     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaFor...

[View in documentation](modular_qwen3_next.py_docs.md)

### `LlamaForSequenceClassification`

Occurrences: 2

Context: ...llama import (     LlamaForQuestionAnswering,     LlamaForSequenceClassification,     LlamaForTokenClassification, ) from ..mixtra...

[View in documentation](modular_qwen3_next.py_docs.md)

### `LlamaForTokenClassification`

Occurrences: 2

Context: ...nswering,     LlamaForSequenceClassification,     LlamaForTokenClassification, ) from ..mixtral.modeling_mixtral import Mixtral...

[View in documentation](modular_qwen3_next.py_docs.md)

### `LongTensor`

Occurrences: 13

Context: ...idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache for beam search, ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `MixtralForCausalLM`

Occurrences: 2

Context: ...ication, ) from ..mixtral.modeling_mixtral import MixtralForCausalLM from ..qwen2_moe.modeling_qwen2_moe import Qwen2M...

[View in documentation](modular_qwen3_next.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ze, config.pad_token_id)         self.layers = nn.ModuleList(             [Qwen3NextDecoderLayer(config, layer...

[View in documentation](modular_qwen3_next.py_docs.md)

### `MoeCausalLMOutputWithPast`

Occurrences: 2

Context: ...shAttentionKwargs from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils im...

[View in documentation](modular_qwen3_next.py_docs.md)

### `MoeModelOutputWithPast`

Occurrences: 3

Context: ...odeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_qwen3_next.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...o_docstring, logging from ...utils.generic import OutputRecorder, check_model_inputs from ...utils.import_utils im...

[View in documentation](modular_qwen3_next.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_qwen3_next.py_docs.md)

### `PretrainedModel`

Occurrences: 1

Context: ...stantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(se...

[View in documentation](modular_qwen3_next.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Qwen3-Next model."""  from collections.abc import...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen2MoeExperts`

Occurrences: 2

Context: ...usalLM from ..qwen2_moe.modeling_qwen2_moe import Qwen2MoeExperts, Qwen2MoeSparseMoeBlock from ..qwen3_moe.modeling...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextAttention`

Occurrences: 3

Context: ...Qwen3NextRMSNorm(Gemma3RMSNorm):     pass   class Qwen3NextAttention(Qwen3MoeAttention):     def __init__(self, config...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextConfig`

Occurrences: 8

Context: ..._forward, ) from .configuration_qwen3_next import Qwen3NextConfig   if is_causal_conv1d_available():     from causa...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextDecoderLayer`

Occurrences: 4

Context: ...oeBlock(Qwen2MoeSparseMoeBlock):     pass   class Qwen3NextDecoderLayer(Qwen3MoeDecoderLayer):     def __init__(self, con...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextDynamicCache`

Occurrences: 4

Context: ...     return hidden_states.to(input_dtype)   class Qwen3NextDynamicCache:     """     A dynamic cache that can handle both...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextExperts`

Occurrences: 2

Context: ...class Qwen3NextMLP(Qwen3MoeMLP):     pass   class Qwen3NextExperts(Qwen2MoeExperts):     pass   class Qwen3NextSpars...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextForCausalLM`

Occurrences: 4

Context: ...sk = None         return linear_attn_mask   class Qwen3NextForCausalLM(MixtralForCausalLM):     def __init__(self, confi...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextForQuestionAnswering`

Occurrences: 2

Context: ...on(LlamaForTokenClassification):     pass   class Qwen3NextForQuestionAnswering(LlamaForQuestionAnswering):     pass   __all__ = ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextForSequenceClassification`

Occurrences: 2

Context: ..._to_keep,             **kwargs,         )   class Qwen3NextForSequenceClassification(LlamaForSequenceClassification):     pass   class...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextForTokenClassification`

Occurrences: 2

Context: ...LlamaForSequenceClassification):     pass   class Qwen3NextForTokenClassification(LlamaForTokenClassification):     pass   class Qw...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextGatedDeltaNet`

Occurrences: 3

Context: ...eturn core_attn_out, last_recurrent_state   class Qwen3NextGatedDeltaNet(nn.Module):     def __init__(self, config: Qwen3N...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextMLP`

Occurrences: 2

Context: ...proj(core_attn_out)         return output   class Qwen3NextMLP(Qwen3MoeMLP):     pass   class Qwen3NextExperts(Q...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextModel`

Occurrences: 2

Context: ...n=0.0, std=self.config.initializer_range)   class Qwen3NextModel(Qwen3NextPreTrainedModel):     def __init__(self,...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextPreTrainedModel`

Occurrences: 3

Context: ...dden_states          return hidden_states   class Qwen3NextPreTrainedModel(PreTrainedModel):     config: Qwen3NextConfig    ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextRMSNorm`

Occurrences: 5

Context: ...        return inv_freq, attention_factor   class Qwen3NextRMSNorm(Gemma3RMSNorm):     pass   class Qwen3NextAttenti...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextRMSNormGated`

Occurrences: 2

Context: ... )  logger = logging.get_logger(__name__)   class Qwen3NextRMSNormGated(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextRotaryEmbedding`

Occurrences: 2

Context: ...tates[self.last_linear_layer] is not None   class Qwen3NextRotaryEmbedding(Gemma2RotaryEmbedding):     @staticmethod     def...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Qwen3NextSparseMoeBlock`

Occurrences: 4

Context: ...en3NextExperts(Qwen2MoeExperts):     pass   class Qwen3NextSparseMoeBlock(Qwen2MoeSparseMoeBlock):     pass   class Qwen3Ne...

[View in documentation](modular_qwen3_next.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_qwen3_next.py_docs.md)

### `Unpack`

Occurrences: 5

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_qwen3_next.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_qwen3_next.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...  class Qwen3NextRMSNormGated(nn.Module):     def __init__(self, hidden_size, eps=1e-6, **kwargs):         s...

[View in documentation](modular_qwen3_next.py_docs.md)

### `__len__`

Occurrences: 1

Context: ...or _ in range(config.num_hidden_layers)]      def __len__(self):         return len(self.layer_types)      ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_qwen3_next.py_docs.md)

### `_update_linear_attn_mask`

Occurrences: 2

Context: ...on_ids,         )         linear_attn_mask = self._update_linear_attn_mask(attention_mask, cache_position)          hidden_s...

[View in documentation](modular_qwen3_next.py_docs.md)

### `apply_mask_to_padding_states`

Occurrences: 2

Context: ...n_available, ) from ..bamba.modeling_bamba import apply_mask_to_padding_states, apply_rotary_pos_emb from ..gemma2.modeling_gemm...

[View in documentation](modular_qwen3_next.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...deling_bamba import apply_mask_to_padding_states, apply_rotary_pos_emb from ..gemma2.modeling_gemma2 import Gemma2Rotary...

[View in documentation](modular_qwen3_next.py_docs.md)

### `attention_bias`

Occurrences: 1

Context: ..._attention_heads * self.head_dim * 2, bias=config.attention_bias         )         del self.sliding_window      de...

[View in documentation](modular_qwen3_next.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ...       dropout=0.0 if not self.training else self.attention_dropout,             scaling=self.scaling,             **...

[View in documentation](modular_qwen3_next.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modular_qwen3_next.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_qwen3_next.py_docs.md)

### `attention_mask`

Occurrences: 21

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_qwen3_next.py_docs.md)

### `attn_inter`

Occurrences: 2

Context: ...rrent_state         v_new = v_i - v_prime         attn_inter = (q_i * g[:, :, i, :, None].exp()) @ last_recurr...

[View in documentation](modular_qwen3_next.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import OutputRecor...

[View in documentation](modular_qwen3_next.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: Qwen3NextConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modular_qwen3_next.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ..., `key_cache` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `beam_idx`

Occurrences: 9

Context: ...lue_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reorders the cache...

[View in documentation](modular_qwen3_next.py_docs.md)

### `beta_t`

Occurrences: 2

Context: ..., :, i].exp().unsqueeze(-1).unsqueeze(-1)         beta_t = beta[:, :, i].unsqueeze(-1)          last_recur...

[View in documentation](modular_qwen3_next.py_docs.md)

### `cache`

Occurrences: 11

Context: ...lass Qwen3NextDynamicCache:     """     A dynamic cache that can handle both the attention cache (which h...

[View in documentation](modular_qwen3_next.py_docs.md)

### `cache_kwargs`

Occurrences: 3

Context: ...es: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, Any]] = None,     ) -> tuple[...

[View in documentation](modular_qwen3_next.py_docs.md)

### `cache_params`

Occurrences: 13

Context: ...elf,         hidden_states: torch.Tensor,         cache_params: Optional[Qwen3NextDynamicCache] = None,         ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `cache_position`

Occurrences: 27

Context: ...ayer_idx].shape[-2]      def get_mask_sizes(self, cache_position: torch.Tensor, layer_idx: int) -> tuple[int, int]...

[View in documentation](modular_qwen3_next.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache from ...masking_utils import create_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `causal_conv1d`

Occurrences: 1

Context: ...onfig   if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modular_qwen3_next.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 7

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_upd...

[View in documentation](modular_qwen3_next.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_qwen3_next.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ging from ...utils.generic import OutputRecorder, check_model_inputs from ...utils.import_utils import (     is_causal...

[View in documentation](modular_qwen3_next.py_docs.md)

### `chunk_gated_delta_rule`

Occurrences: 6

Context: ...ormGated     from fla.ops.gated_delta_rule import chunk_gated_delta_rule, fused_recurrent_gated_delta_rule else:     chunk...

[View in documentation](modular_qwen3_next.py_docs.md)

### `chunk_size`

Occurrences: 13

Context: ...  query,     key,     value,     g,     beta,     chunk_size=64,     initial_state=None,     output_final_stat...

[View in documentation](modular_qwen3_next.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_qwen3_next.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...he License. """PyTorch Qwen3-Next model."""  from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](modular_qwen3_next.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 1

Context: ...Gemma2RotaryEmbedding):     @staticmethod     def compute_default_rope_parameters(         config: Optional[Qwen3NextConfig] = None...

[View in documentation](modular_qwen3_next.py_docs.md)

### `conv_dim`

Occurrences: 4

Context: ...= config.rms_norm_eps          # QKV         self.conv_dim = self.key_dim * 2 + self.value_dim         self....

[View in documentation](modular_qwen3_next.py_docs.md)

### `conv_kernel_size`

Occurrences: 4

Context: ... self.head_v_dim * self.num_v_heads          self.conv_kernel_size = config.linear_conv_kernel_dim         self.laye...

[View in documentation](modular_qwen3_next.py_docs.md)

### `conv_state`

Occurrences: 8

Context: ...orch_causal_conv1d_update(     hidden_states,     conv_state,     weight,     bias=None,     activation=None, ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `conv_states`

Occurrences: 11

Context: ...cache` and `value_cache` for attention cache and `conv_states`     and `ssm_states` for gated deltanet cache. E...

[View in documentation](modular_qwen3_next.py_docs.md)

### `core_attn_out`

Occurrences: 31

Context: ...ne         else initial_state.to(value)     )     core_attn_out = torch.zeros_like(value)     mask = torch.triu(t...

[View in documentation](modular_qwen3_next.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...e_utils import Cache from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_qwen3_next.py_docs.md)

### `current_device`

Occurrences: 1

Context: ...elf.activation,                 device=torch.cuda.current_device(),                 dtype=config.dtype if config.d...

[View in documentation](modular_qwen3_next.py_docs.md)

### `d_conv`

Occurrences: 1

Context: ...n state and has a shape of `(batch_size, d_inner, d_conv)`,     and `recurrent_states` represents the recu...

[View in documentation](modular_qwen3_next.py_docs.md)

### `d_inner`

Occurrences: 2

Context: ...onvolution state and has a shape of `(batch_size, d_inner, d_conv)`,     and `recurrent_states` represents ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `d_state`

Occurrences: 1

Context: ...t state and has a shape of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def _...

[View in documentation](modular_qwen3_next.py_docs.md)

### `decay_mask`

Occurrences: 3

Context: ...)      # chunk decay     g = g.cumsum(dim=-1)     decay_mask = ((g.unsqueeze(-1) - g.unsqueeze(-2)).tril().exp...

[View in documentation](modular_qwen3_next.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ...ary_emb(hidden_states, position_ids)          for decoder_layer in self.layers[: self.config.num_hidden_layers]: ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `decoder_sparse_step`

Occurrences: 1

Context: ...nfig.num_experts > 0 and (layer_idx + 1) % config.decoder_sparse_step == 0         ):             self.mlp = Qwen3NextS...

[View in documentation](modular_qwen3_next.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...e -> will be lazy initialized to allow multi-gpu (device_map) inference         self.conv_states = [None for _...

[View in documentation](modular_qwen3_next.py_docs.md)

### `down_proj`

Occurrences: 1

Context: ...nitializer_range)             init.normal_(module.down_proj, mean=0.0, std=self.config.initializer_range)    ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `dt_bias`

Occurrences: 3

Context: ...t in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(self.num_v_heads))     ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...n,     Qwen3MoeDecoderLayer,     Qwen3MoeMLP,     eager_attention_forward, ) from .configuration_qwen3_next import Qwen3Nex...

[View in documentation](modular_qwen3_next.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modular_qwen3_next.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ..._bias)             init.copy_(module.A_log, torch.empty_like(module.A_log).uniform_(0, 16).log_())         # W...

[View in documentation](modular_qwen3_next.py_docs.md)

### `fix_query_key_value_ordering`

Occurrences: 2

Context: ...m/Dao-AILab/causal-conv1d"             )      def fix_query_key_value_ordering(self, mixed_qkvz, mixed_ba):         """         ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `fla.modules`

Occurrences: 1

Context: ...f is_flash_linear_attention_available():     from fla.modules import FusedRMSNormGated     from fla.ops.gated_d...

[View in documentation](modular_qwen3_next.py_docs.md)

### `fla.ops.gated_delta_rule`

Occurrences: 1

Context: ...rom fla.modules import FusedRMSNormGated     from fla.ops.gated_delta_rule import chunk_gated_delta_rule, fused_recurrent_ga...

[View in documentation](modular_qwen3_next.py_docs.md)

### `forward`

Occurrences: 8

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states, gate=None):         input_dt...

[View in documentation](modular_qwen3_next.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ausalLM          >>> model = Qwen3NextForCausalLM.from_pretrained("Qwen/Qwen3-Next-80B-A3B-Instruct")         >>> t...

[View in documentation](modular_qwen3_next.py_docs.md)

### `full_attention`

Occurrences: 3

Context: ...fig.num_hidden_layers) if self.layer_types[i] == "full_attention"         ]         self.last_linear_layer = len(s...

[View in documentation](modular_qwen3_next.py_docs.md)

### `fused_recurrent_gated_delta_rule`

Occurrences: 4

Context: ...s.gated_delta_rule import chunk_gated_delta_rule, fused_recurrent_gated_delta_rule else:     chunk_gated_delta_rule, fused_recurrent...

[View in documentation](modular_qwen3_next.py_docs.md)

### `gate_up_proj`

Occurrences: 1

Context: ...wen3NextExperts):             init.normal_(module.gate_up_proj, mean=0.0, std=self.config.initializer_range)    ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `gated_delta_rule`

Occurrences: 1

Context: ...modules import FusedRMSNormGated     from fla.ops.gated_delta_rule import chunk_gated_delta_rule, fused_recurrent_ga...

[View in documentation](modular_qwen3_next.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_qwen3_next.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...nfig.dtype if config.dtype is not None else torch.get_default_dtype(),             )         )          self.out_proj...

[View in documentation](modular_qwen3_next.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...d_recurrent_gated_delta_rule) )  logger = logging.get_logger(__name__)   class Qwen3NextRMSNormGated(nn.Module...

[View in documentation](modular_qwen3_next.py_docs.md)

### `get_mask_sizes`

Occurrences: 1

Context: ...turn self.key_cache[layer_idx].shape[-2]      def get_mask_sizes(self, cache_position: torch.Tensor, layer_idx: in...

[View in documentation](modular_qwen3_next.py_docs.md)

### `get_seq_length`

Occurrences: 3

Context: ...tes[layer_idx].index_select(0, beam_idx)      def get_seq_length(self, layer_idx: Optional[int] = 0) -> int:      ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...n3NextRotaryEmbedding(config=config)         self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modular_qwen3_next.py_docs.md)

### `has_previous_state`

Occurrences: 2

Context: ...eturn kv_length, kv_offset      @property     def has_previous_state(self):         """We have a previous state if the...

[View in documentation](modular_qwen3_next.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and `ssm_states` have ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `head_k_dim`

Occurrences: 7

Context: ..._heads = config.linear_num_key_heads         self.head_k_dim = config.linear_key_head_dim         self.head_v_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `head_v_dim`

Occurrences: 10

Context: ...d_k_dim = config.linear_key_head_dim         self.head_v_dim = config.linear_value_head_dim         self.key_d...

[View in documentation](modular_qwen3_next.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ..._idx = layer_idx         self.activation = config.hidden_act         self.act = ACT2FN[config.hidden_act]     ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_qwen3_next.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...xtRMSNormGated(nn.Module):     def __init__(self, hidden_size, eps=1e-6, **kwargs):         super().__init__() ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `hidden_states`

Occurrences: 58

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states, gate=None):         input_dtype = hidden_states....

[View in documentation](modular_qwen3_next.py_docs.md)

### `hidden_states_new`

Occurrences: 3

Context: ...s.shape     state_len = conv_state.shape[-1]      hidden_states_new = torch.cat([conv_state, hidden_states], dim=-1)....

[View in documentation](modular_qwen3_next.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ... OutputRecorder, check_model_inputs from ...utils.import_utils import (     is_causal_conv1d_available,     is_f...

[View in documentation](modular_qwen3_next.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ..._dim         self.conv1d = nn.Conv1d(             in_channels=self.conv_dim,             out_channels=self.conv...

[View in documentation](modular_qwen3_next.py_docs.md)

### `in_proj_ba`

Occurrences: 2

Context: ...e, projection_size_qkvz, bias=False)         self.in_proj_ba = nn.Linear(self.hidden_size, projection_size_ba,...

[View in documentation](modular_qwen3_next.py_docs.md)

### `in_proj_qkvz`

Occurrences: 2

Context: ...ction_size_ba = self.num_v_heads * 2         self.in_proj_qkvz = nn.Linear(self.hidden_size, projection_size_qkv...

[View in documentation](modular_qwen3_next.py_docs.md)

### `index_select`

Occurrences: 4

Context: ....key_cache[layer_idx] = self.key_cache[layer_idx].index_select(0, beam_idx)                 self.value_cache[lay...

[View in documentation](modular_qwen3_next.py_docs.md)

### `init_weights`

Occurrences: 1

Context: ...on)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Para...

[View in documentation](modular_qwen3_next.py_docs.md)

### `initial_dtype`

Occurrences: 4

Context: ...=False,     use_qk_l2norm_in_kernel=False, ):     initial_dtype = query.dtype     if use_qk_l2norm_in_kernel:    ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `initial_state`

Occurrences: 8

Context: ...   value,     g,     beta,     chunk_size=64,     initial_state=None,     output_final_state=False,     use_qk_l2...

[View in documentation](modular_qwen3_next.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_qwen3_next.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...l_(module.gate_up_proj, mean=0.0, std=self.config.initializer_range)             init.normal_(module.down_proj, mean=...

[View in documentation](modular_qwen3_next.py_docs.md)

### `input_dtype`

Occurrences: 3

Context: ... forward(self, hidden_states, gate=None):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modular_qwen3_next.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_qwen3_next.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_qwen3_next.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...iate_size=config.intermediate_size)          self.input_layernorm = Qwen3NextRMSNorm(config.hidden_size, eps=config...

[View in documentation](modular_qwen3_next.py_docs.md)

### `input_shape`

Occurrences: 5

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_qwen3_next.py_docs.md)

### `inputs_embeds`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...else:             self.mlp = Qwen3NextMLP(config, intermediate_size=config.intermediate_size)          self.input_lay...

[View in documentation](modular_qwen3_next.py_docs.md)

### `inv_dt`

Occurrences: 1

Context: ...scretization)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.d...

[View in documentation](modular_qwen3_next.py_docs.md)

### `inv_freq`

Occurrences: 2

Context: ...        # Compute the inverse frequencies         inv_freq = 1.0 / (             base ** (torch.arange(0, di...

[View in documentation](modular_qwen3_next.py_docs.md)

### `inv_norm`

Occurrences: 2

Context: ... l2norm implementation in the FLA library."""     inv_norm = torch.rsqrt((x * x).sum(dim=dim, keepdim=True) ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...of `(batch_size, d_inner, d_state)`.     """      is_compileable = False      def __init__(self, config: Qwen3Next...

[View in documentation](modular_qwen3_next.py_docs.md)

### `is_fast_path_available`

Occurrences: 2

Context: ..._rule = None, None     FusedRMSNormGated = None   is_fast_path_available = all(     (causal_conv1d_fn, causal_conv1d_updat...

[View in documentation](modular_qwen3_next.py_docs.md)

### `is_flash_linear_attention_available`

Occurrences: 2

Context: ...tils import (     is_causal_conv1d_available,     is_flash_linear_attention_available, ) from ..bamba.modeling_bamba import apply_mask_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `k_beta`

Occurrences: 5

Context: ...cale      v_beta = value * beta.unsqueeze(-1)     k_beta = key * beta.unsqueeze(-1)     # reshape to chunk...

[View in documentation](modular_qwen3_next.py_docs.md)

### `k_cumdecay`

Occurrences: 2

Context: ...device=attn.device)     value = attn @ v_beta     k_cumdecay = attn @ (k_beta * g.exp().unsqueeze(-1))     las...

[View in documentation](modular_qwen3_next.py_docs.md)

### `k_head_dim`

Occurrences: 4

Context: ...   ]      batch_size, num_heads, sequence_length, k_head_dim = key.shape     v_head_dim = value.shape[-1]     ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `k_norm`

Occurrences: 1

Context: ...shape)).transpose(1, 2)         key_states = self.k_norm(self.k_proj(hidden_states).view(hidden_shape)).tr...

[View in documentation](modular_qwen3_next.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...spose(1, 2)         key_states = self.k_norm(self.k_proj(hidden_states).view(hidden_shape)).transpose(1, 2...

[View in documentation](modular_qwen3_next.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...elf.conv_dim,             bias=False,             kernel_size=self.conv_kernel_size,             groups=self.co...

[View in documentation](modular_qwen3_next.py_docs.md)

### `key_cache`

Occurrences: 17

Context: ...    This cache has two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `key_dim`

Occurrences: 5

Context: ...v_dim = config.linear_value_head_dim         self.key_dim = self.head_k_dim * self.num_k_heads         self...

[View in documentation](modular_qwen3_next.py_docs.md)

### `key_states`

Occurrences: 9

Context: ...yer_types)      def update(         self,         key_states: torch.Tensor,         value_states: torch.Tensor...

[View in documentation](modular_qwen3_next.py_docs.md)

### `kv_length`

Occurrences: 4

Context: ...le[int, int]:         """         Return a tuple (kv_length, kv_offset) corresponding to the length and offse...

[View in documentation](modular_qwen3_next.py_docs.md)

### `kv_mem`

Occurrences: 2

Context: ...urrent_state = last_recurrent_state * g_t         kv_mem = (last_recurrent_state * k_t.unsqueeze(-1)).sum(...

[View in documentation](modular_qwen3_next.py_docs.md)

### `kv_offset`

Occurrences: 4

Context: ...]:         """         Return a tuple (kv_length, kv_offset) corresponding to the length and offset that will...

[View in documentation](modular_qwen3_next.py_docs.md)

### `l2norm`

Occurrences: 6

Context: ... out.to(hidden_states.dtype)     return out   def l2norm(x: torch.FloatTensor, dim: int = -1, eps: float =...

[View in documentation](modular_qwen3_next.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...       return MoeModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_qwen3_next.py_docs.md)

### `last_linear_layer`

Occurrences: 2

Context: ...pes[i] == "full_attention"         ]         self.last_linear_layer = len(self.layer_types) - 1 - self.layer_types[::...

[View in documentation](modular_qwen3_next.py_docs.md)

### `last_recurrent_state`

Occurrences: 19

Context: ...cay = attn @ (k_beta * g.exp().unsqueeze(-1))     last_recurrent_state = (         torch.zeros(batch_size, num_heads, k_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `layer_idx`

Occurrences: 51

Context: ...nsor,         value_states: torch.Tensor,         layer_idx: int,         cache_kwargs: Optional[dict[str, An...

[View in documentation](modular_qwen3_next.py_docs.md)

### `layer_mask`

Occurrences: 2

Context: ...ers[: self.config.num_hidden_layers]:             layer_mask = linear_attn_mask if decoder_layer.layer_type ==...

[View in documentation](modular_qwen3_next.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 3

Context: ...self.act = ACT2FN[config.hidden_act]         self.layer_norm_epsilon = config.rms_norm_eps          # QKV         self...

[View in documentation](modular_qwen3_next.py_docs.md)

### `layer_type`

Occurrences: 6

Context: ...g.hidden_size          # token mixer         self.layer_type = config.layer_types[layer_idx]         if self.l...

[View in documentation](modular_qwen3_next.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ...tConfig):         super().__init__()         self.layer_types = config.layer_types         self.transformer_lay...

[View in documentation](modular_qwen3_next.py_docs.md)

### `linear_attention`

Occurrences: 4

Context: ....layer_types) - 1 - self.layer_types[::-1].index("linear_attention")          # Initialize everything to None -> wil...

[View in documentation](modular_qwen3_next.py_docs.md)

### `linear_attn`

Occurrences: 2

Context: ...ayer_type == "linear_attention":             self.linear_attn = Qwen3NextGatedDeltaNet(config, layer_idx)      ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `linear_attn_mask`

Occurrences: 5

Context: ...     position_ids=position_ids,         )         linear_attn_mask = self._update_linear_attn_mask(attention_mask, c...

[View in documentation](modular_qwen3_next.py_docs.md)

### `linear_conv_kernel_dim`

Occurrences: 1

Context: ...m_v_heads          self.conv_kernel_size = config.linear_conv_kernel_dim         self.layer_idx = layer_idx         self.a...

[View in documentation](modular_qwen3_next.py_docs.md)

### `linear_key_head_dim`

Occurrences: 1

Context: ...ar_num_key_heads         self.head_k_dim = config.linear_key_head_dim         self.head_v_dim = config.linear_value_hea...

[View in documentation](modular_qwen3_next.py_docs.md)

### `linear_num_key_heads`

Occurrences: 1

Context: ...num_value_heads         self.num_k_heads = config.linear_num_key_heads         self.head_k_dim = config.linear_key_head_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `linear_num_value_heads`

Occurrences: 1

Context: ...fig.hidden_size         self.num_v_heads = config.linear_num_value_heads         self.num_k_heads = config.linear_num_key_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `linear_value_head_dim`

Occurrences: 1

Context: ...ear_key_head_dim         self.head_v_dim = config.linear_value_head_dim         self.key_dim = self.head_k_dim * self.num...

[View in documentation](modular_qwen3_next.py_docs.md)

### `logits_to_keep`

Occurrences: 3

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ... -((k_beta @ key.transpose(-1, -2)) * decay_mask).masked_fill(mask, 0)     for i in range(1, chunk_size):      ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ..._i @ k_i.transpose(-1, -2) * decay_mask[:, :, i]).masked_fill_(mask, 0)         v_prime = (k_cumdecay[:, :, i]) ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_qwen3_next.py_docs.md)

### `mixed_ba`

Occurrences: 6

Context: ...ef fix_query_key_value_ordering(self, mixed_qkvz, mixed_ba):         """         Derives `query`, `key` and ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `mixed_qkv`

Occurrences: 14

Context: ...pe[1], -1) for x in (query, key, value))          mixed_qkv = torch.cat((query, key, value), dim=-1)         ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `mixed_qkvz`

Occurrences: 6

Context: ...    )      def fix_query_key_value_ordering(self, mixed_qkvz, mixed_ba):         """         Derives `query`, ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `mlp_only_layers`

Occurrences: 1

Context: ..., layer_idx)          if (layer_idx not in config.mlp_only_layers) and (             config.num_experts > 0 and (la...

[View in documentation](modular_qwen3_next.py_docs.md)

### `modeling_bamba`

Occurrences: 1

Context: ..._flash_linear_attention_available, ) from ..bamba.modeling_bamba import apply_mask_to_padding_states, apply_rotary...

[View in documentation](modular_qwen3_next.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modular_qwen3_next.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...modeling_gemma3 import Gemma3RMSNorm from ..llama.modeling_llama import (     LlamaForQuestionAnswering,     Llama...

[View in documentation](modular_qwen3_next.py_docs.md)

### `modeling_mixtral`

Occurrences: 1

Context: ...    LlamaForTokenClassification, ) from ..mixtral.modeling_mixtral import MixtralForCausalLM from ..qwen2_moe.modeli...

[View in documentation](modular_qwen3_next.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import MoeCausalLMOutputWithPast, MoeModelOutputW...

[View in documentation](modular_qwen3_next.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...lLMOutputWithPast, MoeModelOutputWithPast from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_qwen3_next.py_docs.md)

### `new_tensor_shape_ba`

Occurrences: 2

Context: ...um_v_heads // self.num_k_heads,         )         new_tensor_shape_ba = mixed_ba.size()[:-1] + (self.num_k_heads, 2 * s...

[View in documentation](modular_qwen3_next.py_docs.md)

### `new_tensor_shape_qkvz`

Occurrences: 2

Context: ...`mixed_qkvz` and `mixed_ba`.         """          new_tensor_shape_qkvz = mixed_qkvz.size()[:-1] + (             self.num...

[View in documentation](modular_qwen3_next.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ention,     }     _is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modular_qwen3_next.py_docs.md)

### `num_attention_heads`

Occurrences: 2

Context: ..."head_dim", None) or config.hidden_size // config.num_attention_heads         dim = int(head_dim * partial_rotary_facto...

[View in documentation](modular_qwen3_next.py_docs.md)

### `num_experts`

Occurrences: 3

Context: ... config.mlp_only_layers) and (             config.num_experts > 0 and (layer_idx + 1) % config.decoder_sparse_s...

[View in documentation](modular_qwen3_next.py_docs.md)

### `num_heads`

Occurrences: 6

Context: ...` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and...

[View in documentation](modular_qwen3_next.py_docs.md)

### `num_hidden_layers`

Occurrences: 7

Context: ...er_layers = [             i for i in range(config.num_hidden_layers) if self.layer_types[i] == "full_attention"      ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `num_k_heads`

Occurrences: 13

Context: ...eads = config.linear_num_value_heads         self.num_k_heads = config.linear_num_key_heads         self.head_k...

[View in documentation](modular_qwen3_next.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...or gated deltanet cache. Each of these lists has `num_layers` tensors. The expected shape for each tensor     ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `num_v_heads`

Occurrences: 16

Context: ...elf.hidden_size = config.hidden_size         self.num_v_heads = config.linear_num_value_heads         self.num_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...* torch.sigmoid(gate)          attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_qwen3_next.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...           in_channels=self.conv_dim,             out_channels=self.conv_dim,             bias=False,           ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...lt_dtype(),             )         )          self.out_proj = nn.Linear(self.value_dim, self.hidden_size, bia...

[View in documentation](modular_qwen3_next.py_docs.md)

### `output_final_state`

Occurrences: 6

Context: ...a,     chunk_size=64,     initial_state=None,     output_final_state=False,     use_qk_l2norm_in_kernel=False, ):     ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `output_router_logits`

Occurrences: 3

Context: ...        use_cache: Optional[bool] = None,         output_router_logits: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_qwen3_next.py_docs.md)

### `pad_size`

Occurrences: 7

Context: ... = key.shape     v_head_dim = value.shape[-1]     pad_size = (chunk_size - sequence_length % chunk_size) % c...

[View in documentation](modular_qwen3_next.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ing(config.vocab_size, config.hidden_size, config.pad_token_id)         self.layers = nn.ModuleList(            ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `partial_rotary_factor`

Occurrences: 3

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `past_key_values`

Occurrences: 22

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `past_seen_tokens`

Occurrences: 5

Context: ...   query_length = cache_position.shape[0]         past_seen_tokens = self.get_seq_length(layer_idx)         kv_lengt...

[View in documentation](modular_qwen3_next.py_docs.md)

### `position_embeddings`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_qwen3_next.py_docs.md)

### `position_ids`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_qwen3_next.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Qwen3NextRMSNorm(config.hidden_size, eps=config...

[View in documentation](modular_qwen3_next.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_qwen3_next.py_docs.md)

### `projected_states_ba`

Occurrences: 2

Context: ...s_qkvz = self.in_proj_qkvz(hidden_states)         projected_states_ba = self.in_proj_ba(hidden_states)         query, k...

[View in documentation](modular_qwen3_next.py_docs.md)

### `projected_states_qkvz`

Occurrences: 2

Context: ..._params.recurrent_states[self.layer_idx]          projected_states_qkvz = self.in_proj_qkvz(hidden_states)         projec...

[View in documentation](modular_qwen3_next.py_docs.md)

### `projection_size_ba`

Occurrences: 2

Context: ...z = self.key_dim * 2 + self.value_dim * 2         projection_size_ba = self.num_v_heads * 2         self.in_proj_qkvz ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `projection_size_qkvz`

Occurrences: 2

Context: ...  # projection of the input hidden states         projection_size_qkvz = self.key_dim * 2 + self.value_dim * 2         p...

[View in documentation](modular_qwen3_next.py_docs.md)

### `q_norm`

Occurrences: 1

Context: ...pe(*input_shape, -1)          query_states = self.q_norm(query_states.view(hidden_shape)).transpose(1, 2) ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ... super().__init__(config, layer_idx)         self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modular_qwen3_next.py_docs.md)

### `query_length`

Occurrences: 2

Context: ... layer.         """         kv_offset = 0         query_length = cache_position.shape[0]         past_seen_token...

[View in documentation](modular_qwen3_next.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states, gate = torch.chunk(             self.q_proj(hidd...

[View in documentation](modular_qwen3_next.py_docs.md)

### `recurrent_gated_delta_rule`

Occurrences: 2

Context: ...rule or torch_chunk_gated_delta_rule         self.recurrent_gated_delta_rule = fused_recurrent_gated_delta_rule or torch_recur...

[View in documentation](modular_qwen3_next.py_docs.md)

### `recurrent_state`

Occurrences: 2

Context: ...he_params.conv_states[self.layer_idx]             recurrent_state = cache_params.recurrent_states[self.layer_idx]  ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `recurrent_states`

Occurrences: 6

Context: ...hape of `(batch_size, d_inner, d_conv)`,     and `recurrent_states` represents the recurrent state and has a shape o...

[View in documentation](modular_qwen3_next.py_docs.md)

### `reorder_cache`

Occurrences: 1

Context: ...[layer_idx], self.value_cache[layer_idx]      def reorder_cache(self, beam_idx: torch.LongTensor):         """Reo...

[View in documentation](modular_qwen3_next.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: .../ self.num_k_heads > 1:             query = query.repeat_interleave(self.num_v_heads // self.num_k_heads, dim=2)     ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_qwen3_next.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...den_act]         self.layer_norm_epsilon = config.rms_norm_eps          # QKV         self.conv_dim = self.key_d...

[View in documentation](modular_qwen3_next.py_docs.md)

### `rope_parameters`

Occurrences: 1

Context: ... type of RoPE).         """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = get...

[View in documentation](modular_qwen3_next.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modular_qwen3_next.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Qwen3NextRotaryEmbedding(config=config)        ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `router_logits`

Occurrences: 1

Context: ... [r"^mtp.*"]     _can_record_outputs = {         "router_logits": OutputRecorder(Qwen3NextSparseMoeBlock, index=1...

[View in documentation](modular_qwen3_next.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ....layer_type == "full_attention":             self.self_attn = Qwen3NextAttention(config, layer_idx)          ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `seq_idx`

Occurrences: 1

Context: ...  activation=self.activation,                     seq_idx=None,                 )             else:        ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `seq_len`

Occurrences: 10

Context: ... can handle both the attention cache (which has a seq_len dimension) and the linear attention     cache (wh...

[View in documentation](modular_qwen3_next.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...value, beta, g)     ]      batch_size, num_heads, sequence_length, k_head_dim = key.shape     v_head_dim = value.sh...

[View in documentation](modular_qwen3_next.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...=config.attention_bias         )         del self.sliding_window      def forward(         self,         hidden_st...

[View in documentation](modular_qwen3_next.py_docs.md)

### `split_arg_list_ba`

Occurrences: 2

Context: ...num_k_heads * self.head_v_dim),         ]         split_arg_list_ba = [self.num_v_heads // self.num_k_heads, self.num...

[View in documentation](modular_qwen3_next.py_docs.md)

### `split_arg_list_qkvz`

Occurrences: 2

Context: ..._ba = mixed_ba.view(*new_tensor_shape_ba)         split_arg_list_qkvz = [             self.head_k_dim,             self...

[View in documentation](modular_qwen3_next.py_docs.md)

### `ssm_states`

Occurrences: 2

Context: ...e` for attention cache and `conv_states`     and `ssm_states` for gated deltanet cache. Each of these lists ha...

[View in documentation](modular_qwen3_next.py_docs.md)

### `state_len`

Occurrences: 2

Context: ..._, hidden_size, seq_len = hidden_states.shape     state_len = conv_state.shape[-1]      hidden_states_new = t...

[View in documentation](modular_qwen3_next.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...en3NextConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["Qwen3NextDecoder...

[View in documentation](modular_qwen3_next.py_docs.md)

### `torch`

Occurrences: 84

Context: ...e from typing import Any, Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modular_qwen3_next.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... import Any, Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modular_qwen3_next.py_docs.md)

### `torch_causal_conv1d_update`

Occurrences: 2

Context: ...t)         return attn_output, attn_weights   def torch_causal_conv1d_update(     hidden_states,     conv_state,     weight,  ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `torch_chunk_gated_delta_rule`

Occurrences: 2

Context: ...eepdim=True) + eps)     return x * inv_norm   def torch_chunk_gated_delta_rule(     query,     key,     value,     g,     beta, ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `torch_recurrent_gated_delta_rule`

Occurrences: 2

Context: ... return core_attn_out, last_recurrent_state   def torch_recurrent_gated_delta_rule(     query, key, value, g, beta, initial_state, o...

[View in documentation](modular_qwen3_next.py_docs.md)

### `total_sequence_length`

Occurrences: 2

Context: ...0, pad_size))     g = F.pad(g, (0, pad_size))     total_sequence_length = sequence_length + pad_size     scale = 1 / (que...

[View in documentation](modular_qwen3_next.py_docs.md)

### `transformer_layers`

Occurrences: 3

Context: ...elf.layer_types = config.layer_types         self.transformer_layers = [             i for i in range(config.num_hidde...

[View in documentation](modular_qwen3_next.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...plementation         Args:             config ([`~transformers.PreTrainedConfig`]):                 The model co...

[View in documentation](modular_qwen3_next.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Any, Optional, Union  import torch import ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `update`

Occurrences: 2

Context: ...f):         return len(self.layer_types)      def update(         self,         key_states: torch.Tensor, ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `use_cache`

Occurrences: 7

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_qwen3_next.py_docs.md)

### `use_precomputed_states`

Occurrences: 3

Context: ...h_size, seq_len, _ = hidden_states.shape          use_precomputed_states = (             cache_params is not None         ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `v_beta`

Occurrences: 4

Context: ....shape[-1] ** 0.5)     query = query * scale      v_beta = value * beta.unsqueeze(-1)     k_beta = key * b...

[View in documentation](modular_qwen3_next.py_docs.md)

### `v_head_dim`

Occurrences: 5

Context: ...eads, sequence_length, k_head_dim = key.shape     v_head_dim = value.shape[-1]     pad_size = (chunk_size - se...

[View in documentation](modular_qwen3_next.py_docs.md)

### `v_new`

Occurrences: 3

Context: ...cumdecay[:, :, i]) @ last_recurrent_state         v_new = v_i - v_prime         attn_inter = (q_i * g[:, ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `v_prime`

Occurrences: 2

Context: ...ecay_mask[:, :, i]).masked_fill_(mask, 0)         v_prime = (k_cumdecay[:, :, i]) @ last_recurrent_state   ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...ape)).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_qwen3_next.py_docs.md)

### `value_cache`

Occurrences: 10

Context: ...as two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_states`     and `s...

[View in documentation](modular_qwen3_next.py_docs.md)

### `value_dim`

Occurrences: 5

Context: ...= self.head_k_dim * self.num_k_heads         self.value_dim = self.head_v_dim * self.num_v_heads          sel...

[View in documentation](modular_qwen3_next.py_docs.md)

### `value_states`

Occurrences: 7

Context: ...  self,         key_states: torch.Tensor,         value_states: torch.Tensor,         layer_idx: int,         ca...

[View in documentation](modular_qwen3_next.py_docs.md)

### `variance_epsilon`

Occurrences: 2

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states, gate=...

[View in documentation](modular_qwen3_next.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...)         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_size, config.pad_token_id)        ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...if not is_fast_path_available:             logger.warning_once(                 "The fast path is not available ...

[View in documentation](modular_qwen3_next.py_docs.md)

### `z_shape_og`

Occurrences: 2

Context: ...s[self.layer_idx] = last_recurrent_state          z_shape_og = z.shape         # reshape input data into 2D te...

[View in documentation](modular_qwen3_next.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...l_state.to(value)     )     core_attn_out = torch.zeros_like(value)     mask = torch.triu(torch.ones(chunk_siz...

[View in documentation](modular_qwen3_next.py_docs.md)

