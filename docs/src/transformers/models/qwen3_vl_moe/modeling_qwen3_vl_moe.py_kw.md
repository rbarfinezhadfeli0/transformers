# Keywords: modeling_qwen3_vl_moe.py

**File**: `src/transformers/models/qwen3_vl_moe/modeling_qwen3_vl_moe.py`
**Keywords extracted**: 442

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, Qwen3VLMoeForConditionalGeneration          >>> ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_rope_utils import R...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Cache`

Occurrences: 12

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...s under the License.  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `DeepStack`

Occurrences: 2

Context: ...3VLMoe, "         "not a pure text-only model, as DeepStack integrates visual features into the early hidden ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `FloatTensor`

Occurrences: 24

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Image`

Occurrences: 2

Context: ...:             raise ValueError(                 f"Image features and image tokens do not match: tokens: {...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...orm = use_postshuffle_norm         self.norm = nn.LayerNorm(self.hidden_size if use_postshuffle_norm else con...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `LongTensor`

Occurrences: 42

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...mbedding(head_dim // 2)          self.blocks = nn.ModuleList([Qwen3VLMoeVisionBlock(config) for _ in range(con...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...orchdynamo_compiling from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_qwen3_vl_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class Qwen3VLMoeCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeConfig`

Occurrences: 4

Context: ...el_inputs from .configuration_qwen3_vl_moe import Qwen3VLMoeConfig, Qwen3VLMoeTextConfig, Qwen3VLMoeVisionConfig   @...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeForConditionalGeneration`

Occurrences: 4

Context: ...0))     return overall_loss * num_experts   class Qwen3VLMoeForConditionalGeneration(Qwen3VLMoePreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeModel`

Occurrences: 3

Context: ...[torch.LongTensor] = None   @auto_docstring class Qwen3VLMoeModel(Qwen3VLMoePreTrainedModel):     base_model_prefix...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class Qwen3VLMoeModelOutputWithPast(ModelOutput):     r"""     past_key_values (`Cach...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoePreTrainedModel`

Occurrences: 6

Context: ...er_scores, router_indices   @auto_docstring class Qwen3VLMoePreTrainedModel(PreTrainedModel):     config: Qwen3VLMoeConfig   ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextAttention`

Occurrences: 3

Context: ...alf(k) * sin)     return q_embed, k_embed   class Qwen3VLMoeTextAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextDecoderLayer`

Occurrences: 6

Context: ...self.up_proj(x))         return down_proj   class Qwen3VLMoeTextDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextExperts`

Occurrences: 3

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Qwen3VLMoeTextExperts(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Qwen3VLMoeTextMLP(nn.Module):     def __init__(self, config, interm...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextModel`

Occurrences: 3

Context: ...ures into the early hidden states."     ) ) class Qwen3VLMoeTextModel(Qwen3VLMoePreTrainedModel):     config: Qwen3VLMo...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextRMSNorm`

Occurrences: 7

Context: ...g   @use_kernel_forward_from_hub("RMSNorm") class Qwen3VLMoeTextRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextRotaryEmbedding`

Occurrences: 2

Context: ...rn hidden_states, deepstack_feature_lists   class Qwen3VLMoeTextRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextSparseMoeBlock`

Occurrences: 2

Context: ...tes.sum(dim=0)         return next_states   class Qwen3VLMoeTextSparseMoeBlock(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeTextTopKRouter`

Occurrences: 2

Context: ...idden_states         return hidden_states   class Qwen3VLMoeTextTopKRouter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeVisionAttention`

Occurrences: 2

Context: ...orig_k_dtype)     return q_embed, k_embed   class Qwen3VLMoeVisionAttention(nn.Module):     def __init__(self, config: Qwen3V...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeVisionBlock`

Occurrences: 5

Context: ...o_split_modules = ["Qwen3VLMoeTextDecoderLayer", "Qwen3VLMoeVisionBlock"]     _skip_keys_device_placement = ["past_key_va...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeVisionMLP`

Occurrences: 2

Context: ...mal_(module.down_proj, mean=0.0, std=std)   class Qwen3VLMoeVisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeVisionModel`

Occurrences: 3

Context: ...den_states))         return hidden_states   class Qwen3VLMoeVisionModel(Qwen3VLMoePreTrainedModel):     config: Qwen3VLMo...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeVisionPatchEmbed`

Occurrences: 2

Context: ...lf.act_fn(self.linear_fc1(hidden_state)))   class Qwen3VLMoeVisionPatchEmbed(nn.Module):     def __init__(self, config) -> Non...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeVisionPatchMerger`

Occurrences: 3

Context: ...(seq, self.inv_freq)         return freqs   class Qwen3VLMoeVisionPatchMerger(nn.Module):     def __init__(self, config: Qwen3V...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Qwen3VLMoeVisionRotaryEmbedding`

Occurrences: 2

Context: ...f.embed_dim)         return hidden_states   class Qwen3VLMoeVisionRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...t, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling from .....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `__init__`

Occurrences: 36

Context: ...) class Qwen3VLMoeTextRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `_deepstack_process`

Occurrences: 2

Context: ...al_embeds)):                 hidden_states = self._deepstack_process(                     hidden_states,              ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `_expand_dict_for_generation`

Occurrences: 3

Context: ... )             return dict_to_expand          def _expand_dict_for_generation(dict_to_expand):             for key in dict_to_e...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `_expand_dict_for_generation_visual`

Occurrences: 2

Context: ...el_values_videos", "video_grid_thw"]          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = mod...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `_expand_inputs_for_generation`

Occurrences: 1

Context: ...)          return image_nums, video_nums      def _expand_inputs_for_generation(         self,         expand_size: int = 1,     ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `_get_image_nums_and_video_nums`

Occurrences: 2

Context: ...os"] = None          return model_inputs      def _get_image_nums_and_video_nums(         self,         input_ids: Optional[torch....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...extAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `_repeat_interleave_samples`

Occurrences: 5

Context: ...es(1), video_boundary_indices]))              def _repeat_interleave_samples(x, lengths, repeat_times):                 sample...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 2

Context: ...}     # Reference: fix gemma3 grad acc #37208     accepts_loss_kwargs = False     config: Qwen3VLMoeConfig     _no_spli...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `act_fn`

Occurrences: 9

Context: ...self.expert_dim, self.hidden_size)))         self.act_fn = ACT2FN[config.hidden_act]      def forward(    ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ... messages,             tokenize=True,             add_generation_prompt=True,             return_dict=True,             r...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...tion for inference         >>> inputs = processor.apply_chat_template(             messages,             tokenize=True,...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `apply_interleaved_mrope`

Occurrences: 2

Context: ...float()).transpose(2, 3)             freqs = self.apply_interleaved_mrope(freqs, self.mrope_section)             emb = torc...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...ous()      return attn_output, attn_weights   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `apply_rotary_pos_emb_vision`

Occurrences: 2

Context: ...ct_fn(self.linear_fc1(x)))         return x   def apply_rotary_pos_emb_vision(     q: torch.Tensor, k: torch.Tensor, cos: torch...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ....num_attention_heads * self.head_dim, bias=config.attention_bias         )         self.k_proj = nn.Linear(       ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `attention_dropout`

Occurrences: 6

Context: ...  self.scaling = self.head_dim**-0.5         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `attention_interface`

Occurrences: 7

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `attention_mask`

Occurrences: 49

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `attention_mask_tensor`

Occurrences: 12

Context: ...eds          if position_ids is None:             attention_mask_tensor = (                 attention_mask if not isinsta...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...eckpointingLayer):     def __init__(self, config, attn_implementation: str = "sdpa") -> None:         super().__init__(...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `attn_output`

Occurrences: 17

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `attn_outputs`

Occurrences: 2

Context: ..._states, value_states)             ]              attn_outputs = [                 attention_interface(         ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling from ...utils.generic i...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `aux_loss`

Occurrences: 6

Context: ...ope_deltas: Optional[torch.LongTensor] = None     aux_loss: Optional[torch.FloatTensor] = None   @dataclass ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `base_h`

Occurrences: 3

Context: ...          dw = w_idxs - w_idxs_floor              base_h = h_idxs_floor * self.num_grid_per_side          ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `base_h_ceil`

Occurrences: 3

Context: ...h_idxs_floor * self.num_grid_per_side             base_h_ceil = h_idxs_ceil * self.num_grid_per_side           ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...reTrainedModel):     config: Qwen3VLMoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s, generated_ids)         ]         >>> processor.batch_decode(generated_ids_trimmed, skip_special_tokens=True, ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ... Args:             hidden_states (torch.Tensor): (batch_size * token_num, hidden_size)             routing_wei...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `block_cols`

Occurrences: 2

Context: ..., device=device)  # block row indices             block_cols = torch.arange(merged_w, device=device)  # block ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `block_rows`

Occurrences: 2

Context: ...t // merge_size, width // merge_size              block_rows = torch.arange(merged_h, device=device)  # block ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `cache_position`

Occurrences: 31

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `check_model_inputs`

Occurrences: 4

Context: ...ling from ...utils.generic import OutputRecorder, check_model_inputs from .configuration_qwen3_vl_moe import Qwen3VLMo...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `chunked`

Occurrences: 1

Context: ...ddings.         Reorganizes frequency layout from chunked [TTT...HHH...WWW] to         interleaved [THWTHWT...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...(generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "A woman in a plaid shirt sits ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `col_idx`

Occurrences: 4

Context: ...size + intra_row[None, None, :, None]             col_idx = block_cols[None, :, None, None] * merge_size + ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `compute_device`

Occurrences: 4

Context: ...0      if isinstance(gate_logits, tuple):         compute_device = gate_logits[0].device         concatenated_gate...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `concatenated_gate_logits`

Occurrences: 3

Context: ...   compute_device = gate_logits[0].device         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for la...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 1

Context: ...        cu_seq_lens_q=cu_seqlens,                 cu_seq_lens_k=cu_seqlens,                 max_length_q=max_seql...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 1

Context: ...ning else self.attention_dropout,                 cu_seq_lens_q=cu_seqlens,                 cu_seq_lens_k=cu_seql...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `cu_seqlens`

Occurrences: 16

Context: ...elf,         hidden_states: torch.Tensor,         cu_seqlens: torch.Tensor,         rotary_pos_emb: Optional[t...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `cu_seqlens_q`

Occurrences: 2

Context: ...owing factors:             #  - FA2 requires that cu_seqlens_q must have dtype int32             #  - torch.onnx...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `cumulative_frame_counts`

Occurrences: 3

Context: ...   if video_grid_thw is not None:                 cumulative_frame_counts = torch.cumsum(video_grid_thw[:, 0], dim=0)      ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `cumulative_token_video_counts`

Occurrences: 2

Context: ...msum(video_grid_thw[:, 0], dim=0)                 cumulative_token_video_counts = torch.cumsum(video_nums, dim=0)                ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `current_state`

Occurrences: 2

Context: ...where(expert_mask[expert_idx[0]])                 current_state = hidden_states[token_idx]                 gate_u...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...dx]         return freqs_t   @auto_docstring(     custom_intro=(         "Text part of Qwen3VLMoe, "         "no...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...          # decoder layers         for layer_idx, decoder_layer in enumerate(self.layers):             layer_outp...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `decoder_sparse_step`

Occurrences: 1

Context: ...nfig.num_experts > 0 and (layer_idx + 1) % config.decoder_sparse_step == 0         ):             self.mlp = Qwen3VLMoe...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `deepstack_feature`

Occurrences: 2

Context: ...in self.deepstack_visual_indexes:                 deepstack_feature = self.deepstack_merger_list[self.deepstack_visua...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `deepstack_feature_lists`

Occurrences: 3

Context: ...ens = F.pad(cu_seqlens, (1, 0), value=0)          deepstack_feature_lists = []         for layer_num, blk in enumerate(self...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `deepstack_image_embeds`

Occurrences: 5

Context: ...ues.type(self.visual.dtype)         image_embeds, deepstack_image_embeds = self.visual(pixel_values, grid_thw=image_grid_t...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `deepstack_merger_list`

Occurrences: 2

Context: ...es = config.deepstack_visual_indexes         self.deepstack_merger_list = nn.ModuleList(             [                 Qw...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `deepstack_video_embeds`

Occurrences: 3

Context: ...ues_videos is not None:             video_embeds, deepstack_video_embeds = self.get_video_features(pixel_values_videos, vi...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `deepstack_visual_embeds`

Occurrences: 13

Context: ...pos_masks: Optional[torch.Tensor] = None,         deepstack_visual_embeds: Optional[list[torch.Tensor]] = None,         **k...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `deepstack_visual_indexes`

Occurrences: 5

Context: ...e_postshuffle_norm=False,         )          self.deepstack_visual_indexes = config.deepstack_visual_indexes         self.de...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...d("Qwen/Qwen3-VL-30B-A3B-Instruct", dtype="auto", device_map="auto")         >>> processor = AutoProcessor.fro...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...].float()  # shape (3, bs, 1, positions)          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `dict_to_expand`

Occurrences: 18

Context: ...]          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = model_kwargs.get("...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `down_proj`

Occurrences: 8

Context: ...f.hidden_size, 2 * self.expert_dim))         self.down_proj = nn.Parameter(torch.empty((self.num_experts, sel...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `ed_image`

Occurrences: 4

Context: ...ns and remain_images > 0:                         ed_image = input_tokens.index(image_token_id, st)         ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `ed_video`

Occurrences: 4

Context: ...ns and remain_videos > 0:                         ed_video = input_tokens.index(video_token_id, st)         ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...elf.in_channels = config.in_channels         self.embed_dim = config.hidden_size          kernel_size = [self...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `embed_joint`

Occurrences: 4

Context: ..._embeds, deepstack_video_embeds):                 embed_joint = img_embed.new_zeros(visual_pos_masks.sum(), img...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...encoder_decoder:             if model_kwargs.get("encoder_outputs") is None:                 raise ValueError("If `...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `expand_size`

Occurrences: 8

Context: ...pand_inputs_for_generation(         self,         expand_size: int = 1,         is_encoder_decoder: bool = Fals...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `expert_attention_mask`

Occurrences: 3

Context: ...s as 0 with the same shape of expert_mask         expert_attention_mask = (             attention_mask[None, :, :, None, ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `expert_dim`

Occurrences: 3

Context: ...elf.hidden_size = config.hidden_size         self.expert_dim = self.intermediate_size         self.gate_up_pro...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `expert_hit`

Occurrences: 2

Context: ...       # are hit this time around                 expert_hit = torch.greater(expert_mask.sum(dim=(-1, -2)), 0)...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `expert_idx`

Occurrences: 5

Context: ...k.sum(dim=(-1, -2)), 0).nonzero()             for expert_idx in expert_hit[:]:                 with torch.no_g...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `expert_mask`

Occurrences: 9

Context: ...            with torch.no_grad():                 expert_mask = torch.nn.functional.one_hot(router_indices, num...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `fast_pos_embed_interpolate`

Occurrences: 2

Context: ...ngs.flatten(1)         return embeddings      def fast_pos_embed_interpolate(self, grid_thw):         grid_ts, grid_hs, grid_w...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `forward`

Occurrences: 21

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `freq_table`

Occurrences: 3

Context: ...ax_hw = int(grid_thw[:, 1:].max().item())         freq_table = self.rotary_pos_emb(max_hw)  # (max_hw, dim // ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `freqs_t`

Occurrences: 3

Context: ... (bs, seq_len, head_dim // 2)         """         freqs_t = freqs[0]  # just overwrite the first dimension ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `from`

Occurrences: 31

Context: ...#           This file was automatically generated from src/transformers/models/qwen3_vl_moe/modular_qwen...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...   >>> model = Qwen3VLMoeForConditionalGeneration.from_pretrained("Qwen/Qwen3-VL-30B-A3B-Instruct", dtype="auto", d...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...stance(attention_mask, dict) else attention_mask["full_attention"]             )             if attention_mask_ten...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `gate_logits`

Occurrences: 7

Context: ...as,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch.Tensor], None], ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ..._size is None else intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `gate_up`

