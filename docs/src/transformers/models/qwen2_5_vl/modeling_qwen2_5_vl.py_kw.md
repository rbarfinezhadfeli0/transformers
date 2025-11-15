# Keywords: modeling_qwen2_5_vl.py

**File**: `src/transformers/models/qwen2_5_vl/modeling_qwen2_5_vl.py`
**Keywords extracted**: 356

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...ch.nn.functional as F  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...ROPE_INIT_FUNCTIONS from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, Qwen2_5_VLForConditionalGeneration          >>> ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_rope_utils import R...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Cache`

Occurrences: 13

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...s under the License.  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 4

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `FloatTensor`

Occurrences: 30

Context: ...e.     """      last_hidden_state: Optional[torch.FloatTensor] = None     past_key_values: Optional[Cache] = No...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `LongTensor`

Occurrences: 52

Context: ...d up sequential decoding.     rope_deltas (`torch.LongTensor` of shape `(batch_size, )`, *optional*):         ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...mbedding(head_dim // 2)          self.blocks = nn.ModuleList([Qwen2_5_VLVisionBlock(config) for _ in range(con...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2MLP`

Occurrences: 2

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class Qwen2MLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2RMSNorm`

Occurrences: 7

Context: ...tuple, logging from ..qwen2.modeling_qwen2 import Qwen2RMSNorm from .configuration_qwen2_5_vl import Qwen2_5_VLC...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLAttention`

Occurrences: 2

Context: ...alf(k) * sin)     return q_embed, k_embed   class Qwen2_5_VLAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class Qwen2_5_VLCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLConfig`

Occurrences: 5

Context: ...wen2RMSNorm from .configuration_qwen2_5_vl import Qwen2_5_VLConfig, Qwen2_5_VLTextConfig, Qwen2_5_VLVisionConfig   l...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLDecoderLayer`

Occurrences: 4

Context: ...nt_checkpointing = True     _no_split_modules = ["Qwen2_5_VLDecoderLayer", "Qwen2_5_VLVisionBlock"]     _skip_keys_device_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLForConditionalGeneration`

Occurrences: 4

Context: ...deltas: Optional[torch.LongTensor] = None   class Qwen2_5_VLForConditionalGeneration(Qwen2_5_VLPreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLMLP`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class Qwen2_5_VLMLP(nn.Module):     def __init__(self, config, bias: ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLModel`

Occurrences: 3

Context: ...all_self_attns,         )   @auto_docstring class Qwen2_5_VLModel(Qwen2_5_VLPreTrainedModel):     base_model_prefix...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class Qwen2_5_VLModelOutputWithPast(ModelOutput):     r"""     past_key_values (`Cach...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLPatchMerger`

Occurrences: 2

Context: ...(seq, self.inv_freq)         return freqs   class Qwen2_5_VLPatchMerger(nn.Module):     def __init__(self, dim: int, cont...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLPreTrainedModel`

Occurrences: 6

Context: ...     return hidden_states   @auto_docstring class Qwen2_5_VLPreTrainedModel(PreTrainedModel):     config: Qwen2_5_VLConfig   ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLRotaryEmbedding`

Occurrences: 2

Context: ...deltas: Optional[torch.LongTensor] = None   class Qwen2_5_VLRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLTextModel`

Occurrences: 3

Context: ...)          return outputs   @auto_docstring class Qwen2_5_VLTextModel(Qwen2_5_VLPreTrainedModel):     config: Qwen2_5_V...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLVisionAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class Qwen2_5_VLVisionAttention(nn.Module):     def __init__(self, config: Qwen2_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLVisionBlock`

Occurrences: 5

Context: ...j(attn_output)         return attn_output   class Qwen2_5_VLVisionBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VisionPatchEmbed`

Occurrences: 2

Context: ...den_state)) * self.up_proj(hidden_state))   class Qwen2_5_VisionPatchEmbed(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VisionRotaryEmbedding`

Occurrences: 2

Context: ...f.embed_dim)         return hidden_states   class Qwen2_5_VisionRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VisionTransformerPretrainedModel`

Occurrences: 2

Context: ...ue     _supports_attention_backend = True   class Qwen2_5_VisionTransformerPretrainedModel(Qwen2_5_VLPreTrainedModel):     config: Qwen2_5_V...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...t, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ....

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...num_heads) != self.hidden_size:             raise ValueError(                 f"hidden_size must be divisible ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...name__)   class Qwen2_5_VLMLP(nn.Module):     def __init__(self, config, bias: bool = False):         super(...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `_expand_dict_for_generation`

Occurrences: 3

Context: ... )             return dict_to_expand          def _expand_dict_for_generation(dict_to_expand):             for key in dict_to_e...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `_expand_dict_for_generation_visual`

Occurrences: 2

