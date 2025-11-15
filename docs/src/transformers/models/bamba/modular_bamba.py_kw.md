# Keywords: modular_bamba.py

**File**: `src/transformers/models/bamba/modular_bamba.py`
**Keywords extracted**: 266

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...h import nn  from transformers.activations import ACT2FN from transformers.models.jamba.modeling_jamba imp...

[View in documentation](modular_bamba.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...n as init from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_bamba.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, BambaForCausalLM          >>> model = BambaForCa...

[View in documentation](modular_bamba.py_docs.md)

### `BambaAttention`

Occurrences: 2

Context: ...ass], dim=-1)     return q_embed, k_embed   class BambaAttention(LlamaAttention):     pass   class BambaRMSNormGat...

[View in documentation](modular_bamba.py_docs.md)

### `BambaConfig`

Occurrences: 6

Context: ..._2_ssm_available from .configuration_bamba import BambaConfig   if is_mamba_2_ssm_available():     from mamba_s...

[View in documentation](modular_bamba.py_docs.md)

### `BambaDecoderLayer`

Occurrences: 3

Context: ...lass BambaRMSNorm(LlamaRMSNorm):     pass   class BambaDecoderLayer(JambaAttentionDecoderLayer):     def __init__(sel...

[View in documentation](modular_bamba.py_docs.md)

### `BambaFlashAttentionKwargs`

Occurrences: 4

Context: ...)   logger = logging.get_logger(__name__)   class BambaFlashAttentionKwargs(TypedDict, total=False):     """     Keyword argu...

[View in documentation](modular_bamba.py_docs.md)

### `BambaForCausalLM`

Occurrences: 4

Context: ...mba_mask = None         return mamba_mask   class BambaForCausalLM(LlamaForCausalLM):     def __init__(self, config)...

[View in documentation](modular_bamba.py_docs.md)

### `BambaMLP`

Occurrences: 2

Context: ...e_params, cache_position, attention_mask)   class BambaMLP(LlamaMLP):     pass   class BambaRMSNorm(LlamaRMS...

[View in documentation](modular_bamba.py_docs.md)

### `BambaMixer`

Occurrences: 3

Context: ...s.models.mamba2.modeling_mamba2.Mamba2Mixer class BambaMixer(nn.Module):     """     Compute ∆, A, B, C, and D...

[View in documentation](modular_bamba.py_docs.md)

### `BambaModel`

Occurrences: 2

Context: ...     init.ones_(module.D)   @auto_docstring class BambaModel(BambaPreTrainedModel):     def __init__(self, con...

[View in documentation](modular_bamba.py_docs.md)

### `BambaPreTrainedModel`

Occurrences: 3

Context: ...)          return outputs   @auto_docstring class BambaPreTrainedModel(PreTrainedModel):     config: BambaConfig     bas...

[View in documentation](modular_bamba.py_docs.md)

### `BambaRMSNorm`

Occurrences: 2

Context: ...ask)   class BambaMLP(LlamaMLP):     pass   class BambaRMSNorm(LlamaRMSNorm):     pass   class BambaDecoderLayer...

[View in documentation](modular_bamba.py_docs.md)

### `BambaRMSNormGated`

Occurrences: 2

Context: ... BambaAttention(LlamaAttention):     pass   class BambaRMSNormGated(MambaRMSNormGated):     pass   # Adapted from tra...

[View in documentation](modular_bamba.py_docs.md)

### `BambaRotaryEmbedding`

Occurrences: 2

Context: ...for _ in range(config.num_hidden_layers)]   class BambaRotaryEmbedding(LlamaRotaryEmbedding):     pass   # Adapted from ...