Occurrences: 4

Context: ..._state = hidden_states[token_idx]                 gate_up = current_state @ self.gate_up_proj[expert_idx]  ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `gate_up_proj`

Occurrences: 4

Context: ....expert_dim = self.intermediate_size         self.gate_up_proj = nn.Parameter(torch.zeros(self.num_experts, self...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `gated_output`

Occurrences: 2

Context: ...te, up = gate_up.chunk(2, dim=-1)                 gated_output = up * self.act_fn(gate)                 out = ga...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...model.device)          >>> # Generate         >>> generated_ids = model.generate(**inputs, max_new_tokens=128)   ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `generated_ids_trimmed`

Occurrences: 2

Context: ...enerate(**inputs, max_new_tokens=128)         >>> generated_ids_trimmed = [             out_ids[len(in_ids) :] for in_ids...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `get_image_features`

Occurrences: 5

Context: ... implementation as for images         return self.get_image_features(pixel_values_videos, video_grid_thw)      def get...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `get_input_embeddings`

Occurrences: 10

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...urn image_embeds, deepstack_image_embeds      def get_placeholder_mask(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `get_rope_index`

Occurrences: 2

Context: ...elf):         return self.language_model      def get_rope_index(         self,         input_ids: Optional[torch....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `get_text_config`

Occurrences: 1

Context: ...      else:             std = getattr(self.config.get_text_config(), "initializer_range", 0.02)         if isinstan...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `get_video_features`

Occurrences: 4

Context: ...turn position_ids, mrope_position_deltas      def get_video_features(         self, pixel_values_videos: torch.FloatTe...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...l_indexes))             ]         )          self.gradient_checkpointing = False      def rot_pos_emb(self, grid_thw: torc...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `grid_hs`

Occurrences: 4

Context: ...bed_interpolate(self, grid_thw):         grid_ts, grid_hs, grid_ws = grid_thw[:, 0], grid_thw[:, 1], grid_t...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `grid_thw`

Occurrences: 19

Context: ..._checkpointing = False      def rot_pos_emb(self, grid_thw: torch.Tensor) -> torch.Tensor:         merge_siz...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `grid_ts`

Occurrences: 3

Context: ...st_pos_embed_interpolate(self, grid_thw):         grid_ts, grid_hs, grid_ws = grid_thw[:, 0], grid_thw[:, 1...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `grid_ws`

Occurrences: 4

Context: ...polate(self, grid_thw):         grid_ts, grid_hs, grid_ws = grid_thw[:, 0], grid_thw[:, 1], grid_thw[:, 2] ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `h_idxs`

Occurrences: 4

Context: ... w in zip(grid_ts, grid_hs, grid_ws):             h_idxs = torch.linspace(0, self.num_grid_per_side - 1, h...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `h_idxs_ceil`

Occurrences: 2

Context: ...          w_idxs_floor = w_idxs.int()             h_idxs_ceil = (h_idxs.int() + 1).clip(max=self.num_grid_per_s...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `h_idxs_floor`

Occurrences: 3

Context: ...ce(0, self.num_grid_per_side - 1, w)              h_idxs_floor = h_idxs.int()             w_idxs_floor = w_idxs....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `h_index`

Occurrences: 2

Context: ...rid_h * llm_grid_w).flatten()                     h_index = torch.arange(llm_grid_h).view(1, -1, 1).expand(...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `head_dim`

Occurrences: 25

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...idden_size)))         self.act_fn = ACT2FN[config.hidden_act]      def forward(         self, hidden_states: t...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...rm_topk_prob = config.norm_topk_prob         self.hidden_dim = config.hidden_size         self.weight = nn.Par...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `hidden_size`

Occurrences: 56

Context: ...MoeTextRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         Qwen3VLMoeTextRMS...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_state):         return self.linear_fc2(self.act_fn(self...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `hidden_states`

Occurrences: 119

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `idx_list`

Occurrences: 3

Context: ...w[:, 2]         device = grid_thw.device          idx_list = [[] for _ in range(4)]         weight_list = [[...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `idx_tensor`

Occurrences: 2

Context: ...ight_list[i].extend(weights[i].tolist())          idx_tensor = torch.tensor(idx_list, dtype=torch.long, device...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `image_embeds`

Occurrences: 9

Context: ...es = pixel_values.type(self.visual.dtype)         image_embeds, deepstack_image_embeds = self.visual(pixel_value...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `image_features`

Occurrences: 5

Context: ...        inputs_embeds: torch.FloatTensor,         image_features: Optional[torch.FloatTensor] = None,         vide...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `image_grid_thw`

Occurrences: 29

Context: ...t_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         video...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `image_index`

Occurrences: 5

Context: ...evice=input_ids.device,             )             image_index, video_index = 0, 0             attention_mask = ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `image_mask`

Occurrences: 15

Context: ...= self.get_input_embeddings()(input_ids)          image_mask = None         video_mask = None          if pixe...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `image_mask_joint`

Occurrences: 2

Context: ...         deepstack_visual_embeds = []             image_mask_joint = image_mask[visual_pos_masks]             video_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `image_nums`

Occurrences: 10

Context: ...input_ids[attention_mask[i] == 1]                 image_nums, video_nums = 0, 0                 vision_start_i...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The tensors corre...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `image_token_id`

Occurrences: 11

Context: ...f.config.vision_config.spatial_merge_size         image_token_id = self.config.image_token_id         video_token_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `img_embed`

Occurrences: 5

Context: ...nt = video_mask[visual_pos_masks]             for img_embed, vid_embed in zip(deepstack_image_embeds, deepsta...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...ch_size = config.temporal_patch_size         self.in_channels = config.in_channels         self.embed_dim = con...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `in_ids`

Occurrences: 2

Context: ...generated_ids_trimmed = [             out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs.input_ids, ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `index_add_`

Occurrences: 1

Context: ...dx, expert_idx, None]                 next_states.index_add_(0, token_idx, weighted_output.to(hidden_states.dt...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `initialization`

Occurrences: 2

Context: ... import torch.nn.functional as F  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ..._weights(module)         if hasattr(self.config, "initializer_range"):             std = self.config.initializer_rang...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `input_ids`

Occurrences: 59

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...diate_size=config.intermediate_size)         self.input_layernorm = Qwen3VLMoeTextRMSNorm(config.hidden_size, eps=c...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `input_tokens`

Occurrences: 9

Context: ...n_tokens == video_token_id).sum()                 input_tokens = input_ids.tolist()                 llm_pos_ids_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `inputs_embeds`

Occurrences: 62

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `interface`

Occurrences: 1

Context: ...the processor to avoid unpredictable impacts from interface modifications.          Args:             input_i...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `intermediate_size`

Occurrences: 16

Context: ...elf.num_experts = config.num_experts         self.intermediate_size = config.moe_intermediate_size         self.hidde...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `intra_col`

Occurrences: 2

Context: ...ce=device)  # intra-block row offsets             intra_col = torch.arange(merge_size, device=device)  # intr...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `intra_row`

Occurrences: 2

Context: ..., device=device)  # block col indices             intra_row = torch.arange(merge_size, device=device)  # intr...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `inv_freq`

Occurrences: 16

Context: ...s Qwen3VLMoeVisionRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ......].expand(3, position_ids.shape[0], -1)         inv_freq_expanded = self.inv_freq[None, None, :, None].float().expa...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ...n_dropout = config.attention_dropout         self.is_causal = True          self.q_proj = nn.Linear(         ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...      self,         expand_size: int = 1,         is_encoder_decoder: bool = False,         input_ids: Optional[torch....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...s)                 if attention_mask_tensor.dtype.is_floating_point:                     attention_mask_tensor = atte...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, is_torchdynamo_compiling from ...utils.generic import OutputRecorder, chec...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...ion             dtype=grid_thw.dtype if torch.jit.is_tracing() else torch.int32,         )         cu_seqlens ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `k_embed`

Occurrences: 6

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     return q...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `k_norm`

Occurrences: 2

Context: ...# unlike olmo, only on the head dim!         self.k_norm = Qwen3VLMoeTextRMSNorm(             self.head_di...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.k_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...     self.embed_dim = config.hidden_size          kernel_size = [self.temporal_patch_size, self.patch_size, sel...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `key_states`

Occurrences: 16

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `language_model`

Occurrences: 9

Context: ...l._from_config(config.vision_config)         self.language_model = Qwen3VLMoeTextModel._from_config(config.text_co...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `layer_gate`

Occurrences: 2

Context: ...ice         concatenated_gate_logits = torch.cat([layer_gate.to(compute_device) for layer_gate in gate_logits]...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ... def __init__(self, config: Qwen3VLMoeTextConfig, layer_idx: int):         super().__init__()         self.la...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `layer_name`

Occurrences: 1

Context: ...logits": OutputRecorder(Qwen3VLMoeTextTopKRouter, layer_name="mlp.router", index=0),         "hidden_states": ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `layer_num`

Occurrences: 3

Context: ...         deepstack_feature_lists = []         for layer_num, blk in enumerate(self.blocks):             hidde...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...oder_layer in enumerate(self.layers):             layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `layer_type`

Occurrences: 1

Context: ...dx: int):         super().__init__()         self.layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `layer_types`

Occurrences: 2

Context: ...per().__init__()         self.layer_type = config.layer_types[layer_idx] if hasattr(config, "layer_types") else...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `llm_grid_h`

Occurrences: 5

Context: ...    ed = ed_video                     llm_grid_t, llm_grid_h, llm_grid_w = (                         t.item(),...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `llm_grid_t`

Occurrences: 6

Context: ...                ed = ed_video                     llm_grid_t, llm_grid_h, llm_grid_w = (                      ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `llm_grid_w`

Occurrences: 5

Context: ...video                     llm_grid_t, llm_grid_h, llm_grid_w = (                         t.item(),            ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `llm_pos_ids_list`

Occurrences: 9

Context: ...input_tokens = input_ids.tolist()                 llm_pos_ids_list: list = []                 st = 0                ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `llm_positions`

Occurrences: 3

Context: ...w(1, -1).expand(3, -1) + st_idx)                  llm_positions = torch.cat(llm_pos_ids_list, dim=1).reshape(3, -...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...onversion_mapping = {}     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `load_balancing_loss_func`

Occurrences: 2

Context: ...    rope_deltas=self.rope_deltas,         )   def load_balancing_loss_func(     gate_logits: Union[torch.Tensor, tuple[torch...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `local_this`

Occurrences: 2

Context: ...    hidden_states = hidden_states.clone()         local_this = hidden_states[visual_pos_masks, :] + visual_emb...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...ong().cumsum(-1) - 1                 position_ids.masked_fill_(attention_mask == 0, 1)                 position_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(image_mask, image_embeds)          if pixel_value...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `max_hw`

Occurrences: 3

Context: ...    merge_size = self.spatial_merge_size          max_hw = int(grid_thw[:, 1:].max().item())         freq_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `max_length_k`

Occurrences: 1

Context: ...         max_length_q=max_seqlen,                 max_length_k=max_seqlen,                 is_causal=False,     ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `max_length_q`

Occurrences: 1

Context: ...        cu_seq_lens_k=cu_seqlens,                 max_length_q=max_seqlen,                 max_length_k=max_seql...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=128)         >>> generated_ids_trimmed = [       ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `max_position_ids`

Occurrences: 2

Context: ...-1, -1).to(attention_mask.device)                 max_position_ids = position_ids.max(0, keepdim=False)[0].max(-1, k...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `max_seqlen`

Occurrences: 3

Context: ...seqlens for variable length attention             max_seqlen = (cu_seqlens[1:] - cu_seqlens[:-1]).max()       ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `merge_size`

Occurrences: 16

Context: ... grid_thw: torch.Tensor) -> torch.Tensor:         merge_size = self.spatial_merge_size          max_hw = int(g...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `merged_h`

Occurrences: 4

Context: ...um_frames, height, width in grid_thw:             merged_h, merged_w = height // merge_size, width // merge_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `merged_w`

Occurrences: 4

Context: ... height, width in grid_thw:             merged_h, merged_w = height // merge_size, width // merge_size      ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `mlp_only_layers`

Occurrences: 1

Context: ...g, layer_idx)         if (layer_idx not in config.mlp_only_layers) and (             config.num_experts > 0 and (la...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `model_kwargs`

Occurrences: 13

Context: ...ids: Optional[torch.LongTensor] = None,         **model_kwargs,     ) -> tuple[torch.LongTensor, dict[str, Any]]...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `moe_intermediate_size`

Occurrences: 1

Context: ...m_experts         self.intermediate_size = config.moe_intermediate_size         self.hidden_size = config.hidden_size    ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `mrope_position_deltas`

Occurrences: 8

Context: ...en_id = self.config.vision_start_token_id         mrope_position_deltas = []         if input_ids is not None and (image_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `mrope_section`

Occurrences: 6

Context: ...  self.original_inv_freq = inv_freq          self.mrope_section = config.rope_parameters.get("mrope_section", [24...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.video_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...=-1)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `n_video_tokens`

Occurrences: 2

Context: ...{image_features.shape[0]}"             )          n_video_tokens = special_video_mask.sum()         special_video_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...s = torch.diff(torch.cat([-video_boundary_indices.new_ones(1), video_boundary_indices]))              def _r...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ..._embeds):                 embed_joint = img_embed.new_zeros(visual_pos_masks.sum(), img_embed.shape[-1]).to(i...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `next_states`

Occurrences: 12

Context: ...idden_size)         if self.training:             next_states = torch.zeros_like(hidden_states, dtype=hidden_st...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...vice=hidden_states.device)             with torch.no_grad():                 expert_mask = torch.nn.functio...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `norm_topk_prob`

Occurrences: 6

Context: ...perts(config)          # since all the models use norm_topk_prob, we don't need to have a extra check for it      ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...ideos (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The t...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...ask = torch.nn.functional.one_hot(router_indices, num_classes=self.num_experts)                 expert_mask = e...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_experts`

Occurrences: 28

Context: ... config):         super().__init__()         self.num_experts = config.num_experts         self.intermediate_si...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 3

Context: ... = config.num_experts         self.top_k = config.num_experts_per_tok         self.gate = nn.Linear(config.hidden_size,...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_frames`

Occurrences: 3

Context: ...g, device=device)          offset = 0         for num_frames, height, width in grid_thw:             merged_h,...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_grid_per_side`

Occurrences: 7

Context: ...tion_embeddings, config.hidden_size)         self.num_grid_per_side = int(config.num_position_embeddings**0.5)       ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...       self.dim = config.hidden_size         self.num_heads = config.num_heads         self.head_dim = self.d...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Qwen3VLMoeTextRMS...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_images`

Occurrences: 4

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):                 The temporal, ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_images_or_videos`

Occurrences: 1

Context: ....             grid_thw (`torch.Tensor` of shape `(num_images_or_videos, 3)`):                 The temporal, height and w...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_images_sample`

Occurrences: 1

Context: ...e_nums (`torch.LongTensor` of shape `(batch_size, num_images_sample)`)             video_nums (`torch.LongTensor` of ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_key_value_groups`

Occurrences: 4

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 7

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...   The deepstack visual embeddings. The shape is (num_layers, visual_seqlen, embed_dim).             The featu...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_position_embeddings`

Occurrences: 2

Context: ...  )          self.pos_embed = nn.Embedding(config.num_position_embeddings, config.hidden_size)         self.num_grid_per_si...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_tokens`

Occurrences: 4

Context: ...= hidden_states.reshape(-1, self.hidden_size)  # (num_tokens, hidden_size)         if self.training:          ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_videos`

Occurrences: 3

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `num_videos_sample`

Occurrences: 1

Context: ...o_nums (`torch.LongTensor` of shape `(batch_size, num_videos_sample)`)         """         image_token_id = self.conf...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.o_proj = nn.Linear(             config.num_attention_hea...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `one_hot`

Occurrences: 2

Context: ...                expert_mask = torch.nn.functional.one_hot(router_indices, num_classes=self.num_experts)    ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...k is None:                 attention_mask = torch.ones_like(total_input_ids)             position_ids = torch...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `orig_k_dtype`

Occurrences: 2

Context: ...or, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q.float(), k.float()     cos...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `orig_q_dtype`

Occurrences: 2

Context: ...ensor ) -> tuple[torch.Tensor, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq          self.mrope_section = config.r...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `out_hidden_size`

Occurrences: 1

Context: ...f.linear_fc2 = nn.Linear(self.hidden_size, config.out_hidden_size)      def forward(self, x: torch.Tensor) -> torch...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...        >>> generated_ids_trimmed = [             out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `output_router_logits`

Occurrences: 1

Context: ...)          aux_loss = None         if kwargs.get("output_router_logits", False):             aux_loss = load_balancing_l...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `overall_loss`

Occurrences: 2

Context: ...r_per_expert_attention_mask, dim=0         )      overall_loss = torch.sum(tokens_per_expert * router_prob_per_e...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `past_key_values`

Occurrences: 39

Context: ...  attention_mask: Optional[torch.Tensor],         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...erge_size * self.spatial_merge_size          self.patch_embed = Qwen3VLMoeVisionPatchEmbed(             config=...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `patch_pos_embeds`

Occurrences: 6

Context: ...r).to(device) * weight_tensor[:, :, None]         patch_pos_embeds = pos_embeds[0] + pos_embeds[1] + pos_embeds[2] +...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `patch_pos_embeds_permute`

Occurrences: 3

Context: ... * w for h, w in zip(grid_hs, grid_ws)])          patch_pos_embeds_permute = []         merge_size = self.config.spatial_mer...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ... -> None:         super().__init__()         self.patch_size = config.patch_size         self.temporal_patch_s...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ...video_grid_thw)      def get_image_features(self, pixel_values: torch.FloatTensor, image_grid_thw: Optional[torc...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `pixel_values_videos`

Occurrences: 18

Context: ...deltas      def get_video_features(         self, pixel_values_videos: torch.FloatTensor, video_grid_thw: Optional[torc...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `pos_embed`

Occurrences: 9

Context: ...           config=config,         )          self.pos_embed = nn.Embedding(config.num_position_embeddings, co...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `pos_embeds`

Occurrences: 7

Context: ...lf.pos_embed.weight.dtype, device=device)         pos_embeds = self.pos_embed(idx_tensor).to(device) * weight_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `pos_ids`

Occurrences: 3

Context: ...torch.prod(grid_thw, dim=1).sum().item())         pos_ids = torch.empty((total_tokens, 2), dtype=torch.long...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `position_embeddings`

Occurrences: 16

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `position_ids`

Occurrences: 65

Context: ...eights   def apply_rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Pos...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...).expand(3, position_ids.shape[1], -1, 1)         position_ids_expanded = position_ids[:, :, None, :].float()  # shape (3...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Qwen3VLMoeTextRMSNorm(config.hidden_size, eps=c...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `prefill_compiled_stage`

Occurrences: 2

Context: ...urrently cannot do asssisted decoding             prefill_compiled_stage = is_torchdynamo_compiling() and (               ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `prefill_noncompiled_stage`

Occurrences: 2

Context: ...s_embeds.shape[1] != 1)             )             prefill_noncompiled_stage = not is_torchdynamo_compiling() and (           ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...pe_deltas=outputs.rope_deltas,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `q_embed`

Occurrences: 6

Context: ...e_dim)     sin = sin.unsqueeze(unsqueeze_dim)     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `q_norm`

Occurrences: 3

Context: ...bias=config.attention_bias         )         self.q_norm = Qwen3VLMoeTextRMSNorm(             self.head_di...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...opout         self.is_causal = True          self.q_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `query_states`

Occurrences: 11

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_norm(self.q_proj(hidden_states).view(hid...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, dim: int, theta: float =...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `remain_images`

Occurrences: 3

Context: ... list = []                 st = 0                 remain_images, remain_videos = image_nums, video_nums          ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `remain_videos`

Occurrences: 3

Context: ...            st = 0                 remain_images, remain_videos = image_nums, video_nums                 for _ in...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `repeat_args`

Occurrences: 2

Context: ...samples = torch.split(x, lengths)                 repeat_args = [repeat_times] + [1] * (x.dim() - 1)           ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `repeat_interleave`

Occurrences: 6

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `repeat_times`

Occurrences: 6

Context: ...       def _repeat_interleave_samples(x, lengths, repeat_times):                 samples = torch.split(x, length...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `requests`

Occurrences: 1

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...          add_generation_prompt=True,             return_dict=True,             return_tensors="pt"         )  ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...t=True,             return_dict=True,             return_tensors="pt"         )         >>> inputs = inputs.to(mod...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `rms_norm_eps`

Occurrences: 5

Context: ...extRMSNorm(             self.head_dim, eps=config.rms_norm_eps         )  # unlike olmo, only on the head dim!  ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `rope_deltas`

Occurrences: 16

Context: ...lues` input) to speed up sequential decoding.     rope_deltas (`torch.LongTensor` of shape `(batch_size, )`, *o...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `rope_parameters`

Occurrences: 3

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `rot_pos_emb`

Occurrences: 2

Context: ...     self.gradient_checkpointing = False      def rot_pos_emb(self, grid_thw: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Qwen3VLMoeTextRotaryEmbedding(config=config)   ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `rotary_pos_emb`

Occurrences: 11

Context: ...Tensor,         cu_seqlens: torch.Tensor,         rotary_pos_emb: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `rotate_half`

Occurrences: 5

Context: ..., router_indices)         return routed_out   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `routed_out`

Occurrences: 2

Context: ...reshape(batch_size, -1, self.hidden_size)         routed_out = self.experts(hidden_states, router_weights, rou...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `router_aux_loss_coef`

Occurrences: 1

Context: ...:                 loss += self.config.text_config.router_aux_loss_coef * aux_loss.to(                     loss.device   ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `router_indices`

Occurrences: 9

Context: ...tes: torch.Tensor, routing_weights: torch.Tensor, router_indices: torch.Tensor     ) -> torch.Tensor:         """ ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `router_logits`

Occurrences: 12

Context: ...dden_states.reshape(-1, self.hidden_size)         router_logits = self.gate(hidden_states)         routing_weight...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `router_per_expert_attention_mask`

Occurrences: 3

Context: ... with the same shape of tokens_per_expert         router_per_expert_attention_mask = (             attention_mask[None, :, :, None] ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `router_prob_per_expert`

Occurrences: 3

Context: ...e probability of routing to these experts         router_prob_per_expert = torch.mean(routing_weights, dim=0)     else:   ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `router_scores`

Occurrences: 2

Context: ... router_top_value.to(router_logits.dtype)         router_scores = torch.zeros_like(router_logits).scatter_(1, rou...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `router_top_value`

Occurrences: 6

Context: ...router_logits, dtype=torch.float, dim=-1)         router_top_value, router_indices = torch.topk(router_logits, self....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `router_weights`

Occurrences: 2

Context: ...= routing_weights.to(router_logits.dtype)         router_weights = torch.zeros_like(router_logits).scatter_(1, rou...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `routing_weights`

Occurrences: 17

Context: ...rward(         self, hidden_states: torch.Tensor, routing_weights: torch.Tensor, router_indices: torch.Tensor     )...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `row_idx`

Occurrences: 4

Context: ...  # Compute full-resolution positions             row_idx = block_rows[:, None, None, None] * merge_size + ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `second_per_grid_ts`

Occurrences: 1

Context: ...erwritten -- Qwen3VLMoe use timestamps and remove second_per_grid_ts         # Support for expanding tensors without a...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `selected_experts`

Occurrences: 2

Context: ...softmax(concatenated_gate_logits, dim=-1)      _, selected_experts = torch.topk(routing_weights, top_k, dim=-1)     ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...dx: int):         super().__init__()         self.self_attn = Qwen3VLMoeTextAttention(config, layer_idx)     ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `seq_len`

Occurrences: 13

Context: ...and sin[position_ids] have the shape [batch_size, seq_len, head_dim]. Then, if q and             k have the...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...         **kwargs,     ) -> torch.Tensor:         seq_length = hidden_states.shape[0]         query_states, ke...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `seqlen_images`

Occurrences: 1

Context: ...o_grid_thw         # pixel_values.shape[0] is sum(seqlen_images for samples)         # image_grid_thw.shape[0] is...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...>>> processor.batch_decode(generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `spatial_merge_size`

Occurrences: 12

Context: ...  self.hidden_size = config.hidden_size * (config.spatial_merge_size**2)         self.use_postshuffle_norm = use_posts...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `spatial_merge_unit`

Occurrences: 1

Context: ... self.patch_size = config.patch_size         self.spatial_merge_unit = self.spatial_merge_size * self.spatial_merge_si...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `special_image_mask`

Occurrences: 9

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `special_video_mask`

Occurrences: 9

Context: ...age_mask = special_image_mask.all(-1)             special_video_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `split_sizes`

Occurrences: 2

Context: ...al(pixel_values, grid_thw=image_grid_thw)         split_sizes = (image_grid_thw.prod(-1) // self.visual.spatial...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `st_idx`

Occurrences: 5

Context: ...          text_len = ed - st                      st_idx = llm_pos_ids_list[-1].max() + 1 if len(llm_pos_i...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...n3VLMoeConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["Qwen3VLMoeTextDe...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `t_index`

Occurrences: 3

Context: ...1).expand(3, -1) + st_idx)                      # t_index is always 0 because llm_grid_t is always 1 (we us...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         target_dtype = self.proj.weight.dtype         hidden_states = ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `temporal_patch_size`

Occurrences: 4

Context: ... self.patch_size = config.patch_size         self.temporal_patch_size = config.temporal_patch_size         self.in_chan...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `text_config`

Occurrences: 7

Context: ...e_model = Qwen3VLMoeTextModel._from_config(config.text_config)         self.rope_deltas = None  # cache rope_de...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `text_len`

Occurrences: 5

Context: ...e_size,                     )                     text_len = ed - st                      st_idx = llm_pos_i...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `text_position_ids`

Occurrences: 4

Context: ... == 3 and position_ids.shape[0] == 4:             text_position_ids = position_ids[0]             position_ids = posi...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `token_idx`

Occurrences: 4

Context: ...     with torch.no_grad():                     _, token_idx = torch.where(expert_mask[expert_idx[0]])        ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `token_num`

Occurrences: 3

Context: ...      hidden_states (torch.Tensor): (batch_size * token_num, hidden_size)             routing_weights (torch....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `tokens_per_expert`

Occurrences: 4

Context: ...rcentage of tokens routed to each experts         tokens_per_expert = torch.mean(expert_mask.float(), dim=0)         ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `top_k`

Occurrences: 12

Context: ..._indices (torch.Tensor): (batch_size * token_num, top_k)         Returns:             torch.Tensor       ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `torch`

Occurrences: 283

Context: ...s from typing import Any, Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `torch.nn`

Occurrences: 7

Context: ... import Any, Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... i...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `torch.nn.functional`

Occurrences: 6

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F  from ... import initialization as init from...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `total_input_ids`

Occurrences: 5

Context: ... None or video_grid_thw is not None):             total_input_ids = input_ids             if attention_mask is None...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `total_tokens`

Occurrences: 2

Context: ...// 2)         device = freq_table.device          total_tokens = int(torch.prod(grid_thw, dim=1).sum().item())  ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...   This file was automatically generated from src/transformers/models/qwen3_vl_moe/modular_qwen3_vl_moe.py. #   ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...rotary_pos_emb(q, k, cos, sin, position_ids=None, unsqueeze_dim=1):     """Applies Rotary Position Embedding to t...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ... self.intermediate_size, bias=False)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `use_postshuffle_norm`

Occurrences: 7

Context: ...ef __init__(self, config: Qwen3VLMoeVisionConfig, use_postshuffle_norm=False) -> None:         super().__init__()       ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...bias=config.attention_bias         )         self.v_proj = nn.Linear(             config.hidden_size, conf...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `value_states`

Occurrences: 11

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `vid_embed`

Occurrences: 2

Context: ...mask[visual_pos_masks]             for img_embed, vid_embed in zip(deepstack_image_embeds, deepstack_video_em...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `video_boundary_indices`

Occurrences: 4

Context: ...daries in cumulative_frame_counts                 video_boundary_indices = torch.searchsorted(cumulative_frame_counts, cum...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `video_embeds`

Occurrences: 5

Context: ...  if pixel_values_videos is not None:             video_embeds, deepstack_video_embeds = self.get_video_features...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `video_features`

Occurrences: 5

Context: ...ures: Optional[torch.FloatTensor] = None,         video_features: Optional[torch.FloatTensor] = None,     ):      ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `video_grid_thw`

Occurrences: 36

Context: ...d_thw: Optional[torch.LongTensor] = None,         video_grid_thw: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `video_index`

Occurrences: 5

Context: ...ds.device,             )             image_index, video_index = 0, 0             attention_mask = attention_mas...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `video_mask`

Occurrences: 15

Context: ...s()(input_ids)          image_mask = None         video_mask = None          if pixel_values is not None:     ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `video_mask_joint`

Occurrences: 2

Context: ..._joint = image_mask[visual_pos_masks]             video_mask_joint = video_mask[visual_pos_masks]             for im...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `video_nums`

Occurrences: 16

Context: ...tention_mask[i] == 1]                 image_nums, video_nums = 0, 0                 vision_start_indices = tor...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `video_token_id`

Occurrences: 11

Context: ...age_token_id = self.config.image_token_id         video_token_id = self.config.video_token_id         vision_start...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...isual = Qwen3VLMoeVisionModel._from_config(config.vision_config)         self.language_model = Qwen3VLMoeTextMode...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `vision_end`

Occurrences: 2

Context: ...perate videos, like <t1> <vision_start> <frame1> <vision_end> <t2> <vision_start> <frame2> <vision_end>, the v...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `vision_first_mask`

Occurrences: 3

Context: ...video_mask = input_ids == video_token_id          vision_first_mask = torch.roll(vision_start_mask, shifts=1, dims=1)...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `vision_start`

Occurrences: 4

Context: ... we use timestamps to seperate videos, like <t1> <vision_start> <frame1> <vision_end> <t2> <vision_start> <frame...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `vision_start_indices`

Occurrences: 2

Context: ...    image_nums, video_nums = 0, 0                 vision_start_indices = torch.argwhere(input_ids == vision_start_token_...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `vision_start_mask`

Occurrences: 3

Context: ...        if inputs_embeds is not None:             vision_start_mask = (                 inputs_embeds                ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `vision_start_token_id`

Occurrences: 7

Context: ...deo_token_id = self.config.video_token_id         vision_start_token_id = self.config.vision_start_token_id         mrope...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `vision_tokens`

Occurrences: 3

Context: ...vision_start_token_id).squeeze(1)                 vision_tokens = input_ids[vision_start_indices + 1]            ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `visual`

Occurrences: 13

Context: ...t a pure text-only model, as DeepStack integrates visual features into the early hidden states."     ) ) c...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `visual_embeds`

Occurrences: 4

Context: ...es: torch.Tensor, visual_pos_masks: torch.Tensor, visual_embeds: torch.Tensor     ):         visual_pos_masks = v...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `visual_keys`

Occurrences: 2

Context: ...          return input_ids, model_kwargs          visual_keys = ["pixel_values", "image_grid_thw", "pixel_value...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `visual_pos_masks`

Occurrences: 18

Context: ...sor] = None,         # args for deepstack         visual_pos_masks: Optional[torch.Tensor] = None,         deepstack...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `visual_seqlen`

Occurrences: 1

Context: ...tack visual embeddings. The shape is (num_layers, visual_seqlen, embed_dim).             The feature is extracted...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `w_idxs`

Occurrences: 4

Context: ...ace(0, self.num_grid_per_side - 1, h)             w_idxs = torch.linspace(0, self.num_grid_per_side - 1, w...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `w_idxs_ceil`

Occurrences: 3

Context: ....clip(max=self.num_grid_per_side - 1)             w_idxs_ceil = (w_idxs.int() + 1).clip(max=self.num_grid_per_s...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `w_idxs_floor`

Occurrences: 4

Context: ...          h_idxs_floor = h_idxs.int()             w_idxs_floor = w_idxs.int()             h_idxs_ceil = (h_idxs....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `w_index`

Occurrences: 2

Context: ..._t, -1, llm_grid_w).flatten()                     w_index = torch.arange(llm_grid_w).view(1, 1, -1).expand(...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `weight_list`

Occurrences: 3

Context: ...        idx_list = [[] for _ in range(4)]         weight_list = [[] for _ in range(4)]          for t, h, w in ...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `weight_tensor`

Occurrences: 2

Context: ...dx_list, dtype=torch.long, device=device)         weight_tensor = torch.tensor(weight_list, dtype=self.pos_embed....

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `weighted_output`

Occurrences: 2

Context: ...tput @ self.down_proj[expert_idx]                 weighted_output = out[0] * routing_weights[token_idx, expert_idx,...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

### `zeros_like`

Occurrences: 3

Context: ...if self.training:             next_states = torch.zeros_like(hidden_states, dtype=hidden_states.dtype, device=...

[View in documentation](modeling_qwen3_vl_moe.py_docs.md)