Context: ...deo_grid_thw", "second_per_grid_ts"]          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = mod...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `_expand_inputs_for_generation`

Occurrences: 1

Context: ...)          return image_nums, video_nums      def _expand_inputs_for_generation(         self,         expand_size: int = 1,     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `_get_image_nums_and_video_nums`

Occurrences: 2

Context: ...os"] = None          return model_inputs      def _get_image_nums_and_video_nums(         self,         input_ids: Optional[torch....

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `_repeat_interleave_samples`

Occurrences: 6

Context: ...uts_embeds", None)             )              def _repeat_interleave_samples(x, lengths, repeat_times):                 sample...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 2

Context: ...}     # Reference: fix gemma3 grad acc #37208     accepts_loss_kwargs = False     config: Qwen2_5_VLConfig     _no_spli...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ...e_size, self.hidden_size, bias=bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ... messages,             tokenize=True,             add_generation_prompt=True,             return_dict=True,             r...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ..., position_ids)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None          for ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...      }         ]          >>> inputs = processor.apply_chat_template(             messages,             tokenize=True,...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `apply_multimodal_rotary_pos_emb`

Occurrences: 2

Context: ...* self.up_proj(x))         return down_proj   def apply_multimodal_rotary_pos_emb(q, k, cos, sin, mrope_section, unsqueeze_dim=1): ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `apply_rotary_pos_emb_vision`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb_vision(     q: torch.Tensor, k: torch.Tensor, cos: torch...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `as_tensor`

Occurrences: 1

Context: ...ce.                     second_per_grid_t = torch.as_tensor(                         second_per_grid_t, dtype...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `attention_dropout`

Occurrences: 6

Context: ...m**-0.5         self.config = config         self.attention_dropout = 0.0         self.is_causal = False      def for...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ...idden_size // config.num_attention_heads          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `attention_interface`

Occurrences: 7

Context: ...alue_states.transpose(0, 1).unsqueeze(0)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `attention_mask`

Occurrences: 43

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `attention_type`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.attention_type = config.layer_types[layer_idx]      def forward(...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...eckpointingLayer):     def __init__(self, config, attn_implementation: str = "sdpa") -> None:         super().__init__(...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `attn_output`

Occurrences: 17

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `attn_outputs`

Occurrences: 2

Context: ..._states, value_states)             ]              attn_outputs = [                 attention_interface(         ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..qwen2.modeling_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...reTrainedModel):     config: Qwen2_5_VLConfig     base_model_prefix = "model"     input_modalities = ["image", "video...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...nerated_ids)]         >>> output_text = processor.batch_decode(generated_ids_trimmed, skip_special_tokens=True, ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `batch_size`

Occurrences: 26

Context: ...g.     rope_deltas (`torch.LongTensor` of shape `(batch_size, )`, *optional*):         The rope index differen...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...      if past_key_values is not None:             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `cache_position`

Occurrences: 32

Context: ...= False,         use_cache: bool = False,         cache_position: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...l as F  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, logging from ..qwen2.modeling_qwen2 import Qwen2...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `causal_mask_mapping`

Occurrences: 4

Context: ...ared by e.g. `generate`         if not isinstance(causal_mask_mapping := attention_mask, dict):             # Prepare m...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...(generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         >>> print(output_text)         ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `context_dim`

Occurrences: 4

Context: ...rger(nn.Module):     def __init__(self, dim: int, context_dim: int, spatial_merge_size: int = 2) -> None:      ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeli...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `create_sliding_window_causal_mask`

Occurrences: 2

Context: ... from ...masking_utils import create_causal_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 1

Context: ...        cu_seq_lens_q=cu_seqlens,                 cu_seq_lens_k=cu_seqlens,                 max_length_q=max_seql...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 1

Context: ...ning else self.attention_dropout,                 cu_seq_lens_q=cu_seqlens,                 cu_seq_lens_k=cu_seql...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `cu_seqlens`

Occurrences: 16

Context: ...elf,         hidden_states: torch.Tensor,         cu_seqlens: torch.Tensor,         rotary_pos_emb: Optional[t...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `cu_seqlens_now`

Occurrences: 3

Context: ...um in self.fullatt_block_indexes:                 cu_seqlens_now = cu_seqlens             else:                 cu...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `cu_seqlens_q`

Occurrences: 2

Context: ...owing factors:             #  - FA2 requires that cu_seqlens_q must have dtype int32             #  - torch.onnx...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `cu_seqlens_tmp`

Occurrences: 2

Context: ...x.append(index_new + window_index_id)             cu_seqlens_tmp = seqlens.cumsum(0) * self.spatial_merge_unit + c...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `cu_window_seqlens`

Occurrences: 10

Context: ...rid_thw):         window_index: list = []         cu_window_seqlens: list = [0]         window_index_id = 0         v...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...n hidden_states   @dataclass @auto_docstring(     custom_intro="""     Base class for Llava outputs, with hidden...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...cense.  from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `decoder_layer`

Occurrences: 3

Context: ... = () if output_attentions else None          for decoder_layer in self.layers:             if output_hidden_stat...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...].float()  # shape (3, bs, 1, positions)          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `dict_to_expand`

Occurrences: 20

Context: ...]          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = model_kwargs.get("...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `down_proj`

Occurrences: 6

Context: ..., self.intermediate_size, bias=bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `ed_image`

Occurrences: 4

Context: ...ns and remain_images > 0:                         ed_image = input_tokens.index(image_token_id, st)         ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `ed_video`

Occurrences: 4

Context: ...ns and remain_videos > 0:                         ed_video = input_tokens.index(video_token_id, st)         ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `embed_dim`

Occurrences: 7

Context: ...e: int = 2,         in_channels: int = 3,         embed_dim: int = 1152,     ) -> None:         super().__ini...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...encoder_decoder:             if model_kwargs.get("encoder_outputs") is None:                 raise ValueError("If `...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `expand_as`

Occurrences: 3

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `expand_size`

Occurrences: 9

Context: ...pand_inputs_for_generation(         self,         expand_size: int = 1,         is_encoder_decoder: bool = Fals...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `expanded_range`

Occurrences: 2

Context: ...range(llm_grid_t).view(-1, 1)                     expanded_range = range_tensor.expand(-1, llm_grid_h * llm_grid_w...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `forward`

Occurrences: 17

Context: ... self.act_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_state):         return self.down_pro...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `from`

Occurrences: 26

Context: ...#           This file was automatically generated from src/transformers/models/qwen2_5_vl/modular_qwen2_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...   >>> model = Qwen2_5_VLForConditionalGeneration.from_pretrained("Qwen/Qwen2.5-VL-7B-Instruct")         >>> proces...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...         causal_mask_mapping = {                 "full_attention": create_causal_mask(**mask_kwargs),             ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `fullatt_block_indexes`

Occurrences: 3

Context: ... self.patch_size = config.patch_size         self.fullatt_block_indexes = config.fullatt_block_indexes         self.windo...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `gate_proj`

Occurrences: 4

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...pt"         )          >>> # Generate         >>> generated_ids = model.generate(**inputs, max_new_tokens=1024)  ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `generated_ids_trimmed`

Occurrences: 2

Context: ...nerate(**inputs, max_new_tokens=1024)         >>> generated_ids_trimmed = [out_ids[len(in_ids) :] for in_ids, out_ids in ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...split_sizes)         return video_embeds      def get_image_features(self, pixel_values: torch.FloatTensor, image_grid...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `get_input_embeddings`

Occurrences: 10

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...Config, Qwen2_5_VLVisionConfig   logger = logging.get_logger(__name__)   class Qwen2_5_VLMLP(nn.Module):     d...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...split_sizes)         return image_embeds      def get_placeholder_mask(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `get_rope_index`

Occurrences: 4

Context: ...tion ids         #    are prepared by the model (`get_rope_index`) as `[4, bs, seq-len]` tensor. Text-only positio...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `get_video_features`

Occurrences: 4

Context: ...turn position_ids, mrope_position_deltas      def get_video_features(         self, pixel_values_videos: torch.FloatTe...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `get_window_index`

Occurrences: 2

Context: ...flatten(1)         return rotary_pos_emb      def get_window_index(self, grid_thw):         window_index: list = [] ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...config.spatial_merge_size,         )         self.gradient_checkpointing = False      def rot_pos_emb(self, grid_thw):    ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `grid_h`

Occurrences: 2

Context: ...erge_size // self.patch_size          for grid_t, grid_h, grid_w in grid_thw:             llm_grid_h, llm_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `grid_t`

Occurrences: 6

Context: ...patial_merge_size // self.patch_size          for grid_t, grid_h, grid_w in grid_thw:             llm_grid...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `grid_thw`

Occurrences: 17

Context: ..._checkpointing = False      def rot_pos_emb(self, grid_thw):         pos_ids = []         for t, h, w in gri...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `grid_w`

Occurrences: 2

Context: ...e // self.patch_size          for grid_t, grid_h, grid_w in grid_thw:             llm_grid_h, llm_grid_w =...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `h_index`

Occurrences: 2

Context: ...= time_tensor_long.flatten()                      h_index = torch.arange(llm_grid_h).view(1, -1, 1).expand(...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `has_sliding_layers`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.has_sliding_layers = "sliding_attention" in self.config.layer_types ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `head_dim`

Occurrences: 25

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...e, bias=bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_state):         re...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `hidden_size`

Occurrences: 41

Context: ...= False):         super().__init__()         self.hidden_size = config.hidden_size         self.intermediate_si...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `hidden_state`

Occurrences: 3

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_state):         return self.down_proj(self.act_fn(self....

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `hidden_states`

Occurrences: 85

Context: ...e=kernel_size, bias=False)      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         target_dt...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `hpos_ids`

Occurrences: 8

Context: ...= []         for t, h, w in grid_thw:             hpos_ids = torch.arange(h).unsqueeze(1).expand(-1, w)     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `image_embeds`

Occurrences: 9

Context: ...es = pixel_values.type(self.visual.dtype)         image_embeds = self.visual(pixel_values, grid_thw=image_grid_t...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `image_features`

Occurrences: 5

Context: ...        inputs_embeds: torch.FloatTensor,         image_features: Optional[torch.FloatTensor] = None,         vide...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `image_grid_thw`

Occurrences: 32

Context: ...t_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         video...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `image_index`

Occurrences: 5

Context: ...evice=input_ids.device,             )             image_index, video_index = 0, 0             for i, input_ids ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `image_mask`

Occurrences: 5

Context: ...s_embeds.device, inputs_embeds.dtype)             image_mask, _ = self.get_placeholder_mask(                 i...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `image_nums`

Occurrences: 10

Context: ...ds = input_ids[attention_mask[i]]                 image_nums, video_nums = 0, 0                 vision_start_i...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The tensors corre...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `image_token_id`

Occurrences: 11

Context: ...f.config.vision_config.spatial_merge_size         image_token_id = self.config.image_token_id         video_token_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `in_channels`

Occurrences: 7

Context: ...14,         temporal_patch_size: int = 2,         in_channels: int = 3,         embed_dim: int = 1152,     ) ->...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `in_ids`

Occurrences: 2

Context: ...         >>> generated_ids_trimmed = [out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs.input_ids, ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `index_new`

Occurrences: 2

Context: ...dex_padded = index_padded.reshape(-1)             index_new = index_padded[index_padded != -100]             ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `index_padded`

Occurrences: 10

Context: ..._w + pad_w) // vit_merger_window_size             index_padded = F.pad(index, (0, pad_w, 0, pad_h), "constant", ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...          "config": self.config,                 "input_embeds": inputs_embeds,                 "attention_mask"...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `input_ids`

Occurrences: 58

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...         self.mlp = Qwen2MLP(config)         self.input_layernorm = Qwen2RMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...n2_5_VLConfig     base_model_prefix = "model"     input_modalities = ["image", "video", "text"]     supports_gradien...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `input_tokens`

Occurrences: 9

Context: ...n_tokens == video_token_id).sum()                 input_tokens = input_ids.tolist()                 llm_pos_ids_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `inputs_embeds`

Occurrences: 59

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `interface`

Occurrences: 1

Context: ...the processor to avoid unpredictable impacts from interface modifications.          Args:             input_i...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `intermediate_size`

Occurrences: 10

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.intermediate_size         self.gate_proj...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `inv_freq`

Occurrences: 16

Context: ...ass Qwen2_5_VisionRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ... we expand the inv_freq to shape (3, ...)         inv_freq_expanded = self.inv_freq[None, None, :, None].float().expa...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ...        self.attention_dropout = 0.0         self.is_causal = False      def forward(         self,         h...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...      self,         expand_size: int = 1,         is_encoder_decoder: bool = False,         input_ids: Optional[torch....

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `is_tracing`

Occurrences: 3

Context: ...ce,             dtype=grid_thw.dtype if torch.jit.is_tracing() else torch.int32,         )         cu_window_s...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `k_embed`

Occurrences: 6

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     q_embed ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...um_heads * self.head_dim, bias=True)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...nnels         self.embed_dim = embed_dim          kernel_size = [temporal_patch_size, patch_size, patch_size]  ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `key_states`

Occurrences: 18

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `language_model`

Occurrences: 12

Context: ...     _checkpoint_conversion_mapping = {"^model": "language_model"}     # Reference: fix gemma3 grad acc #37208    ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...sequence length and multimodal rope.     """      last_hidden_state: Optional[torch.FloatTensor] = None     past_key_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `layer_idx`

Occurrences: 13

Context: ... def __init__(self, config: Qwen2_5_VLTextConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `layer_num`

Occurrences: 2

Context: ...= F.pad(cu_seqlens, (1, 0), value=0)          for layer_num, blk in enumerate(self.blocks):             if la...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...ll_hidden_states += (hidden_states,)              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `layer_type`

Occurrences: 2

Context: ...d_dim, self.hidden_size, bias=False)         self.layer_type = config.layer_types[layer_idx] if hasattr(config...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `layer_types`

Occurrences: 4

Context: ...ize, bias=False)         self.layer_type = config.layer_types[layer_idx] if hasattr(config, "layer_types") else...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `llm_grid_h`

Occurrences: 11

Context: ...r grid_t, grid_h, grid_w in grid_thw:             llm_grid_h, llm_grid_w = (                 grid_h // self.sp...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `llm_grid_t`

Occurrences: 5

Context: ...                ed = ed_video                     llm_grid_t, llm_grid_h, llm_grid_w = (                      ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `llm_grid_w`

Occurrences: 11

Context: ...id_h, grid_w in grid_thw:             llm_grid_h, llm_grid_w = (                 grid_h // self.spatial_merge_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `llm_pos_ids_list`

Occurrences: 9

Context: ...input_tokens = input_ids.tolist()                 llm_pos_ids_list: list = []                 st = 0                ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `llm_positions`

Occurrences: 4

Context: ...w(1, -1).expand(3, -1) + st_idx)                  llm_positions = torch.cat(llm_pos_ids_list, dim=1).reshape(3, -...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...language_model",     }     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `ln_q`

Occurrences: 2

Context: ...ontext_dim * (spatial_merge_size**2)         self.ln_q = Qwen2RMSNorm(context_dim, eps=1e-6)         sel...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...r_grid_ts: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `mask_kwargs`

Occurrences: 3

Context: ...             # Prepare mask arguments             mask_kwargs = {                 "config": self.config,       ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...ong().cumsum(-1) - 1                 position_ids.masked_fill_(attention_mask == 0, 1)                 position_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(image_mask, image_embeds)          if pixel_value...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask, create_sliding_window_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `max_grid_size`

Occurrences: 2

Context: ...      pos_ids = torch.cat(pos_ids, dim=0)         max_grid_size = grid_thw[:, 1:].max()         rotary_pos_emb_fu...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `max_length_k`

Occurrences: 1

Context: ...         max_length_q=max_seqlen,                 max_length_k=max_seqlen,                 is_causal=False,     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `max_length_q`

Occurrences: 1

Context: ...        cu_seq_lens_k=cu_seqlens,                 max_length_q=max_seqlen,                 max_length_k=max_seql...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=1024)         >>> generated_ids_trimmed = [out_id...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `max_position_ids`

Occurrences: 2

Context: ...-1, -1).to(attention_mask.device)                 max_position_ids = position_ids.max(0, keepdim=False)[0].max(-1, k...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `max_seqlen`

Occurrences: 3

Context: ...seqlens for variable length attention             max_seqlen = (cu_seqlens[1:] - cu_seqlens[:-1]).max()       ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `model_inputs`

Occurrences: 10

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `model_kwargs`

Occurrences: 13

Context: ...ids: Optional[torch.LongTensor] = None,         **model_kwargs,     ) -> tuple[torch.LongTensor, dict[str, Any]]...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...l_mask, create_sliding_window_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS from ...modeling_utils...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ing_rope_utils import ROPE_INIT_FUNCTIONS from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `mrope_position_deltas`

Occurrences: 9

Context: ...e `(3, batch_size, sequence_length)`)             mrope_position_deltas (`torch.Tensor` of shape `(batch_size)`)         ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `mrope_section`

Occurrences: 7

Context: ...f apply_multimodal_rotary_pos_emb(q, k, cos, sin, mrope_section, unsqueeze_dim=1):     """Applies Rotary Position...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.video_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `n_video_tokens`

Occurrences: 2

Context: ...{image_features.shape[0]}"             )          n_video_tokens = special_video_mask.sum()         special_video_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...ideos (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The t...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_heads`

Occurrences: 14

Context: ...       self.dim = config.hidden_size         self.num_heads = config.num_heads         self.head_dim = self.d...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self._attn_implementation = c...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_images`

Occurrences: 5

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):                 The temporal, ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_images_or_videos`

Occurrences: 1

Context: ....             grid_thw (`torch.Tensor` of shape `(num_images_or_videos, 3)`):                 The temporal, height and w...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_images_sample`

Occurrences: 1

Context: ...e_nums (`torch.LongTensor` of shape `(batch_size, num_images_sample)`)             video_nums (`torch.LongTensor` of ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_key_value_groups`

Occurrences: 4

Context: ...kwargs, ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_key_value_heads`

Occurrences: 9

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_videos`

Occurrences: 7

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_videos_sample`

Occurrences: 1

Context: ...o_nums (`torch.LongTensor` of shape `(batch_size, num_videos_sample)`)         """         image_token_id = self.conf...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_windows_h`

Occurrences: 3

Context: ...- llm_grid_w % vit_merger_window_size             num_windows_h = (llm_grid_h + pad_h) // vit_merger_window_size ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `num_windows_w`

Occurrences: 3

Context: ..._h + pad_h) // vit_merger_window_size             num_windows_w = (llm_grid_w + pad_w) // vit_merger_window_size ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...ue_heads * self.head_dim, bias=True)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `orig_k_dtype`

Occurrences: 2

Context: ...or, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q.float(), k.float()     cos...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `orig_q_dtype`

Occurrences: 2

Context: ...ensor ) -> tuple[torch.Tensor, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `out_hidden_size`

Occurrences: 1

Context: ...r = Qwen2_5_VLPatchMerger(             dim=config.out_hidden_size,             context_dim=config.hidden_size,     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...tokens=1024)         >>> generated_ids_trimmed = [out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs....

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `output_attentions`

Occurrences: 29

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: bool = False,         use_cache: bool = False,  ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `output_hidden_states`

Occurrences: 22

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...zip(inputs.input_ids, generated_ids)]         >>> output_text = processor.batch_decode(generated_ids_trimmed, s...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `pad_h`

Occurrences: 3

Context: ...shape(grid_t, llm_grid_h, llm_grid_w)             pad_h = vit_merger_window_size - llm_grid_h % vit_merge...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `pad_w`

Occurrences: 3

Context: ...- llm_grid_h % vit_merger_window_size             pad_w = vit_merger_window_size - llm_grid_w % vit_merge...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `past_key_values`

Occurrences: 41

Context: ...LVisionBlock"]     _skip_keys_device_placement = "past_key_values"     _supports_flash_attn = True     _supports_sd...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...erge_size * self.spatial_merge_size          self.patch_embed = Qwen2_5_VisionPatchEmbed(             patch_siz...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `patch_size`

Occurrences: 12

Context: ....Module):     def __init__(         self,         patch_size: int = 14,         temporal_patch_size: int = 2, ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ...rn video_embeds      def get_image_features(self, pixel_values: torch.FloatTensor, image_grid_thw: Optional[torc...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `pixel_values_videos`

Occurrences: 20

Context: ...deltas      def get_video_features(         self, pixel_values_videos: torch.FloatTensor, video_grid_thw: Optional[torc...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `pos_ids`

Occurrences: 5

Context: ...lse      def rot_pos_emb(self, grid_thw):         pos_ids = []         for t, h, w in grid_thw:            ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `position_embeddings`

Occurrences: 17

Context: ...y_pos_emb: Optional[torch.Tensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `position_ids`

Occurrences: 87

Context: ...actor      # Ignore copy     def forward(self, x, position_ids):         # In contrast to other models, Qwen2_5_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...).expand(3, position_ids.shape[1], -1, 1)         position_ids_expanded = position_ids[:, :, None, :].float()  # shape (3...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Qwen2RMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `prepare_input_for_generation`

Occurrences: 1

Context: ...cause incorrect mask construction, do not change `prepare_input_for_generation`         if position_ids.ndim == 3 and position_i...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...pe_deltas=outputs.rope_deltas,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `q_embed`

Occurrences: 6

Context: ...queeze(-2).float(), sin.unsqueeze(-2).float()     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `q_len`

Occurrences: 5

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...`: {self.num_heads})."             )         self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `query_states`

Occurrences: 13

Context: ...      seq_length = hidden_states.shape[0]         query_states, key_states, value_states = (             self.qk...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `range_tensor`

Occurrences: 4

Context: ... -1).expand(3, -1) + st_idx)                      range_tensor = torch.arange(llm_grid_t).view(-1, 1)           ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, dim: int, theta: float =...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `remain_images`

Occurrences: 3

Context: ... list = []                 st = 0                 remain_images, remain_videos = image_nums, video_nums          ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `remain_videos`

Occurrences: 3

Context: ...            st = 0                 remain_images, remain_videos = image_nums, video_nums                 for _ in...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `repeat_args`

Occurrences: 2

Context: ...samples = torch.split(x, lengths)                 repeat_args = [repeat_times] + [1] * (x.dim() - 1)           ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `repeat_interleave`

Occurrences: 6

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...o(orig_k_dtype)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `repeat_times`

Occurrences: 7

Context: ...       def _repeat_interleave_samples(x, lengths, repeat_times):                 samples = torch.split(x, length...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `return_dict`

Occurrences: 13

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...t=True,             return_dict=True,             return_tensors="pt"         )          >>> # Generate         >>...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `reverse_indices`

Occurrences: 2

Context: ...idden_states = self.merger(hidden_states)         reverse_indices = torch.argsort(window_index)         hidden_stat...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `rms_norm_eps`

Occurrences: 3

Context: ...orm = Qwen2RMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Qwen2RMS...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `rope_deltas`

Occurrences: 25

Context: ...lues` input) to speed up sequential decoding.     rope_deltas (`torch.LongTensor` of shape `(batch_size, )`, *o...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         dim = getattr(config, "head_dim", None)...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `rot_pos_emb`

Occurrences: 2

Context: ...     self.gradient_checkpointing = False      def rot_pos_emb(self, grid_thw):         pos_ids = []         for...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...ttention" in self.config.layer_types         self.rotary_emb = Qwen2_5_VLRotaryEmbedding(config=config)       ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `rotary_pos_emb`

Occurrences: 17

Context: ...Tensor,         cu_seqlens: torch.Tensor,         rotary_pos_emb: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `rotary_pos_emb_full`

Occurrences: 2

Context: ...    max_grid_size = grid_thw[:, 1:].max()         rotary_pos_emb_full = self.rotary_pos_emb(max_grid_size)         rota...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `rotate_half`

Occurrences: 5

Context: ...iew(-1, self.hidden_size))         return x   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `second_per_grid_t`

Occurrences: 7

Context: ...                        )                         second_per_grid_t = 0                         image_index += 1     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `second_per_grid_ts`

Occurrences: 19

Context: ...d_thw: Optional[torch.LongTensor] = None,         second_per_grid_ts: Optional[torch.Tensor] = None,         attention...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...s may be encountered."             )         self.self_attn = Qwen2_5_VLAttention(config, layer_idx)         ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `seq_len`

Occurrences: 13

Context: ...         hidden_states (`torch.Tensor` of shape `(seq_len, hidden_size)`):                 The final hidden...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...         **kwargs,     ) -> torch.Tensor:         seq_length = hidden_states.shape[0]         query_states, ke...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `seqlen_images`

Occurrences: 1

Context: ...per_grid_t         # pixel_values.shape[0] is sum(seqlen_images for samples)         # image_grid_thw.shape[0] is...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...: attention mask of size                 `(batch, sequence_length)` where padding elements are indicated by 0.     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...t = processor.batch_decode(generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `sliding_attention`

Occurrences: 3

Context: ...ow = config.sliding_window if self.layer_type == "sliding_attention" else None      def forward(         self,       ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `sliding_window`

Occurrences: 4

Context: ...ttr(config, "layer_types") else None         self.sliding_window = config.sliding_window if self.layer_type == "sl...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `spatial_merge_size`

Occurrences: 25

Context: ...   def __init__(self, dim: int, context_dim: int, spatial_merge_size: int = 2) -> None:         super().__init__()    ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `spatial_merge_unit`

Occurrences: 6

Context: ...elf.window_size = config.window_size         self.spatial_merge_unit = self.spatial_merge_size * self.spatial_merge_si...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `special_image_mask`

Occurrences: 9

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `special_video_mask`

Occurrences: 9

Context: ...age_mask = special_image_mask.all(-1)             special_video_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `split_sizes`

Occurrences: 4

Context: ...l_values_videos, grid_thw=video_grid_thw)         split_sizes = (video_grid_thw.prod(-1) // self.visual.spatial...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `st_idx`

Occurrences: 5

Context: ...          text_len = ed - st                      st_idx = llm_pos_ids_list[-1].max() + 1 if len(llm_pos_i...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...input_modalities = ["image", "video", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["Qwen2_5_VLDecode...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `t_index`

Occurrences: 2

Context: ...sor_long = time_tensor.long()                     t_index = time_tensor_long.flatten()                     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         target_dtype = self.proj.weight.dtype         hidden_states = ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `temporal_patch_size`

Occurrences: 9

Context: ...      self,         patch_size: int = 14,         temporal_patch_size: int = 2,         in_channels: int = 3,         e...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...e_model = Qwen2_5_VLTextModel._from_config(config.text_config)         self.rope_deltas = None  # cache rope_de...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `text_len`

Occurrences: 5

Context: ...e_size,                     )                     text_len = ed - st                      st_idx = llm_pos_i...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `text_position_ids`

Occurrences: 4

Context: ... == 3 and position_ids.shape[0] == 4:             text_position_ids = position_ids[0]             position_ids = posi...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `text_positions`

Occurrences: 2

Context: ...sion" positions into [4, bs, seq-len]             text_positions = model_inputs["position_ids"][None, ...]        ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `time_tensor`

Occurrences: 2

Context: ...device                     )                      time_tensor = expanded_range * second_per_grid_t * self.confi...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `time_tensor_long`

Occurrences: 2

Context: ...ion_config.tokens_per_second                      time_tensor_long = time_tensor.long()                     t_index ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...         return output if return_dict else output.to_tuple()   @dataclass @auto_docstring(     custom_intro=...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `tokens_per_second`

Occurrences: 3

Context: ...e frame is processed each second.                 tokens_per_second: This is a crucial parameter. It dictates how man...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `torch`

Occurrences: 241

Context: ...s from typing import Any, Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ... import Any, Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F  from ...ac...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F  from ...activations import ACT2FN from ...c...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `total_input_ids`

Occurrences: 3

Context: ... None or video_grid_thw is not None):             total_input_ids = input_ids             if attention_mask is not ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...   This file was automatically generated from src/transformers/models/qwen2_5_vl/modular_qwen2_5_vl.py. #       ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `unique_consecutive`

Occurrences: 1

Context: ...nt32,         )         cu_window_seqlens = torch.unique_consecutive(cu_window_seqlens)          seq_len, _ = hidden_s...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...dal_rotary_pos_emb(q, k, cos, sin, mrope_section, unsqueeze_dim=1):     """Applies Rotary Position Embedding with...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `up_proj`

Occurrences: 4

Context: ..., self.intermediate_size, bias=bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `use_cache`

Occurrences: 30

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if (input_ids is None) ^ (inputs_embeds ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `use_sliding_window`

Occurrences: 1

Context: ...dden_size = config.hidden_size          if config.use_sliding_window and config._attn_implementation != "flash_attenti...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ue_heads * self.head_dim, bias=True)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `value_states`

Occurrences: 13

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `video_embeds`

Occurrences: 9

Context: ...xel_values_videos.type(self.visual.dtype)         video_embeds = self.visual(pixel_values_videos, grid_thw=video...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `video_features`

Occurrences: 5

Context: ...ures: Optional[torch.FloatTensor] = None,         video_features: Optional[torch.FloatTensor] = None,     ):      ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `video_grid_thw`

Occurrences: 31

Context: ...d_thw: Optional[torch.LongTensor] = None,         video_grid_thw: Optional[torch.LongTensor] = None,         secon...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `video_index`

Occurrences: 6

Context: ...ds.device,             )             image_index, video_index = 0, 0             for i, input_ids in enumerate(...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `video_mask`

Occurrences: 5

Context: ...mbeds.device, inputs_embeds.dtype)             _, video_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `video_nums`

Occurrences: 11

Context: ...ds[attention_mask[i]]                 image_nums, video_nums = 0, 0                 vision_start_indices = tor...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `video_token_id`

Occurrences: 11

Context: ...age_token_id = self.config.image_token_id         video_token_id = self.config.video_token_id         vision_start...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `vision_config`

Occurrences: 3

Context: ...ionTransformerPretrainedModel._from_config(config.vision_config)         self.language_model = Qwen2_5_VLTextMode...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `vision_first_mask`

Occurrences: 3

Context: ...video_mask = input_ids == video_token_id          vision_first_mask = torch.roll(vision_start_mask, shifts=1, dims=1)...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `vision_positions`

Occurrences: 3

Context: ...r self.model.rope_deltas is None:                 vision_positions, rope_deltas = self.model.get_rope_index(        ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `vision_start_indices`

Occurrences: 2

Context: ...    image_nums, video_nums = 0, 0                 vision_start_indices = torch.argwhere(input_ids == vision_start_token_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `vision_start_mask`

Occurrences: 3

Context: ...        if inputs_embeds is not None:             vision_start_mask = (                 inputs_embeds                ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `vision_start_token_id`

Occurrences: 7

Context: ...deo_token_id = self.config.video_token_id         vision_start_token_id = self.config.vision_start_token_id         mrope...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `vision_tokens`

Occurrences: 3

Context: ...vision_start_token_id).squeeze(1)                 vision_tokens = input_ids[vision_start_indices + 1]            ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `visual`

Occurrences: 13

Context: ...s 3D positions         # where each dim indicates visual spatial positions for temporal/height/width grids...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `visual_keys`

Occurrences: 2

Context: ...          return input_ids, model_kwargs          visual_keys = ["pixel_values", "image_grid_thw", "pixel_value...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `vit_merger_window_size`

Occurrences: 11

Context: ...s: list = [0]         window_index_id = 0         vit_merger_window_size = self.window_size // self.spatial_merge_size // ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `w_index`

Occurrences: 2

Context: ..._t, -1, llm_grid_w).flatten()                     w_index = torch.arange(llm_grid_w).view(1, 1, -1).expand(...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...         if layer_idx is None:             logger.warning_once(                 f"Instantiating {self.__class__....

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `window_index`

Occurrences: 9

Context: ...    def get_window_index(self, grid_thw):         window_index: list = []         cu_window_seqlens: list = [0] ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `window_index_id`

Occurrences: 3

Context: ... []         cu_window_seqlens: list = [0]         window_index_id = 0         vit_merger_window_size = self.window_...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `window_size`

Occurrences: 3

Context: ...dexes = config.fullatt_block_indexes         self.window_size = config.window_size         self.spatial_merge_u...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

### `wpos_ids`

Occurrences: 8

Context: ...       hpos_ids = hpos_ids.flatten()              wpos_ids = torch.arange(w).unsqueeze(0).expand(h, -1)     ...

[View in documentation](modeling_qwen2_5_vl.py_docs.md)