[View in documentation](modular_bamba.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 4

Context: ...tionMaskConverter from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWithPast from ...modeling_utils im...

[View in documentation](modular_bamba.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...[BambaFlashAttentionKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_bamba.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 IBM and the HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modular_bamba.py_docs.md)

### `HybridMambaAttentionDynamicCache`

Occurrences: 16

Context: ...m transformers.models.jamba.modeling_jamba import HybridMambaAttentionDynamicCache, JambaAttentionDecoderLayer from transformers.mod...

[View in documentation](modular_bamba.py_docs.md)

### `IntTensor`

Occurrences: 4

Context: ...nce length for key state.         seq_idx (`torch.IntTensor):             Index of each packed sequence.     ...

[View in documentation](modular_bamba.py_docs.md)

### `JambaAttentionDecoderLayer`

Occurrences: 2

Context: ...ng_jamba import HybridMambaAttentionDynamicCache, JambaAttentionDecoderLayer from transformers.models.llama.modeling_llama imp...

[View in documentation](modular_bamba.py_docs.md)

### `LlamaAttention`

Occurrences: 2

Context: ...sformers.models.llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM,     LlamaMLP,     LlamaRMS...

[View in documentation](modular_bamba.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...aForCausalLM,     LlamaMLP,     LlamaRMSNorm,     LlamaRotaryEmbedding,     rotate_half, ) from transformers.models.mamb...

[View in documentation](modular_bamba.py_docs.md)

### `LongTensor`

Occurrences: 18

Context: ...s.      Attributes:         cu_seq_lens_q (`torch.LongTensor`)             Gets cumulative sequence length for...

[View in documentation](modular_bamba.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...g.layers_block_type[i]))         self.layers = nn.ModuleList(decoder_layers)          self._attn_implementatio...

[View in documentation](modular_bamba.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...        if seq_idx is not None:             raise NotImplementedError(                 "`seq_idx` support requires fast...

[View in documentation](modular_bamba.py_docs.md)

### `Optional`

Occurrences: 39

Context: ...e. """PyTorch Bamba model."""  from typing import Optional, TypedDict, Union  import torch from torch import...

[View in documentation](modular_bamba.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...salLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_bamba.py_docs.md)

### `PretrainedModel`

Occurrences: 1

Context: ...stantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(se...

[View in documentation](modular_bamba.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Bamba model."""  from typing import Optional, Typ...

[View in documentation](modular_bamba.py_docs.md)

### `TypedDict`

Occurrences: 2

Context: ...rch Bamba model."""  from typing import Optional, TypedDict, Union  import torch from torch import nn  from t...

[View in documentation](modular_bamba.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import (     auto_docstring,     ca...

[View in documentation](modular_bamba.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...onfig, layer_idx)         else:             raise ValueError("Invalid layer_type")      def forward(         s...

[View in documentation](modular_bamba.py_docs.md)

### `__init__`

Occurrences: 9

Context: ...(batch_size, d_inner, d_state)`.     """      def __init__(self, config: BambaConfig, batch_size, dtype=torc...

[View in documentation](modular_bamba.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ..._is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_bamba.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 2

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modular_bamba.py_docs.md)

### `_update_causal_mask`

Occurrences: 2

Context: ...position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention_mask, inputs_embeds, cache...

[View in documentation](modular_bamba.py_docs.md)

### `_update_mamba_mask`

Occurrences: 2

Context: ...ut_attentions         )         mamba_mask = self._update_mamba_mask(attention_mask, cache_position)         position_...

[View in documentation](modular_bamba.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...idden_states, position_ids=position_ids)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_bamba.py_docs.md)

### `all_self_attns`

Occurrences: 3

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modular_bamba.py_docs.md)

### `apply_mask_to_padding_states`

Occurrences: 5

Context: ...deling_mamba2 import (     MambaRMSNormGated,     apply_mask_to_padding_states,     pad_tensor_by_size,     reshape_into_chunks,...

[View in documentation](modular_bamba.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ... Adapted from transformers.models.glm.modular_glm.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modular_bamba.py_docs.md)

### `attention_mask`

Occurrences: 56

Context: ...ition: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         seq_idx: ...

[View in documentation](modular_bamba.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modular_bamba.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...ng_utils import Unpack from ...utils import (     auto_docstring,     can_return_tuple,     logging, ) from ...uti...

[View in documentation](modular_bamba.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: BambaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modular_bamba.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modular_bamba.py_docs.md)

### `batch_size`

Occurrences: 54

Context: ..., `key_cache` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_...

[View in documentation](modular_bamba.py_docs.md)

### `cache`

Occurrences: 23

Context: ...ambaAttentionDynamicCache):     """     A dynamic cache that can handle both the attention cache (which h...

[View in documentation](modular_bamba.py_docs.md)

### `cache_device`

Occurrences: 3

Context: ...rding the cache is on the same device             cache_device = cache_params.ssm_states[self.layer_idx].device ...

[View in documentation](modular_bamba.py_docs.md)

### `cache_params`

Occurrences: 35

Context: ...elf,         hidden_states: torch.Tensor,         cache_params: Optional[HybridMambaAttentionDynamicCache] = Non...

[View in documentation](modular_bamba.py_docs.md)

### `cache_position`

Occurrences: 45

Context: ...HybridMambaAttentionDynamicCache] = None,         cache_position: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_bamba.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ...ck from ...utils import (     auto_docstring,     can_return_tuple,     logging, ) from ...utils.import_utils import...

[View in documentation](modular_bamba.py_docs.md)

### `causal_conv1d`

Occurrences: 2

Context: ...= None  if is_causal_conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update els...

[View in documentation](modular_bamba.py_docs.md)

### `causal_conv1d_fn`

Occurrences: 5

Context: ...conv1d_available():     from causal_conv1d import causal_conv1d_fn, causal_conv1d_update else:     causal_conv1d_upd...

[View in documentation](modular_bamba.py_docs.md)

### `causal_mask`

Occurrences: 20

Context: ...sition_ids = cache_position.unsqueeze(0)          causal_mask = self._update_causal_mask(             attention...

[View in documentation](modular_bamba.py_docs.md)

### `chunk_size`

Occurrences: 12

Context: ... self.head_dim = config.mamba_d_head         self.chunk_size = config.mamba_chunk_size          # FIXME:      ...

[View in documentation](modular_bamba.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "Hey, are you conscious? Can yo...

[View in documentation](modular_bamba.py_docs.md)

### `configuration_bamba`

Occurrences: 1

Context: ..._conv1d_available, is_mamba_2_ssm_available from .configuration_bamba import BambaConfig   if is_mamba_2_ssm_available(...

[View in documentation](modular_bamba.py_docs.md)

### `contextualized_states`

Occurrences: 3

Context: ...and D the state space parameters and compute the `contextualized_states`.     A, D are input independent (see Mamba paper...

[View in documentation](modular_bamba.py_docs.md)

### `conv_dim`

Occurrences: 8

Context: ...01         self.time_step_max = 0.1          self.conv_dim = self.intermediate_size + 2 * self.n_groups * se...

[View in documentation](modular_bamba.py_docs.md)

### `conv_kernel_size`

Occurrences: 7

Context: ...vious_state = False  # only used by mamba         conv_kernel_size = config.mamba_d_conv         ssm_state_size = co...

[View in documentation](modular_bamba.py_docs.md)

### `conv_states`

Occurrences: 22

Context: ...cache` and `value_cache` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of th...

[View in documentation](modular_bamba.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 2

Context: ...mulative sequence length for query state.         cu_seq_lens_k (`torch.LongTensor`)             Gets cumulative ...

[View in documentation](modular_bamba.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 2

Context: ...h.compile` graph breaks.      Attributes:         cu_seq_lens_q (`torch.LongTensor`)             Gets cumulative ...

[View in documentation](modular_bamba.py_docs.md)

### `cuda_kernels_forward`

Occurrences: 2

Context: ...e used when running the model on a GPU")      def cuda_kernels_forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_bamba.py_docs.md)

### `d_conv`

Occurrences: 4

Context: ...n state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ssm state ...

[View in documentation](modular_bamba.py_docs.md)

### `d_inner`

Occurrences: 2

Context: ...onvolution state and has a shape of `(batch_size, d_inner, d_conv)`,     and `ssm_states` represents the ss...

[View in documentation](modular_bamba.py_docs.md)

### `d_state`

Occurrences: 1

Context: ...m state and has a shape of `(batch_size, d_inner, d_state)`.     """      def __init__(self, config: BambaC...

[View in documentation](modular_bamba.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPast = self....

[View in documentation](modular_bamba.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modular_bamba.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModelOutputWithPa...

[View in documentation](modular_bamba.py_docs.md)

### `decay_chunk`

Occurrences: 4

Context: ...cat([previous_states, states], dim=1)             decay_chunk = torch.exp(segment_sum(nn.functional.pad(A_cumsu...

[View in documentation](modular_bamba.py_docs.md)

### `decay_states`

Occurrences: 2

Context: ...tion of off-diagonal blocks; B terms)             decay_states = torch.exp(A_cumsum[:, :, :, -1:] - A_cumsum)   ...

[View in documentation](modular_bamba.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ... = () if output_attentions else None          for decoder_layer in self.layers:             # Depending on the la...

[View in documentation](modular_bamba.py_docs.md)

### `decoder_layers`

Occurrences: 3

Context: ...ze, config.hidden_size, self.padding_idx)         decoder_layers = []         for i in range(config.num_hidden_lay...

[View in documentation](modular_bamba.py_docs.md)

### `dt_bias`

Occurrences: 14

Context: ...t in init_weights of PretrainedModel         self.dt_bias = nn.Parameter(torch.ones(self.num_heads))       ...

[View in documentation](modular_bamba.py_docs.md)

### `dt_limit`

Occurrences: 1

Context: ...elf.time_step_limit == (0.0, float("inf")) else {"dt_limit": self.time_step_limit}              # 2-4. Fused...

[View in documentation](modular_bamba.py_docs.md)

### `dt_limit_kwargs`

Occurrences: 3

Context: ...s) or (intermediate_size, state_size)             dt_limit_kwargs = {} if self.time_step_limit == (0.0, float("inf"...

[View in documentation](modular_bamba.py_docs.md)

### `dt_softplus`

Occurrences: 2

Context: ...                 dt_bias=dt_bias,                 dt_softplus=True,             )             hidden_states = h...

[View in documentation](modular_bamba.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.FloatTensor`...

[View in documentation](modular_bamba.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modular_bamba.py_docs.md)

### `empty_past_kv`

Occurrences: 4

Context: ...type, `HybridMambaAttentionDynamicCache`          empty_past_kv = past_key_values is None          # If we have c...

[View in documentation](modular_bamba.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...mbaMLP if num_experts == 1 else None         self.feed_forward = ffn_layer_class(config)          self.layer_typ...

[View in documentation](modular_bamba.py_docs.md)

### `ffn_layer_class`

Occurrences: 2

Context: ...l self.self_attn          num_experts = 1         ffn_layer_class = BambaMLP if num_experts == 1 else None         ...

[View in documentation](modular_bamba.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modular_bamba.py_docs.md)

### `final_layernorm`

Occurrences: 2

Context: ...tation = config._attn_implementation         self.final_layernorm = BambaRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modular_bamba.py_docs.md)

### `forward`

Occurrences: 8

Context: ...turn contextualized_states     # fmt: on      def forward(         self,         hidden_states,         cac...

[View in documentation](modular_bamba.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ForCausalLM          >>> model = BambaForCausalLM.from_pretrained("...")         >>> tokenizer = AutoTokenizer.from...

[View in documentation](modular_bamba.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...tensors="pt")          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modular_bamba.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...v1d_fn, causal_conv1d_update))   logger = logging.get_logger(__name__)   class BambaFlashAttentionKwargs(Typed...

[View in documentation](modular_bamba.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ... mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_bamba.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...BambaRotaryEmbedding(config=config)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modular_bamba.py_docs.md)

### `groups_time_state_size`

Occurrences: 5

Context: ...ch_size, seq_len, _ = hidden_states.shape         groups_time_state_size = self.n_groups * self.ssm_state_size          us...

[View in documentation](modular_bamba.py_docs.md)

### `has_previous_state`

Occurrences: 5

Context: ...lock_type = config.layers_block_type         self.has_previous_state = False  # only used by mamba         conv_kernel...

[View in documentation](modular_bamba.py_docs.md)

### `head_dim`

Occurrences: 33

Context: ...have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and `ssm_states` have ...

[View in documentation](modular_bamba.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ....mamba_conv_bias         self.activation = config.hidden_act         self.act = ACT2FN[config.hidden_act]     ...

[View in documentation](modular_bamba.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...                    (config.mamba_expand * config.hidden_size + 2 * config.mamba_n_groups * ssm_state_size),   ...

[View in documentation](modular_bamba.py_docs.md)

### `hidden_states`

Occurrences: 73

Context: ...  def cuda_kernels_forward(         self,         hidden_states: torch.Tensor,         cache_params: Optional[Hyb...

[View in documentation](modular_bamba.py_docs.md)

### `hidden_states_reshaped`

Occurrences: 2

Context: ..._groups, C.shape[1] // self.n_groups)             hidden_states_reshaped = hidden_states.view(batch_size, self.num_heads, ...

[View in documentation](modular_bamba.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...   can_return_tuple,     logging, ) from ...utils.import_utils import is_causal_conv1d_available, is_mamba_2_ssm...

[View in documentation](modular_bamba.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...size         self.conv1d = nn.Conv1d(             in_channels=self.conv_dim,             out_channels=self.conv...

[View in documentation](modular_bamba.py_docs.md)

### `in_proj`

Occurrences: 4

Context: ...ize + self.conv_dim + self.num_heads         self.in_proj = nn.Linear(             self.hidden_size,       ...

[View in documentation](modular_bamba.py_docs.md)

### `init_weights`

Occurrences: 1

Context: ...on)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.dt_bias = nn.Para...

[View in documentation](modular_bamba.py_docs.md)

### `initialization`

Occurrences: 2

Context: ..._into_chunks,     segment_sum, )  from ... import initialization as init from ...modeling_attn_mask_utils import A...

[View in documentation](modular_bamba.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...cessed tokens         # Exception 1: when passing input_embeds, input_ids may be missing entries         # Excep...

[View in documentation](modular_bamba.py_docs.md)

### `input_ids`

Occurrences: 23

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_bamba.py_docs.md)

### `input_layernorm`

Occurrences: 1

Context: ...ual = hidden_states          hidden_states = self.input_layernorm(hidden_states)          # this is a hybrid decode...

[View in documentation](modular_bamba.py_docs.md)

### `input_states`

Occurrences: 6

Context: ... off     def torch_forward(         self,         input_states,         cache_params: Optional[HybridMambaAttent...

[View in documentation](modular_bamba.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...lf,         attention_mask: torch.Tensor,         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modular_bamba.py_docs.md)

### `inputs_embeds`

Occurrences: 17

Context: ...HybridMambaAttentionDynamicCache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_bamba.py_docs.md)

### `intermediate_size`

Occurrences: 14

Context: ...nv_kernel_size = config.mamba_d_conv         self.intermediate_size = int(config.mamba_expand * self.hidden_size)    ...

[View in documentation](modular_bamba.py_docs.md)

### `inv_dt`

Occurrences: 1

Context: ...scretization)         # instantiate once and copy inv_dt in init_weights of PretrainedModel         self.d...

[View in documentation](modular_bamba.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  # For SDPA, when possible, we will rely on its `is_causal` argument instead of its `attn_mask` argument, in...

[View in documentation](modular_bamba.py_docs.md)

### `is_causal_conv1d_available`

Occurrences: 2

Context: ...     logging, ) from ...utils.import_utils import is_causal_conv1d_available, is_mamba_2_ssm_available from .configuration_bam...

[View in documentation](modular_bamba.py_docs.md)

### `is_fast_path_available`

Occurrences: 3

Context: ...sal_conv1d_update, causal_conv1d_fn = None, None  is_fast_path_available = all((selective_state_update, causal_conv1d_fn, ...

[View in documentation](modular_bamba.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modular_bamba.py_docs.md)

### `k_embed`

Occurrences: 4

Context: ... = (q_rot * cos) + (rotate_half(q_rot) * sin)     k_embed = (k_rot * cos) + (rotate_half(k_rot) * sin)     ...

[View in documentation](modular_bamba.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ......, :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:]      #...

[View in documentation](modular_bamba.py_docs.md)

### `k_rot`

Occurrences: 3

Context: ...ss = q[..., :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:...

[View in documentation](modular_bamba.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         bias=config.mamba_conv_bias,             kernel_size=self.conv_kernel_size,             groups=self.co...

[View in documentation](modular_bamba.py_docs.md)

### `key_cache`

Occurrences: 4

Context: ...    This cache has two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_...

[View in documentation](modular_bamba.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modular_bamba.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=next_c...

[View in documentation](modular_bamba.py_docs.md)

### `layer_idx`

Occurrences: 29

Context: ... """      def __init__(self, config: BambaConfig, layer_idx: int):         super().__init__()         self.nu...

[View in documentation](modular_bamba.py_docs.md)

### `layer_mask`

Occurrences: 2

Context: ...(Mamba) or 4D causal mask (Attention)             layer_mask = mamba_mask if decoder_layer.layer_type == "mamb...

[View in documentation](modular_bamba.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 2

Context: ...f.use_bias = config.mamba_proj_bias          self.layer_norm_epsilon = config.rms_norm_eps          self.n_groups = co...

[View in documentation](modular_bamba.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modular_bamba.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs: BaseModel...

[View in documentation](modular_bamba.py_docs.md)

### `layer_type`

Occurrences: 10

Context: ...init__(self, config: BambaConfig, layer_idx: int, layer_type: str = "mamba"):         super().__init__(config,...

[View in documentation](modular_bamba.py_docs.md)

### `layers_block_type`

Occurrences: 4

Context: ..., dtype=torch.float16, device=None):         self.layers_block_type = config.layers_block_type         self.has_previ...

[View in documentation](modular_bamba.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_bamba.py_docs.md)

### `logits_to_keep`

Occurrences: 5

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modular_bamba.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_chunk_scan_combined`

Occurrences: 2

Context: ...    from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_conv1d_scan_combined else:     selec...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_chunk_size`

Occurrences: 1

Context: ...fig.mamba_d_head         self.chunk_size = config.mamba_chunk_size          # FIXME:         self.time_step_limit = ...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_conv_bias`

Occurrences: 2

Context: ...x = layer_idx         self.use_conv_bias = config.mamba_conv_bias         self.activation = config.hidden_act      ...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_d_conv`

Occurrences: 2

Context: ...y used by mamba         conv_kernel_size = config.mamba_d_conv         ssm_state_size = config.mamba_d_state    ...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_d_head`

Occurrences: 2

Context: ...fig.mamba_n_heads,                         config.mamba_d_head,                         ssm_state_size,         ...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_d_state`

Occurrences: 2

Context: ...nfig.mamba_d_conv         ssm_state_size = config.mamba_d_state          self.conv_states = []         self.ssm_s...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_expand`

Occurrences: 2

Context: ...      batch_size,                         (config.mamba_expand * config.hidden_size + 2 * config.mamba_n_groups ...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_mask`

Occurrences: 5

Context: ...t_key_values, output_attentions         )         mamba_mask = self._update_mamba_mask(attention_mask, cache_p...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_n_groups`

Occurrences: 2

Context: ...ig.mamba_expand * config.hidden_size + 2 * config.mamba_n_groups * ssm_state_size),                         conv_k...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_n_heads`

Occurrences: 2

Context: ...       batch_size,                         config.mamba_n_heads,                         config.mamba_d_head,    ...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_proj_bias`

Occurrences: 1

Context: ...config.hidden_act]         self.use_bias = config.mamba_proj_bias          self.layer_norm_epsilon = config.rms_nor...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_ssm`

Occurrences: 4

Context: ...aConfig   if is_mamba_2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selectiv...

[View in documentation](modular_bamba.py_docs.md)

### `mamba_ssm.ops.triton.selective_state_update`

Occurrences: 1

Context: ...aConfig   if is_mamba_2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modular_bamba.py_docs.md)

### `mamba_ssm.ops.triton.ssd_combined`

Occurrences: 1

Context: ...ate_update import selective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modular_bamba.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modular_bamba.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modular_bamba.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...sk.long().cumsum(-1) - 1             position_ids.masked_fill_(attention_mask == 0, 1)             if not empty_...

[View in documentation](modular_bamba.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modular_bamba.py_docs.md)

### `max_length_k`

Occurrences: 2

Context: ... Maximum sequence length for query state.         max_length_k (`int`):             Maximum sequence length for ...

[View in documentation](modular_bamba.py_docs.md)

### `max_length_q`

Occurrences: 2

Context: ...cumulative sequence length for key state.         max_length_q (`int`):             Maximum sequence length for ...

[View in documentation](modular_bamba.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modular_bamba.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...embeds is not None and empty_past_kv:             model_inputs = {"inputs_embeds": inputs_embeds}         else: ...

[View in documentation](modular_bamba.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...)  from ... import initialization as init from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_ou...

[View in documentation](modular_bamba.py_docs.md)

### `modeling_jamba`

Occurrences: 2

Context: ...ions import ACT2FN from transformers.models.jamba.modeling_jamba import HybridMambaAttentionDynamicCache, JambaAtt...

[View in documentation](modular_bamba.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...entionDecoderLayer from transformers.models.llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM...

[View in documentation](modular_bamba.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_outputs import BaseModelOutputWithPast, CausalLMOutputWit...

[View in documentation](modular_bamba.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...delOutputWithPast, CausalLMOutputWithPast from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_bamba.py_docs.md)

### `modular_glm`

Occurrences: 1

Context: ...    pass   # Adapted from transformers.models.glm.modular_glm.apply_rotary_pos_emb def apply_rotary_pos_emb(q, ...

[View in documentation](modular_bamba.py_docs.md)

### `n_groups`

Occurrences: 24

Context: ..._norm_epsilon = config.rms_norm_eps          self.n_groups = config.mamba_n_groups         self.head_dim = c...

[View in documentation](modular_bamba.py_docs.md)

### `new_states`

Occurrences: 3

Context: ...y_chunk = decay_chunk.transpose(1, 3)             new_states = (decay_chunk[..., None, None] * states[:, :, No...

[View in documentation](modular_bamba.py_docs.md)

### `next_cache`

Occurrences: 2

Context: ...ast_key_values.has_previous_state = True          next_cache = None if not use_cache else past_key_values     ...

[View in documentation](modular_bamba.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...nDynamicCache     _is_stateful = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modular_bamba.py_docs.md)

### `norm_before_gate`

Occurrences: 1

Context: ...       ngroups=self.n_groups,                     norm_before_gate=False,                     return_final_states=Fa...

[View in documentation](modular_bamba.py_docs.md)

### `num_experts`

Occurrences: 2

Context: ..., layer_idx)          del self.self_attn          num_experts = 1         ffn_layer_class = BambaMLP if num_exp...

[View in documentation](modular_bamba.py_docs.md)

### `num_heads`

Occurrences: 40

Context: ...` and `value_cache` have a shape of `(batch_size, num_heads, seq_len, head_dim)`,     while `conv_states` and...

[View in documentation](modular_bamba.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...sformer_layers = []         for i in range(config.num_hidden_layers):             if self.layers_block_type[i] == "ma...

[View in documentation](modular_bamba.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...states` for mamba cache. Each of these lists has `num_layers` tensors. The expected shape for each tensor     ...

[View in documentation](modular_bamba.py_docs.md)

### `num_logits_to_keep`

Occurrences: 1

Context: ...sk,                 "logits_to_keep": self.config.num_logits_to_keep,                 "cache_position": cache_position...

[View in documentation](modular_bamba.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...           in_channels=self.conv_dim,             out_channels=self.conv_dim,             bias=config.mamba_conv...

[View in documentation](modular_bamba.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...rameter(torch.ones(self.num_heads))          self.out_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_bamba.py_docs.md)

### `outproj_bias`

Occurrences: 1

Context: ..._weight=self.out_proj.weight,                     outproj_bias=self.out_proj.bias,                     headdim=s...

[View in documentation](modular_bamba.py_docs.md)

### `outproj_weight`

Occurrences: 1

Context: ...s=self.norm.variance_epsilon,                     outproj_weight=self.out_proj.weight,                     outproj...

[View in documentation](modular_bamba.py_docs.md)

### `output_attentions`

Occurrences: 25

Context: ...HybridMambaAttentionDynamicCache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modular_bamba.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_bamba.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...nterleave(self.num_heads // self.n_groups, dim=2, output_size=self.num_heads)             C = C.repeat_interlea...

[View in documentation](modular_bamba.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...s, dim=2, output_size=self.num_heads)             pad_size = (self.chunk_size - seq_len % self.chunk_size) %...

[View in documentation](modular_bamba.py_docs.md)

### `pad_tensor_by_size`

Occurrences: 2

Context: ...SNormGated,     apply_mask_to_padding_states,     pad_tensor_by_size,     reshape_into_chunks,     segment_sum, )  fro...

[View in documentation](modular_bamba.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modular_bamba.py_docs.md)

### `padding_attention_mask`

Occurrences: 2

Context: ...length = attention_mask.shape[-1]                 padding_attention_mask = (attention_mask[:, None, None, :] == attention_...

[View in documentation](modular_bamba.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modular_bamba.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...h:, :                 ].to(dtype)                 padding_mask = causal_mask[:, :, :, :mask_length] + padding_at...

[View in documentation](modular_bamba.py_docs.md)

### `past_key_values`

Occurrences: 31

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[HybridMambaAttentionDynamicCache] = Non...

[View in documentation](modular_bamba.py_docs.md)

### `past_key_values_length`

Occurrences: 1

Context: ...      inputs_embeds=input_tensor,                 past_key_values_length=past_seen_tokens,                 is_training=sel...

[View in documentation](modular_bamba.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_bamba.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ...ition: Optional[torch.LongTensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_bamba.py_docs.md)

### `position_ids`

Occurrences: 30

Context: ..._pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modular_bamba.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @can_return_tuple     @auto_docstring     ...

[View in documentation](modular_bamba.py_docs.md)

### `pre_ff_layernorm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.pre_ff_layernorm(hidden_states)         hidden_states = self.feed_...

[View in documentation](modular_bamba.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_bamba.py_docs.md)

### `previous_states`

Occurrences: 3

Context: ...       if use_precomputed_states:                 previous_states = cache_params.ssm_states[self.layer_idx][:, None...

[View in documentation](modular_bamba.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import (     auto_doc...

[View in documentation](modular_bamba.py_docs.md)

### `projected_states`

Occurrences: 6

Context: ...ing_states(hidden_states, attention_mask)         projected_states = self.in_proj(hidden_states)          # Set up d...

[View in documentation](modular_bamba.py_docs.md)

### `projection_size`

Occurrences: 2

Context: ...  # projection of the input hidden states         projection_size = self.intermediate_size + self.conv_dim + self.n...

[View in documentation](modular_bamba.py_docs.md)

### `q_embed`

Occurrences: 4

Context: ...y embeddings on the first half or full tensor     q_embed = (q_rot * cos) + (rotate_half(q_rot) * sin)     ...

[View in documentation](modular_bamba.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...enation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:]     k_...

[View in documentation](modular_bamba.py_docs.md)

### `q_rot`

Occurrences: 3

Context: ... concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:...

[View in documentation](modular_bamba.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...reates a causal 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape      ...

[View in documentation](modular_bamba.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...1, self.ssm_state_size).float()             B = B.repeat_interleave(self.num_heads // self.n_groups, dim=2, output_si...

[View in documentation](modular_bamba.py_docs.md)

### `reshape_into_chunks`

Occurrences: 2

Context: ...sk_to_padding_states,     pad_tensor_by_size,     reshape_into_chunks,     segment_sum, )  from ... import initializati...

[View in documentation](modular_bamba.py_docs.md)

### `return_final_states`

Occurrences: 2

Context: ...      norm_before_gate=False,                     return_final_states=False,                     **dt_limit_kwargs,    ...

[View in documentation](modular_bamba.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lk to me?"         >>> inputs = tokenizer(prompt, return_tensors="pt")          >>> # Generate         >>> generat...

[View in documentation](modular_bamba.py_docs.md)

### `rms_norm_eps`

Occurrences: 2

Context: ...oj_bias          self.layer_norm_epsilon = config.rms_norm_eps          self.n_groups = config.mamba_n_groups   ...

[View in documentation](modular_bamba.py_docs.md)

### `rmsnorm_eps`

Occurrences: 1

Context: ...norm_weight=self.norm.weight,                     rmsnorm_eps=self.norm.variance_epsilon,                     o...

[View in documentation](modular_bamba.py_docs.md)

### `rmsnorm_weight`

Occurrences: 1

Context: ...  activation=self.activation,                     rmsnorm_weight=self.norm.weight,                     rmsnorm_eps...

[View in documentation](modular_bamba.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ...p half or full tensor for later concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotar...

[View in documentation](modular_bamba.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = BambaRotaryEmbedding(config=config)          se...

[View in documentation](modular_bamba.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...,     LlamaRMSNorm,     LlamaRotaryEmbedding,     rotate_half, ) from transformers.models.mamba2.modeling_mamba...

[View in documentation](modular_bamba.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modular_bamba.py_docs.md)

### `scan_output`

Occurrences: 8

Context: ...          # 3. SSM transformation                 scan_output, ssm_state = mamba_chunk_scan_combined(          ...

[View in documentation](modular_bamba.py_docs.md)

### `segment_sum`

Occurrences: 3

Context: ... pad_tensor_by_size,     reshape_into_chunks,     segment_sum, )  from ... import initialization as init from ....

[View in documentation](modular_bamba.py_docs.md)

### `selective_state_update`

Occurrences: 6

Context: ..._2_ssm_available():     from mamba_ssm.ops.triton.selective_state_update import selective_state_update     from mamba_ssm....

[View in documentation](modular_bamba.py_docs.md)

### `self_attn`

Occurrences: 3

Context: ...r().__init__(config, layer_idx)          del self.self_attn          num_experts = 1         ffn_layer_class ...

[View in documentation](modular_bamba.py_docs.md)

### `self_attn_weights`

Occurrences: 3

Context: ...              **kwargs,             )             self_attn_weights = None         elif self.layer_type == "attention...

[View in documentation](modular_bamba.py_docs.md)

### `seq_idx`

Occurrences: 13

Context: ...   Maximum sequence length for key state.         seq_idx (`torch.IntTensor):             Index of each pac...

[View in documentation](modular_bamba.py_docs.md)

### `seq_len`

Occurrences: 26

Context: ... can handle both the attention cache (which has a seq_len dimension) and the mamba cache     (which has a c...

[View in documentation](modular_bamba.py_docs.md)

### `sequence_length`

Occurrences: 12

Context: ...: attention mask of size                 `(batch, sequence_length)` where padding elements are indicated by 0.     ...

[View in documentation](modular_bamba.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_bamba.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_bamba.py_docs.md)

### `ssd_combined`

Occurrences: 1

Context: ...ective_state_update     from mamba_ssm.ops.triton.ssd_combined import mamba_chunk_scan_combined, mamba_split_con...

[View in documentation](modular_bamba.py_docs.md)

### `ssm_state`

Occurrences: 6

Context: .... SSM transformation                 scan_output, ssm_state = mamba_chunk_scan_combined(                     ...

[View in documentation](modular_bamba.py_docs.md)

### `ssm_state_size`

Occurrences: 14

Context: ...   conv_kernel_size = config.mamba_d_conv         ssm_state_size = config.mamba_d_state          self.conv_states ...

[View in documentation](modular_bamba.py_docs.md)

### `ssm_states`

Occurrences: 19

Context: ...e` for attention cache and `conv_states`     and `ssm_states` for mamba cache. Each of these lists has `num_la...

[View in documentation](modular_bamba.py_docs.md)

### `ssm_states_reshaped`

Occurrences: 2

Context: ...tes to merge the first two dimensions             ssm_states_reshaped = ssm_states.view(batch_size * self.num_heads, se...

[View in documentation](modular_bamba.py_docs.md)

### `state_decay_out`

Occurrences: 2

Context: ...tion of off-diagonal blocks; C terms)             state_decay_out = torch.exp(A_cumsum)             C_times_states ...

[View in documentation](modular_bamba.py_docs.md)

### `state_decay_out_permuted`

Occurrences: 2

Context: ..., None, :] * states[:, :, None, ...])             state_decay_out_permuted = state_decay_out.permute(0, 2, 3, 1)            ...

[View in documentation](modular_bamba.py_docs.md)

### `state_size`

Occurrences: 9

Context: ...og.float())  # (num_heads) or (intermediate_size, state_size)             dt_limit_kwargs = {} if self.time_st...

[View in documentation](modular_bamba.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...: BambaConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["BambaDecoderLaye...

[View in documentation](modular_bamba.py_docs.md)

### `target_length`

Occurrences: 7

Context: ...  sequence_length = input_tensor.shape[1]         target_length = (             attention_mask.shape[-1]         ...

[View in documentation](modular_bamba.py_docs.md)

### `time_step_limit`

Occurrences: 7

Context: ...g.mamba_chunk_size          # FIXME:         self.time_step_limit = (0.0, float("inf"))         self.time_step_min ...

[View in documentation](modular_bamba.py_docs.md)

### `time_step_max`

Occurrences: 1

Context: ...)         self.time_step_min = 0.001         self.time_step_max = 0.1          self.conv_dim = self.intermediate_...

[View in documentation](modular_bamba.py_docs.md)

### `time_step_min`

Occurrences: 1

Context: ...ime_step_limit = (0.0, float("inf"))         self.time_step_min = 0.001         self.time_step_max = 0.1         ...

[View in documentation](modular_bamba.py_docs.md)

### `torch`

Occurrences: 107

Context: ... typing import Optional, TypedDict, Union  import torch from torch import nn  from transformers.activatio...

[View in documentation](modular_bamba.py_docs.md)

### `torch_forward`

Occurrences: 2

Context: ...utput)         return out      # fmt: off     def torch_forward(         self,         input_states,         cach...

[View in documentation](modular_bamba.py_docs.md)

### `transformer_layers`

Occurrences: 2

Context: ...es = []         self.ssm_states = []         self.transformer_layers = []         for i in range(config.num_hidden_lay...

[View in documentation](modular_bamba.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...t, Union  import torch from torch import nn  from transformers.activations import ACT2FN from transformers.model...

[View in documentation](modular_bamba.py_docs.md)

### `transformers.activations`

Occurrences: 1

Context: ...t, Union  import torch from torch import nn  from transformers.activations import ACT2FN from transformers.models.jamba.mode...

[View in documentation](modular_bamba.py_docs.md)

### `transformers.models.glm.modular_glm.apply_rotary_pos_emb`

Occurrences: 1

Context: ...(LlamaRotaryEmbedding):     pass   # Adapted from transformers.models.glm.modular_glm.apply_rotary_pos_emb def apply_rotary_pos_emb(q, k, cos, sin, position...

[View in documentation](modular_bamba.py_docs.md)

### `transformers.models.jamba.modeling_jamba`

Occurrences: 2

Context: ... from transformers.activations import ACT2FN from transformers.models.jamba.modeling_jamba import HybridMambaAttentionDynamicCache, JambaAtt...

[View in documentation](modular_bamba.py_docs.md)

### `transformers.models.jamba.modeling_jamba.HybridMambaAttentionDynamicCache`

Occurrences: 1

Context: ...int     seq_idx: torch.IntTensor   # Adapted from transformers.models.jamba.modeling_jamba.HybridMambaAttentionDynamicCache for the v2 mixer class HybridMambaAttentionDynami...

[View in documentation](modular_bamba.py_docs.md)

### `transformers.models.llama.modeling_llama`

Occurrences: 1

Context: ...tionDynamicCache, JambaAttentionDecoderLayer from transformers.models.llama.modeling_llama import (     LlamaAttention,     LlamaForCausalLM...

[View in documentation](modular_bamba.py_docs.md)

### `transformers.models.mamba2.modeling_mamba2`

Occurrences: 2

Context: ...    LlamaRotaryEmbedding,     rotate_half, ) from transformers.models.mamba2.modeling_mamba2 import (     MambaRMSNormGated,     apply_mask_to...

[View in documentation](modular_bamba.py_docs.md)

### `transformers.models.mamba2.modeling_mamba2.Mamba2Mixer`

Occurrences: 1

Context: ...ted(MambaRMSNormGated):     pass   # Adapted from transformers.models.mamba2.modeling_mamba2.Mamba2Mixer class BambaMixer(nn.Module):     """     Compute ...

[View in documentation](modular_bamba.py_docs.md)

### `typing`

Occurrences: 1

Context: ...der the License. """PyTorch Bamba model."""  from typing import Optional, TypedDict, Union  import torch f...

[View in documentation](modular_bamba.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modular_bamba.py_docs.md)

### `use_bias`

Occurrences: 3

Context: ...self.act = ACT2FN[config.hidden_act]         self.use_bias = config.mamba_proj_bias          self.layer_norm...

[View in documentation](modular_bamba.py_docs.md)

### `use_cache`

Occurrences: 24

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modular_bamba.py_docs.md)

### `use_conv_bias`

Occurrences: 2

Context: ...)         self.layer_idx = layer_idx         self.use_conv_bias = config.mamba_conv_bias         self.activation ...

[View in documentation](modular_bamba.py_docs.md)

### `use_precomputed_states`

Occurrences: 7

Context: ... between this and Mamba2Mixer:     - The variable use_precomputed_states is slightly different due to the hybrid cache str...

[View in documentation](modular_bamba.py_docs.md)

### `value_cache`

Occurrences: 4

Context: ...as two sets of lists of tensors: `key_cache` and `value_cache` for attention cache and `conv_states`     and `s...

[View in documentation](modular_bamba.py_docs.md)

### `variance_epsilon`

Occurrences: 1

Context: ...weight,                     rmsnorm_eps=self.norm.variance_epsilon,                     outproj_weight=self.out_proj...

[View in documentation](modular_bamba.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modular_bamba.py_docs.md)

### `warning_once`

Occurrences: 4

Context: ...if not is_fast_path_available:             logger.warning_once(                 "The fast path is not available ...

[View in documentation](modular_bamba.py_docs.md)

### `z_loss`

Occurrences: 2

Context: ...after it's been reduced on dim -1                 z_loss = logits.logsumexp(dim=-1).to(dtype=loss.dtype).p...

[View in documentation](modular_bamba.py_docs.md)

### `z_loss_coefficient`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.z_loss_coefficient = config.z_loss_coefficient          # Initialize...

[View in documentation](modular_bamba.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...    else:                 previous_states = torch.zeros_like(states[:, :1])             states = torch.cat([pr...

[View in documentation](modular_bamba.py_docs.md)

