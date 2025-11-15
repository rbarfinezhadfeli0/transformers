# Keywords: modeling_glm4v.py

**File**: `src/transformers/models/glm4v/modeling_glm4v.py`
**Keywords extracted**: 373

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...h.nn import LayerNorm  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modeling_glm4v.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_glm4v.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...ort requests         >>> from transformers import AutoProcessor, Glm4vForConditionalGeneration          >>> model...

[View in documentation](modeling_glm4v.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_rope_utils import R...

[View in documentation](modeling_glm4v.py_docs.md)

### `Cache`

Occurrences: 12

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_glm4v.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...nse. import itertools from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_glm4v.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_glm4v.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_glm4v.py_docs.md)

### `FloatTensor`

Occurrences: 28

Context: ..._act]      def forward(self, hidden_states: torch.FloatTensor) -> torch.FloatTensor:         up_states = self.g...

[View in documentation](modeling_glm4v.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...integrations import use_kernel_forward_fr...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4VisionMlp`

Occurrences: 2

Context: ...ght.shape)}, eps={self.variance_epsilon}"   class Glm4VisionMlp(nn.Module):     def __init__(self, config, bias: ...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vCausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class Glm4vCausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vConfig`

Occurrences: 3

Context: ...eck_model_inputs from .configuration_glm4v import Glm4vConfig, Glm4vTextConfig, Glm4vVisionConfig   @use_kernel...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vForConditionalGeneration`

Occurrences: 4

Context: ...deltas: Optional[torch.LongTensor] = None   class Glm4vForConditionalGeneration(Glm4vPreTrainedModel, GenerationMixin):     _chec...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vModel`

Occurrences: 3

Context: ...ast_key_values,         )   @auto_docstring class Glm4vModel(Glm4vPreTrainedModel):     base_model_prefix = ""...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class Glm4vModelOutputWithPast(ModelOutput):     r"""     past_key_values (`Cach...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vPreTrainedModel`

Occurrences: 6

Context: ...[torch.LongTensor] = None   @auto_docstring class Glm4vPreTrainedModel(PreTrainedModel):     config: Glm4vConfig     bas...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vRMSNorm`

Occurrences: 11

Context: ...g   @use_kernel_forward_from_hub("RMSNorm") class Glm4vRMSNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vTextAttention`

Occurrences: 3

Context: ...ss], dim=-1)      return q_embed, k_embed   class Glm4vTextAttention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vTextDecoderLayer`

Occurrences: 5

Context: ...         return self.down_proj(up_states)   class Glm4vTextDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vTextMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Glm4vTextMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vTextModel`

Occurrences: 3

Context: ...     return hidden_states   @auto_docstring class Glm4vTextModel(Glm4vPreTrainedModel):     config: Glm4vTextConfi...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vTextRotaryEmbedding`

Occurrences: 2

Context: ...den_states))         return hidden_states   class Glm4vTextRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vVisionAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class Glm4vVisionAttention(nn.Module):     def __init__(self, config: Glm4vV...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vVisionBlock`

Occurrences: 5

Context: ...j(attn_output)         return attn_output   class Glm4vVisionBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vVisionEmbeddings`

Occurrences: 2

Context: ...den_state)) * self.up_proj(hidden_state))   class Glm4vVisionEmbeddings(nn.Module):     def __init__(self, config: Glm4vV...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vVisionModel`

Occurrences: 2

Context: ...  "attentions": Glm4vTextAttention,     }   class Glm4vVisionModel(Glm4vPreTrainedModel):     config: Glm4vVisionCon...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vVisionPatchEmbed`

Occurrences: 2

Context: ...den_state)) * self.up_proj(hidden_state))   class Glm4vVisionPatchEmbed(nn.Module):     def __init__(self, config: Glm4vV...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vVisionPatchMerger`

Occurrences: 2

Context: ...(seq, self.inv_freq)         return freqs   class Glm4vVisionPatchMerger(nn.Module):     def __init__(self, dim: int, cont...

[View in documentation](modeling_glm4v.py_docs.md)

### `Glm4vVisionRotaryEmbedding`

Occurrences: 2

Context: ...f.embed_dim)         return hidden_states   class Glm4vVisionRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix lin...

[View in documentation](modeling_glm4v.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_glm4v.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...=utf-8 # Copyright 2025 The ZhipuAI Inc. team and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_glm4v.py_docs.md)

### `Image`

Occurrences: 3

Context: ...:             raise ValueError(                 f"Image features and image tokens do not match: tokens: {...

[View in documentation](modeling_glm4v.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...ort torch.nn.functional as F from torch.nn import LayerNorm  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_glm4v.py_docs.md)

### `LongTensor`

Occurrences: 48

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modeling_glm4v.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ....modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNC...

[View in documentation](modeling_glm4v.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...mbedding(head_dim // 2)          self.blocks = nn.ModuleList([Glm4vVisionBlock(config) for _ in range(config.d...

[View in documentation](modeling_glm4v.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...        Args:             config ([`~transformers.PreTrainedConfig`]):                 The model configuration.     ...

[View in documentation](modeling_glm4v.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_glm4v.py_docs.md)

### `ROPE_INIT_FUNCTIONS`

Occurrences: 2

Context: ...t, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils impor...

[View in documentation](modeling_glm4v.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modeling_glm4v.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo...

[View in documentation](modeling_glm4v.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_glm4v.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_glm4v.py_docs.md)

### `__init__`

Occurrences: 32

Context: ..."RMSNorm") class Glm4vRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_glm4v.py_docs.md)

### `_expand_dict_for_generation`

Occurrences: 3

Context: ... )             return dict_to_expand          def _expand_dict_for_generation(dict_to_expand):             for key in dict_to_e...

[View in documentation](modeling_glm4v.py_docs.md)

### `_expand_dict_for_generation_visual`

Occurrences: 2

Context: ...deo_grid_thw", "second_per_grid_ts"]          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = mod...

[View in documentation](modeling_glm4v.py_docs.md)

### `_expand_inputs_for_generation`

Occurrences: 1

Context: ...       return image_counts, video_counts      def _expand_inputs_for_generation(         self,         expand_size: int = 1,     ...

[View in documentation](modeling_glm4v.py_docs.md)

### `_get_image_nums_and_video_nums`

Occurrences: 2

Context: ...os"] = None          return model_inputs      def _get_image_nums_and_video_nums(         self,         input_ids: Optional[torch....

[View in documentation](modeling_glm4v.py_docs.md)

### `_repeat_interleave_samples`

Occurrences: 6

Context: ...uts_embeds", None)             )              def _repeat_interleave_samples(x, lengths, repeat_times):                 sample...

[View in documentation](modeling_glm4v.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 2

Context: ...}     # Reference: fix gemma3 grad acc #37208     accepts_loss_kwargs = False     config: Glm4vConfig     _no_split_mod...

[View in documentation](modeling_glm4v.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ...e_size, self.hidden_size, bias=bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_glm4v.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...ize, config.hidden_size, bias=False)         self.activation_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_glm4v.py_docs.md)

### `adapted_pos_embed`

Occurrences: 3

Context: ...uence case         if total_seq == 0:             adapted_pos_embed = torch.empty(0, hidden_size, device=device, dtyp...

[View in documentation](modeling_glm4v.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...sor.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)         >>> inputs = processor(text=[text],...

[View in documentation](modeling_glm4v.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...              pos_embed_2d, grid, mode="bicubic", align_corners=False, padding_mode="border"             )       ...

[View in documentation](modeling_glm4v.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ..., stream=True).raw)          >>> text = processor.apply_chat_template(messages, tokenize=False, add_generation_prompt=T...

[View in documentation](modeling_glm4v.py_docs.md)

### `apply_multimodal_rotary_pos_emb`

Occurrences: 2

Context: ... torch.stack((-x2, x1), dim=-1).flatten(-2)   def apply_multimodal_rotary_pos_emb(q, k, cos, sin, mrope_section, unsqueeze_dim=1): ...

[View in documentation](modeling_glm4v.py_docs.md)

### `apply_rotary_pos_emb_vision`

Occurrences: 2

Context: ... :]     return torch.cat((-x2, x1), dim=-1)   def apply_rotary_pos_emb_vision(     q: torch.Tensor, k: torch.Tensor, cos: torch...

[View in documentation](modeling_glm4v.py_docs.md)

### `attention_bias`

Occurrences: 1

Context: ....hidden_size, config.hidden_size * 3, bias=config.attention_bias)         self.proj = nn.Linear(config.hidden_size...

[View in documentation](modeling_glm4v.py_docs.md)

### `attention_dropout`

Occurrences: 7

Context: ...m**-0.5         self.config = config         self.attention_dropout = config.attention_dropout         self.is_causal...

[View in documentation](modeling_glm4v.py_docs.md)

### `attention_factor`

Occurrences: 2

Context: ... = int(head_dim * partial_rotary_factor)          attention_factor = 1.0  # Unused in this type of RoPE          # C...

[View in documentation](modeling_glm4v.py_docs.md)

### `attention_interface`

Occurrences: 7

Context: ...alue_states.transpose(0, 1).unsqueeze(0)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_glm4v.py_docs.md)

### `attention_mask`

Occurrences: 40

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_glm4v.py_docs.md)

### `attention_mask_tensor`

Occurrences: 12

Context: ...ds)          if position_ids is None:             attention_mask_tensor = (                 attention_mask if not isinsta...

[View in documentation](modeling_glm4v.py_docs.md)

### `attention_scaling`

Occurrences: 3

Context: ..._FUNCTIONS[self.rope_type]         inv_freq, self.attention_scaling = rope_init_fn(self.config, device)          self...

[View in documentation](modeling_glm4v.py_docs.md)

### `attn_output`

Occurrences: 17

Context: ...weights, p=dropout, training=module.training)     attn_output = torch.matmul(attn_weights, value_states)     at...

[View in documentation](modeling_glm4v.py_docs.md)

### `attn_outputs`

Occurrences: 2

Context: ..._states, value_states)             ]              attn_outputs = [                 attention_interface(         ...

[View in documentation](modeling_glm4v.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...epeat_kv(value, module.num_key_value_groups)      attn_weights = torch.matmul(query, key_states.transpose(2, 3))...

[View in documentation](modeling_glm4v.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling from ...

[View in documentation](modeling_glm4v.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...del(PreTrainedModel):     config: Glm4vConfig     base_model_prefix = "model"     input_modalities = ["image", "video...

[View in documentation](modeling_glm4v.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...s.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_...

[View in documentation](modeling_glm4v.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...    image_shapes (torch.Tensor): Tensor of shape [batch_size, 3] representing the image shapes (t, h, w).     ...

[View in documentation](modeling_glm4v.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...      if past_key_values is not None:             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modeling_glm4v.py_docs.md)

### `cache_position`

Occurrences: 30

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_glm4v.py_docs.md)

### `cache_utils`

Occurrences: 3

Context: ...erNorm  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_glm4v.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ....utils import TransformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling from ...utils.generic i...

[View in documentation](modeling_glm4v.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_glm4v.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...orchdynamo_compiling from ...utils.generic import check_model_inputs from .configuration_glm4v import Glm4vConfig, Glm...

[View in documentation](modeling_glm4v.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...ch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         "The image shows a street scene...

[View in documentation](modeling_glm4v.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...itations under the License. import itertools from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_glm4v.py_docs.md)

### `compute_default_rope_parameters`

Occurrences: 2

Context: ...rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters         if self.rope_type != "default":          ...

[View in documentation](modeling_glm4v.py_docs.md)

### `context_dim`

Occurrences: 5

Context: ...rger(nn.Module):     def __init__(self, dim: int, context_dim: int, hidden_act: str, bias: bool = False) -> Non...

[View in documentation](modeling_glm4v.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...nel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_glm4v.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 1

Context: ...        cu_seq_lens_q=cu_seqlens,                 cu_seq_lens_k=cu_seqlens,                 max_length_q=max_seql...

[View in documentation](modeling_glm4v.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 1

Context: ...ning else self.attention_dropout,                 cu_seq_lens_q=cu_seqlens,                 cu_seq_lens_k=cu_seql...

[View in documentation](modeling_glm4v.py_docs.md)

### `cu_seqlens`

Occurrences: 18

Context: ...elf,         hidden_states: torch.Tensor,         cu_seqlens: torch.Tensor,         rotary_pos_emb: Optional[t...

[View in documentation](modeling_glm4v.py_docs.md)

### `cu_seqlens_q`

Occurrences: 2

Context: ...owing factors:             #  - FA2 requires that cu_seqlens_q must have dtype int32             #  - torch.onnx...

[View in documentation](modeling_glm4v.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...n hidden_states   @dataclass @auto_docstring(     custom_intro="""     Base class for Llava outputs, with hidden...

[View in documentation](modeling_glm4v.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_glm4v.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ertools from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_glm4v.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states, position_ids=position_ids)          for decoder_layer in self.layers:             layer_outputs = decod...

[View in documentation](modeling_glm4v.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...].float()  # shape (3, bs, 1, positions)          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modeling_glm4v.py_docs.md)

### `dict_to_expand`

Occurrences: 20

Context: ...]          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = model_kwargs.get("...

[View in documentation](modeling_glm4v.py_docs.md)

### `down_proj`

Occurrences: 6

Context: ..., self.intermediate_size, bias=bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modeling_glm4v.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: .....modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_glm4v.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...um_key_value_heads * n_rep, slen, head_dim)   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_glm4v.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...elf.in_channels = config.in_channels         self.embed_dim = config.hidden_size          kernel_size = [self...

[View in documentation](modeling_glm4v.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...self.vocab_size = config.vocab_size          self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_glm4v.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...encoder_decoder:             if model_kwargs.get("encoder_outputs") is None:                 raise ValueError("If `...

[View in documentation](modeling_glm4v.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ...= 1                 for modality_type, start_idx, end_idx in input_type_group:                     st_idx =...

[View in documentation](modeling_glm4v.py_docs.md)

### `end_index`

Occurrences: 2

Context: ...    start_index = group[0][0]                     end_index = group[-1][0] + 1                     input_type...

[View in documentation](modeling_glm4v.py_docs.md)

### `expand_as`

Occurrences: 2

Context: ...ial_image_mask = special_image_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)         i...

[View in documentation](modeling_glm4v.py_docs.md)

### `expand_size`

Occurrences: 9

Context: ...pand_inputs_for_generation(         self,         expand_size: int = 1,         is_encoder_decoder: bool = Fals...

[View in documentation](modeling_glm4v.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...f.weight * hidden_states.to(input_dtype)      def extra_repr(self):         return f"{tuple(self.weight.shape)...

[View in documentation](modeling_glm4v.py_docs.md)

### `flattened_video_grid_thw`

Occurrences: 2

Context: ...      temp_frames_hw.append(repeated_row)         flattened_video_grid_thw = torch.cat(temp_frames_hw, dim=0)         video_...

[View in documentation](modeling_glm4v.py_docs.md)

### `forward`

Occurrences: 19

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidde...

[View in documentation](modeling_glm4v.py_docs.md)

### `from`

Occurrences: 27

Context: ...#           This file was automatically generated from src/transformers/models/glm4v/modular_glm4v.py. #...

[View in documentation](modeling_glm4v.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...        >>> model = Glm4vForConditionalGeneration.from_pretrained("THUDM/GLM-4.1V-9B-Thinking")         >>> process...

[View in documentation](modeling_glm4v.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...stance(attention_mask, dict) else attention_mask["full_attention"]             )             if attention_mask_ten...

[View in documentation](modeling_glm4v.py_docs.md)

### `gate_proj`

Occurrences: 4

Context: ...ediate_size = config.out_hidden_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_glm4v.py_docs.md)

### `gate_up_proj`

Occurrences: 2

Context: ...it__()          self.config = config         self.gate_up_proj = nn.Linear(config.hidden_size, 2 * config.interm...

[View in documentation](modeling_glm4v.py_docs.md)

### `generate_ids`

Occurrences: 2

Context: ...ision_infos])          >>> # Generate         >>> generate_ids = model.generate(inputs.input_ids, max_length=30)...

[View in documentation](modeling_glm4v.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...):         self.language_model = decoder      def get_decoder(self):         return self.language_model      de...

[View in documentation](modeling_glm4v.py_docs.md)

### `get_image_features`

Occurrences: 4

Context: ...split_sizes)         return video_embeds      def get_image_features(self, pixel_values: torch.FloatTensor, image_grid...

[View in documentation](modeling_glm4v.py_docs.md)

### `get_input_embeddings`

Occurrences: 10

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.language_model.get_inp...

[View in documentation](modeling_glm4v.py_docs.md)

### `get_placeholder_mask`

Occurrences: 3

Context: ...split_sizes)         return image_embeds      def get_placeholder_mask(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_glm4v.py_docs.md)

### `get_rope_index`

Occurrences: 3

Context: ...tion ids         #    are prepared by the model (`get_rope_index`) as `[4, bs, seq-len]` tensor. Text-only positio...

[View in documentation](modeling_glm4v.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_glm4v.py_docs.md)

### `get_video_features`

Occurrences: 4

Context: ...turn position_ids, mrope_position_deltas      def get_video_features(         self, pixel_values_videos: torch.FloatTe...

[View in documentation](modeling_glm4v.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...dden_size, eps=config.rms_norm_eps)          self.gradient_checkpointing = False         self.post_init()      def rot_pos...

[View in documentation](modeling_glm4v.py_docs.md)

### `grid_sample`

Occurrences: 2

Context: ...     # Normalize coordinates to [-1, 1] range for grid_sample             h_coords = h_coords.to(device=device,...

[View in documentation](modeling_glm4v.py_docs.md)

### `grid_thw`

Occurrences: 14

Context: ...      self.post_init()      def rot_pos_emb(self, grid_thw):         pos_ids = []         for t, h, w in gri...

[View in documentation](modeling_glm4v.py_docs.md)

### `h_coords`

Occurrences: 8

Context: ... forward(self, embeddings, lengths, image_shapes, h_coords, w_coords) -> torch.Tensor:         """         F...

[View in documentation](modeling_glm4v.py_docs.md)

### `h_index`

Occurrences: 4

Context: ...h * llm_grid_w).flatten()                         h_index = torch.arange(llm_grid_h).view(1, -1, 1).expand(...

[View in documentation](modeling_glm4v.py_docs.md)

### `head_dim`

Occurrences: 24

Context: ... go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim...

[View in documentation](modeling_glm4v.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...e, bias=bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_state):         re...

[View in documentation](modeling_glm4v.py_docs.md)

### `hidden_size`

Occurrences: 43

Context: ...s Glm4vRMSNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         Glm4vRMSNorm is e...

[View in documentation](modeling_glm4v.py_docs.md)

### `hidden_state`

Occurrences: 10

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_state):         return self.down_proj(self.act_fn(self....

[View in documentation](modeling_glm4v.py_docs.md)

### `hidden_states`

Occurrences: 98

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype      ...

[View in documentation](modeling_glm4v.py_docs.md)

### `hpos_ids`

Occurrences: 8

Context: ...= []         for t, h, w in grid_thw:             hpos_ids = torch.arange(h).unsqueeze(1).expand(-1, w)     ...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_counts`

Occurrences: 2

Context: ...~inside_video)          # Count per batch         image_counts = standalone_images.sum(dim=1)         video_coun...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_embeds`

Occurrences: 9

Context: ...es = pixel_values.type(self.visual.dtype)         image_embeds = self.visual(pixel_values, grid_thw=image_grid_t...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_features`

Occurrences: 5

Context: ...        inputs_embeds: torch.FloatTensor,         image_features: Optional[torch.FloatTensor] = None,         vide...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_grid_thw`

Occurrences: 30

Context: ...t_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         video...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_index`

Occurrences: 5

Context: ...evice=input_ids.device,             )             image_index, video_index = 0, 0             video_group_index...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             image_mask, _ = self.get_placeholder_mask(input_ids, inputs_...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_nums`

Occurrences: 4

Context: ... in the vocabulary.          Returns:             image_nums (`torch.LongTensor` of shape `(batch_size, num_im...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_shapes`

Occurrences: 7

Context: ...alse)      def forward(self, embeddings, lengths, image_shapes, h_coords, w_coords) -> torch.Tensor:         """...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_size`

Occurrences: 7

Context: ... self.embed_dim = config.hidden_size         self.image_size = config.image_size         self.patch_size = con...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_start_token_id`

Occurrences: 2

Context: ...s()(                     torch.tensor(self.config.image_start_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_token_id`

Occurrences: 7

Context: ...f.config.vision_config.spatial_merge_size         image_token_id = self.config.image_token_id         video_start_...

[View in documentation](modeling_glm4v.py_docs.md)

### `image_type_ids`

Occurrences: 3

Context: ...layernorm(hidden_states)          rotary_pos_emb, image_type_ids = self.rot_pos_emb(grid_thw)         emb = torch....

[View in documentation](modeling_glm4v.py_docs.md)

### `in_channels`

Occurrences: 5

Context: ...ch_size = config.temporal_patch_size         self.in_channels = config.in_channels         self.embed_dim = con...

[View in documentation](modeling_glm4v.py_docs.md)

### `input_dtype`

Occurrences: 2

Context: ...ps      def forward(self, hidden_states):         input_dtype = hidden_states.dtype         hidden_states = hid...

[View in documentation](modeling_glm4v.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...{             "config": self.config,             "input_embeds": inputs_embeds,             "attention_mask": at...

[View in documentation](modeling_glm4v.py_docs.md)

### `input_ids`

Occurrences: 59

Context: ...l_inputs()     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_glm4v.py_docs.md)

### `input_layernorm`

Occurrences: 2

Context: ...     self.mlp = Glm4vTextMLP(config)         self.input_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_glm4v.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...: Glm4vConfig     base_model_prefix = "model"     input_modalities = ["image", "video", "text"]     supports_gradien...

[View in documentation](modeling_glm4v.py_docs.md)

### `input_token_type`

Occurrences: 5

Context: ...nput_tokens = input_ids.tolist()                  input_token_type = []                 video_check_flg = False     ...

[View in documentation](modeling_glm4v.py_docs.md)

### `input_tokens`

Occurrences: 2

Context: ...input_ids[attention_mask[i] == 1]                 input_tokens = input_ids.tolist()                  input_token...

[View in documentation](modeling_glm4v.py_docs.md)

### `input_type_group`

Occurrences: 3

Context: ... input_token_type.append("text")                  input_type_group = []                 for key, group in itertools....

[View in documentation](modeling_glm4v.py_docs.md)

### `inputs_embeds`

Occurrences: 60

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modeling_glm4v.py_docs.md)

### `inside_video`

Occurrences: 2

Context: ..._start.int() - is_video_end.int(), dim=1)         inside_video = video_level > 0  # shape (batch_size, seq_lengt...

[View in documentation](modeling_glm4v.py_docs.md)

### `interface`

Occurrences: 1

Context: ...the processor to avoid unpredictable impacts from interface modifications.          Args:             input_i...

[View in documentation](modeling_glm4v.py_docs.md)

### `intermediate_size`

Occurrences: 7

Context: ...elf.hidden_size = config.hidden_size         self.intermediate_size = config.out_hidden_size         self.gate_proj =...

[View in documentation](modeling_glm4v.py_docs.md)

### `inv_freq`

Occurrences: 16

Context: ... class Glm4vVisionRotaryEmbedding(nn.Module):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modeling_glm4v.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ... we expand the inv_freq to shape (3, ...)         inv_freq_expanded = self.inv_freq[None, None, :, None].float().expa...

[View in documentation](modeling_glm4v.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ...n_dropout = config.attention_dropout         self.is_causal = False      def forward(         self,         h...

[View in documentation](modeling_glm4v.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...      self,         expand_size: int = 1,         is_encoder_decoder: bool = False,         input_ids: Optional[torch....

[View in documentation](modeling_glm4v.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...s)                 if attention_mask_tensor.dtype.is_floating_point:                     attention_mask_tensor = atte...

[View in documentation](modeling_glm4v.py_docs.md)

### `is_image`

Occurrences: 3

Context: ...        if inputs_embeds is not None:             is_image = (                 inputs_embeds                ...

[View in documentation](modeling_glm4v.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 3

Context: ...sformersKwargs, auto_docstring, can_return_tuple, is_torchdynamo_compiling from ...utils.generic import check_model_inputs f...

[View in documentation](modeling_glm4v.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...ion             dtype=grid_thw.dtype if torch.jit.is_tracing() else torch.int32,         )         cu_seqlens ...

[View in documentation](modeling_glm4v.py_docs.md)

### `is_video_end`

Occurrences: 3

Context: ...              )             )[..., 0]             is_video_end = (                 inputs_embeds                ...

[View in documentation](modeling_glm4v.py_docs.md)

### `is_video_start`

Occurrences: 4

Context: ...              )             )[..., 0]             is_video_start = (                 inputs_embeds                ...

[View in documentation](modeling_glm4v.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...sions and # limitations under the License. import itertools from collections.abc import Callable from datacla...

[View in documentation](modeling_glm4v.py_docs.md)

### `k_embed`

Occurrences: 8

Context: ... q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed = (k * cos) + (rotate_half(k) * sin)     q_embed ...

[View in documentation](modeling_glm4v.py_docs.md)

### `k_pass`

Occurrences: 2

Context: ......, :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:]      #...

[View in documentation](modeling_glm4v.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...um_heads * self.head_dim, bias=True)         self.k_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_glm4v.py_docs.md)

### `k_rot`

Occurrences: 3

Context: ...ss = q[..., :rotary_dim], q[..., rotary_dim:]     k_rot, k_pass = k[..., :rotary_dim], k[..., rotary_dim:...

[View in documentation](modeling_glm4v.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...     self.embed_dim = config.hidden_size          kernel_size = [self.temporal_patch_size, self.patch_size, sel...

[View in documentation](modeling_glm4v.py_docs.md)

### `key_states`

Occurrences: 18

Context: ...     **kwargs: Unpack[TransformersKwargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)    ...

[View in documentation](modeling_glm4v.py_docs.md)

### `kv_cache`

Occurrences: 2

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_glm4v.py_docs.md)

### `language_model`

Occurrences: 9

Context: ...l._from_config(config.vision_config)         self.language_model = Glm4vTextModel._from_config(config.text_config)...

[View in documentation](modeling_glm4v.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...sequence length and multimodal rope.     """      last_hidden_state: Optional[torch.FloatTensor] = None     past_key_...

[View in documentation](modeling_glm4v.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...      def __init__(self, config: Glm4vTextConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_glm4v.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...    for decoder_layer in self.layers:             layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_glm4v.py_docs.md)

### `llm_grid_h`

Occurrences: 8

Context: ...            )                         llm_grid_t, llm_grid_h, llm_grid_w = (                             t.ite...

[View in documentation](modeling_glm4v.py_docs.md)

### `llm_grid_t`

Occurrences: 6

Context: ...                        )                         llm_grid_t, llm_grid_h, llm_grid_w = (                      ...

[View in documentation](modeling_glm4v.py_docs.md)

### `llm_grid_w`

Occurrences: 8

Context: ...)                         llm_grid_t, llm_grid_h, llm_grid_w = (                             t.item(),        ...

[View in documentation](modeling_glm4v.py_docs.md)

### `llm_pos_ids_list`

Occurrences: 7

Context: ...d((key, start_index, end_index))                  llm_pos_ids_list = []                 video_frame_num = 1         ...

[View in documentation](modeling_glm4v.py_docs.md)

### `llm_positions`

Occurrences: 3

Context: ...             video_frame_num = 1                  llm_positions = torch.cat(llm_pos_ids_list, dim=1).reshape(3, -...

[View in documentation](modeling_glm4v.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...onversion_mapping = {}     _tied_weights_keys = {"lm_head.weight": "model.language_model.embed_tokens.weigh...

[View in documentation](modeling_glm4v.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_glm4v.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_glm4v.py_docs.md)

### `mask_kwargs`

Occurrences: 2

Context: ...ids             text_position_ids = None          mask_kwargs = {             "config": self.config,           ...

[View in documentation](modeling_glm4v.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...ong().cumsum(-1) - 1                 position_ids.masked_fill_(attention_mask == 0, 1)                 position_...

[View in documentation](modeling_glm4v.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...embeds)             inputs_embeds = inputs_embeds.masked_scatter(image_mask, image_embeds)          if pixel_value...

[View in documentation](modeling_glm4v.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modeling_glm4v.py_docs.md)

### `max_grid_size`

Occurrences: 2

Context: ...      pos_ids = torch.cat(pos_ids, dim=0)         max_grid_size = grid_thw[:, 1:].max()         rotary_pos_emb_fu...

[View in documentation](modeling_glm4v.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...> generate_ids = model.generate(inputs.input_ids, max_length=30)         >>> tokenizer.batch_decode(generate_i...

[View in documentation](modeling_glm4v.py_docs.md)

### `max_length_k`

Occurrences: 1

Context: ...         max_length_q=max_seqlen,                 max_length_k=max_seqlen,                 is_causal=False,     ...

[View in documentation](modeling_glm4v.py_docs.md)

### `max_length_q`

Occurrences: 1

Context: ...        cu_seq_lens_k=cu_seqlens,                 max_length_q=max_seqlen,                 max_length_k=max_seql...

[View in documentation](modeling_glm4v.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...init__()         self.max_seq_len_cached = config.max_position_embeddings         self.original_max_seq_len = config.max_po...

[View in documentation](modeling_glm4v.py_docs.md)

### `max_position_ids`

Occurrences: 2

Context: ...-1, -1).to(attention_mask.device)                 max_position_ids = position_ids.max(0, keepdim=False)[0].max(-1, k...

[View in documentation](modeling_glm4v.py_docs.md)

### `max_seq_len_cached`

Occurrences: 1

Context: ...ce=None):         super().__init__()         self.max_seq_len_cached = config.max_position_embeddings         self.ori...

[View in documentation](modeling_glm4v.py_docs.md)

### `max_seqlen`

Occurrences: 3

Context: ...seqlens for variable length attention             max_seqlen = (cu_seqlens[1:] - cu_seqlens[:-1]).max()       ...

[View in documentation](modeling_glm4v.py_docs.md)

### `modality_type`

Occurrences: 3

Context: ...          video_frame_num = 1                 for modality_type, start_idx, end_idx in input_type_group:         ...

[View in documentation](modeling_glm4v.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_glm4v.py_docs.md)

### `model_kwargs`

Occurrences: 13

Context: ...ids: Optional[torch.LongTensor] = None,         **model_kwargs,     ) -> tuple[torch.LongTensor, dict[str, Any]]...

[View in documentation](modeling_glm4v.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_glm4v.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_glm4v.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPast, ModelOutput from ...

[View in documentation](modeling_glm4v.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...port BaseModelOutputWithPast, ModelOutput from ...modeling_rope_utils import ROPE_INIT_FUNCTIONS, dynamic_rope_update f...

[View in documentation](modeling_glm4v.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... ROPE_INIT_FUNCTIONS, dynamic_rope_update from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_glm4v.py_docs.md)

### `mrope_position_deltas`

Occurrences: 9

Context: ...e `(3, batch_size, sequence_length)`)             mrope_position_deltas (`torch.Tensor` of shape `(batch_size)`)         ...

[View in documentation](modeling_glm4v.py_docs.md)

### `mrope_section`

Occurrences: 7

Context: ...f apply_multimodal_rotary_pos_emb(q, k, cos, sin, mrope_section, unsqueeze_dim=1):     """Applies Rotary Position...

[View in documentation](modeling_glm4v.py_docs.md)

### `n_image_tokens`

Occurrences: 2

Context: ... input_ids == self.config.image_token_id          n_image_tokens = special_image_mask.sum()         special_image_...

[View in documentation](modeling_glm4v.py_docs.md)

### `n_rep`

Occurrences: 5

Context: ...mbed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch.Tensor:     """     This is the eq...

[View in documentation](modeling_glm4v.py_docs.md)

### `n_video_tokens`

Occurrences: 2

Context: ...{image_features.shape[0]}"             )          n_video_tokens = special_video_mask.sum()         special_video_...

[View in documentation](modeling_glm4v.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return inv_freq, attention_factor      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modeling_glm4v.py_docs.md)

### `norm_h`

Occurrences: 2

Context: ...((w_coords + 0.5) / target_w) * 2 - 1             norm_h = ((h_coords + 0.5) / target_h) * 2 - 1          ...

[View in documentation](modeling_glm4v.py_docs.md)

### `norm_w`

Occurrences: 2

Context: ...o(device=device, dtype=torch.float32)             norm_w = ((w_coords + 0.5) / target_w) * 2 - 1          ...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim)     """     batch, num_key_val...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...ideos (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The t...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...       self.dim = config.hidden_size         self.num_heads = config.num_heads         self.head_dim = self.d...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...(config, layer_idx) for layer_idx in range(config.num_hidden_layers)]         )         self.norm = Glm4vRMSNorm(conf...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_images`

Occurrences: 5

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):                 The temporal, ...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_images_or_videos`

Occurrences: 1

Context: ....             grid_thw (`torch.Tensor` of shape `(num_images_or_videos, 3)`):                 The temporal, height and w...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_images_sample`

Occurrences: 1

Context: ...e_nums (`torch.LongTensor` of shape `(batch_size, num_images_sample)`)             video_nums (`torch.LongTensor` of ...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_key_value_groups`

Occurrences: 4

Context: ...wargs], ):     key_states = repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_k...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_key_value_heads`

Occurrences: 9

Context: ...ats=n_rep). The hidden states go from (batch,     num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_patches`

Occurrences: 2

Context: ...self.patch_size = config.patch_size          self.num_patches = (self.image_size // self.patch_size) ** 2      ...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_positions`

Occurrences: 3

Context: ....image_size // self.patch_size) ** 2         self.num_positions = self.num_patches         self.position_embeddin...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_videos`

Occurrences: 4

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](modeling_glm4v.py_docs.md)

### `num_videos_sample`

Occurrences: 1

Context: ...o_nums (`torch.LongTensor` of shape `(batch_size, num_videos_sample)`)         """          if inputs_embeds is not N...

[View in documentation](modeling_glm4v.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...ue_heads * self.head_dim, bias=True)         self.o_proj = nn.Linear(self.num_heads * self.head_dim, self....

[View in documentation](modeling_glm4v.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...k is None:                 attention_mask = torch.ones_like(total_input_ids)             position_ids = torch...

[View in documentation](modeling_glm4v.py_docs.md)

### `orig_k_dtype`

Occurrences: 2

Context: ...or, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q.float(), k.float()     cos...

[View in documentation](modeling_glm4v.py_docs.md)

### `orig_q_dtype`

Occurrences: 2

Context: ...ensor ) -> tuple[torch.Tensor, torch.Tensor]:     orig_q_dtype = q.dtype     orig_k_dtype = k.dtype     q, k = q...

[View in documentation](modeling_glm4v.py_docs.md)

### `orig_size`

Occurrences: 3

Context: ...g_size_sq = pos_embed_weight.shape[0]             orig_size = int(orig_size_sq**0.5)             pos_embed_2d...

[View in documentation](modeling_glm4v.py_docs.md)

### `orig_size_sq`

Occurrences: 2

Context: ...      # Prepare 2D position embedding             orig_size_sq = pos_embed_weight.shape[0]             orig_size...

[View in documentation](modeling_glm4v.py_docs.md)

### `original_inv_freq`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.original_inv_freq = inv_freq      @staticmethod     def compute_def...

[View in documentation](modeling_glm4v.py_docs.md)

### `original_max_seq_len`

Occurrences: 1

Context: ...hed = config.max_position_embeddings         self.original_max_seq_len = config.max_position_embeddings          self.co...

[View in documentation](modeling_glm4v.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...      in_channels=config.hidden_size,             out_channels=config.out_hidden_size,             kernel_size=c...

[View in documentation](modeling_glm4v.py_docs.md)

### `out_hidden_size`

Occurrences: 4

Context: ...dden_size         self.intermediate_size = config.out_hidden_size         self.gate_proj = nn.Linear(self.hidden_si...

[View in documentation](modeling_glm4v.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ..._init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size      ...

[View in documentation](modeling_glm4v.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.padding_idx = config.pad_token_id         self.vocab_size = c...

[View in documentation](modeling_glm4v.py_docs.md)

### `padding_mode`

Occurrences: 1

Context: ...ed_2d, grid, mode="bicubic", align_corners=False, padding_mode="border"             )              # Reshape and...

[View in documentation](modeling_glm4v.py_docs.md)

### `partial_rotary_factor`

Occurrences: 3

Context: ...se = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config, "partial_rotary_factor", 1.0)  ...

[View in documentation](modeling_glm4v.py_docs.md)

### `past_key_values`

Occurrences: 39

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_glm4v.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_glm4v.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...ings = Glm4vVisionEmbeddings(config)         self.patch_embed = Glm4vVisionPatchEmbed(config)          head_dim...

[View in documentation](modeling_glm4v.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ... -> None:         super().__init__()         self.patch_size = config.patch_size         self.temporal_patch_s...

[View in documentation](modeling_glm4v.py_docs.md)

### `pixel_values`

Occurrences: 21

Context: ...rn video_embeds      def get_image_features(self, pixel_values: torch.FloatTensor, image_grid_thw: Optional[torc...

[View in documentation](modeling_glm4v.py_docs.md)

### `pixel_values_videos`

Occurrences: 20

Context: ...deltas      def get_video_features(         self, pixel_values_videos: torch.FloatTensor, video_grid_thw: Optional[torc...

[View in documentation](modeling_glm4v.py_docs.md)

### `pos_embed_weight`

Occurrences: 7

Context: ...      # Get position embedding parameters         pos_embed_weight = self.position_embedding.weight         hidden_s...

[View in documentation](modeling_glm4v.py_docs.md)

### `pos_ids`

Occurrences: 6

Context: ...t()      def rot_pos_emb(self, grid_thw):         pos_ids = []         for t, h, w in grid_thw:            ...

[View in documentation](modeling_glm4v.py_docs.md)

### `position_embedding`

Occurrences: 2

Context: ...elf.num_positions = self.num_patches         self.position_embedding = nn.Embedding(self.num_positions, self.embed_dim...

[View in documentation](modeling_glm4v.py_docs.md)

### `position_embeddings`

Occurrences: 16

Context: ...y_pos_emb: Optional[torch.Tensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modeling_glm4v.py_docs.md)

### `position_ids`

Occurrences: 75

Context: ...ns, self.embed_dim)         self.register_buffer("position_ids", torch.arange(self.num_positions).expand((1, -1)...

[View in documentation](modeling_glm4v.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...).expand(3, position_ids.shape[1], -1, 1)         position_ids_expanded = position_ids[:, :, None, :].float()  # shape (3...

[View in documentation](modeling_glm4v.py_docs.md)

### `post_attention_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_attention_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_glm4v.py_docs.md)

### `post_conv_layernorm`

Occurrences: 2

Context: ...den_act=config.hidden_act         )          self.post_conv_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_glm4v.py_docs.md)

### `post_init`

Occurrences: 4

Context: ... self.gradient_checkpointing = False         self.post_init()      def rot_pos_emb(self, grid_thw):         p...

[View in documentation](modeling_glm4v.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...config.spatial_merge_size,         )         self.post_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_glm4v.py_docs.md)

### `post_mlp_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_mlp_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_glm4v.py_docs.md)

### `post_projection_norm`

Occurrences: 2

Context: ...roj = nn.Linear(dim, dim, bias=bias)         self.post_projection_norm = LayerNorm(dim)         self.gate_proj = nn.Line...

[View in documentation](modeling_glm4v.py_docs.md)

### `post_self_attn_layernorm`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.post_self_attn_layernorm = Glm4vRMSNorm(config.hidden_size, eps=config.rms...

[View in documentation](modeling_glm4v.py_docs.md)

### `prefill_compiled_stage`

Occurrences: 2

Context: ...urrently cannot do asssisted decoding             prefill_compiled_stage = is_torchdynamo_compiling() and (               ...

[View in documentation](modeling_glm4v.py_docs.md)

### `prefill_noncompiled_stage`

Occurrences: 2

Context: ...s_embeds.shape[1] != 1)             )             prefill_noncompiled_stage = not is_torchdynamo_compiling() and (           ...

[View in documentation](modeling_glm4v.py_docs.md)

### `prepare_input_for_generation`

Occurrences: 1

Context: ...cause incorrect mask construction, do not change `prepare_input_for_generation`         if position_ids.ndim == 3 and position_i...

[View in documentation](modeling_glm4v.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...pe_deltas=outputs.rope_deltas,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_glm4v.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_glm4v.py_docs.md)

### `q_embed`

Occurrences: 8

Context: ...queeze(-2).float(), sin.unsqueeze(-2).float()     q_embed = (q * cos) + (rotate_half(q) * sin)     k_embed ...

[View in documentation](modeling_glm4v.py_docs.md)

### `q_len`

Occurrences: 5

Context: ...or], Optional[tuple[torch.Tensor]]]:         bsz, q_len, _ = hidden_states.size()          query_states =...

[View in documentation](modeling_glm4v.py_docs.md)

### `q_pass`

Occurrences: 2

Context: ...enation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:]     k_...

[View in documentation](modeling_glm4v.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ... self.scaling = self.head_dim**-0.5          self.q_proj = nn.Linear(self.hidden_size, self.num_heads * se...

[View in documentation](modeling_glm4v.py_docs.md)

### `q_rot`

Occurrences: 3

Context: ... concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotary_dim], q[..., rotary_dim:...

[View in documentation](modeling_glm4v.py_docs.md)

### `query_states`

Occurrences: 13

Context: ...      seq_length = hidden_states.shape[0]         query_states, key_states, value_states = (             self.qk...

[View in documentation](modeling_glm4v.py_docs.md)

### `register_buffer`

Occurrences: 5

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, dim: int, theta: float =...

[View in documentation](modeling_glm4v.py_docs.md)

### `repeat_args`

Occurrences: 2

Context: ...samples = torch.split(x, lengths)                 repeat_args = [repeat_times] + [1] * (x.dim() - 1)           ...

[View in documentation](modeling_glm4v.py_docs.md)

### `repeat_interleave`

Occurrences: 7

Context: ...nsor:     """     This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go fr...

[View in documentation](modeling_glm4v.py_docs.md)

### `repeat_kv`

Occurrences: 3

Context: ...o(orig_k_dtype)     return q_embed, k_embed   def repeat_kv(hidden_states: torch.Tensor, n_rep: int) -> torch...

[View in documentation](modeling_glm4v.py_docs.md)

### `repeat_times`

Occurrences: 7

Context: ...       def _repeat_interleave_samples(x, lengths, repeat_times):                 samples = torch.split(x, length...

[View in documentation](modeling_glm4v.py_docs.md)

### `repeated_row`

Occurrences: 2

Context: ...       for t, h, w in video_grid_thw:             repeated_row = torch.tensor([1, h.item(), w.item()]).unsqueeze...

[View in documentation](modeling_glm4v.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_glm4v.py_docs.md)

### `rms_norm_eps`

Occurrences: 9

Context: ...rm1 = Glm4vRMSNorm(config.hidden_size, eps=config.rms_norm_eps)         self.norm2 = Glm4vRMSNorm(config.hidden_...

[View in documentation](modeling_glm4v.py_docs.md)

### `rope_deltas`

Occurrences: 18

Context: ...lues` input) to speed up sequential decoding.     rope_deltas (`torch.LongTensor` of shape `(batch_size, )`, *o...

[View in documentation](modeling_glm4v.py_docs.md)

### `rope_init_fn`

Occurrences: 3

Context: ... self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = self.compute_default_rope_parameters ...

[View in documentation](modeling_glm4v.py_docs.md)

### `rope_parameters`

Occurrences: 5

Context: ...ig = config          self.rope_type = self.config.rope_parameters["rope_type"]         rope_init_fn: Callable = sel...

[View in documentation](modeling_glm4v.py_docs.md)

### `rope_theta`

Occurrences: 1

Context: ...       """         base = config.rope_parameters["rope_theta"]         partial_rotary_factor = getattr(config,...

[View in documentation](modeling_glm4v.py_docs.md)

### `rope_type`

Occurrences: 4

Context: ...dings          self.config = config          self.rope_type = self.config.rope_parameters["rope_type"]       ...

[View in documentation](modeling_glm4v.py_docs.md)

### `rot_pos_emb`

Occurrences: 2

Context: ...ointing = False         self.post_init()      def rot_pos_emb(self, grid_thw):         pos_ids = []         for...

[View in documentation](modeling_glm4v.py_docs.md)

### `rotary_dim`

Occurrences: 5

Context: ...p half or full tensor for later concatenation     rotary_dim = cos.shape[-1]     q_rot, q_pass = q[..., :rotar...

[View in documentation](modeling_glm4v.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...idden_size, eps=config.rms_norm_eps)         self.rotary_emb = Glm4vTextRotaryEmbedding(config=config)        ...

[View in documentation](modeling_glm4v.py_docs.md)

### `rotary_pos_emb`

Occurrences: 11

Context: ...Tensor,         cu_seqlens: torch.Tensor,         rotary_pos_emb: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_glm4v.py_docs.md)

### `rotary_pos_emb_full`

Occurrences: 2

Context: ...    max_grid_size = grid_thw[:, 1:].max()         rotary_pos_emb_full = self.rotary_pos_emb(max_grid_size)         rota...

[View in documentation](modeling_glm4v.py_docs.md)

### `rotate_half`

Occurrences: 3

Context: ...adapted_pos_embed         return embeddings   def rotate_half(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_glm4v.py_docs.md)

### `rotate_half_llm`

Occurrences: 3

Context: ...os.to(dtype=x.dtype), sin.to(dtype=x.dtype)   def rotate_half_llm(x):     """Rotates half the hidden dims of the in...

[View in documentation](modeling_glm4v.py_docs.md)

### `second_per_grid_t`

Occurrences: 1

Context: ...ge_grid_thw, pixel_values_videos, video_grid_thw, second_per_grid_t         # pixel_values.shape[0] is sum(seqlen_ima...

[View in documentation](modeling_glm4v.py_docs.md)

### `second_per_grid_ts`

Occurrences: 2

Context: ...d_thw", "pixel_values_videos", "video_grid_thw", "second_per_grid_ts"]          def _expand_dict_for_generation_visual...

[View in documentation](modeling_glm4v.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...elf.hidden_size = config.hidden_size         self.self_attn = Glm4vTextAttention(config, layer_idx)         s...

[View in documentation](modeling_glm4v.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ... device: Optional["torch.device"] = None,         seq_len: Optional[int] = None,     ) -> tuple["torch.Tens...

[View in documentation](modeling_glm4v.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...         **kwargs,     ) -> torch.Tensor:         seq_length = hidden_states.shape[0]         query_states, ke...

[View in documentation](modeling_glm4v.py_docs.md)

### `seqlen_images`

Occurrences: 1

Context: ...per_grid_t         # pixel_values.shape[0] is sum(seqlen_images for samples)         # image_grid_thw.shape[0] is...

[View in documentation](modeling_glm4v.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of input sequence tok...

[View in documentation](modeling_glm4v.py_docs.md)

### `set_decoder`

Occurrences: 3

Context: ...nguage_model.set_input_embeddings(value)      def set_decoder(self, decoder):         self.language_model = dec...

[View in documentation](modeling_glm4v.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf.language_model.get_input_embeddings()      def set_input_embeddings(self, value):         self.language_model.set_inp...

[View in documentation](modeling_glm4v.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...         >>> tokenizer.batch_decode(generate_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_glm4v.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_glm4v.py_docs.md)

### `spatial_merge_size`

Occurrences: 22

Context: ...ne:         super().__init__(config)         self.spatial_merge_size = config.spatial_merge_size         self.patch_si...

[View in documentation](modeling_glm4v.py_docs.md)

### `special_image_mask`

Occurrences: 10

Context: ...    """         if input_ids is None:             special_image_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_glm4v.py_docs.md)

### `special_video_mask`

Occurrences: 10

Context: ...age_mask = special_image_mask.all(-1)             special_video_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modeling_glm4v.py_docs.md)

### `split_sizes`

Occurrences: 4

Context: ...ideos, grid_thw=flattened_video_grid_thw)         split_sizes = (video_grid_thw.prod(-1) // self.visual.spatial...

[View in documentation](modeling_glm4v.py_docs.md)

### `st_idx`

Occurrences: 4

Context: ... end_idx in input_type_group:                     st_idx = llm_pos_ids_list[-1].max() + 1 if len(llm_pos_i...

[View in documentation](modeling_glm4v.py_docs.md)

### `standalone_images`

Occurrences: 2

Context: ... image tokens that are inside video spans         standalone_images = is_image & (~inside_video)          # Count per...

[View in documentation](modeling_glm4v.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ..._frame_num = 1                 for modality_type, start_idx, end_idx in input_type_group:                    ...

[View in documentation](modeling_glm4v.py_docs.md)

### `start_index`

Occurrences: 2

Context: ...          group = list(group)                     start_index = group[0][0]                     end_index = gro...

[View in documentation](modeling_glm4v.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...input_modalities = ["image", "video", "text"]     supports_gradient_checkpointing = True     _no_split_modules = ["Glm4vTextDecoder...

[View in documentation](modeling_glm4v.py_docs.md)

### `t_idx`

Occurrences: 2

Context: ...                   )                          for t_idx in range(llm_grid_t):                            ...

[View in documentation](modeling_glm4v.py_docs.md)

### `t_index`

Occurrences: 4

Context: ...                       )                          t_index = torch.arange(llm_grid_t).view(-1, 1).expand(-1,...

[View in documentation](modeling_glm4v.py_docs.md)

### `target_dtype`

Occurrences: 2

Context: ...en_states: torch.Tensor) -> torch.Tensor:         target_dtype = self.proj.weight.dtype         hidden_states = ...

[View in documentation](modeling_glm4v.py_docs.md)

### `target_h`

Occurrences: 2

Context: ...late target dimensions for each patch             target_h = torch.cat([image_shapes[i, 1].repeat(lengths[i]...

[View in documentation](modeling_glm4v.py_docs.md)

### `target_w`

Occurrences: 2

Context: ...ce, dtype=torch.float32             )             target_w = torch.cat([image_shapes[i, 2].repeat(lengths[i]...

[View in documentation](modeling_glm4v.py_docs.md)

### `temp_frames_hw`

Occurrences: 3

Context: ..._grid_thw -> [b, 3] -> [1, h, w] * frames         temp_frames_hw = []         for t, h, w in video_grid_thw:      ...

[View in documentation](modeling_glm4v.py_docs.md)

### `temporal_patch_size`

Occurrences: 6

Context: ... self.patch_size = config.patch_size         self.temporal_patch_size = config.temporal_patch_size         self.in_chan...

[View in documentation](modeling_glm4v.py_docs.md)

### `text_config`

Occurrences: 4

Context: ...nguage_model = Glm4vTextModel._from_config(config.text_config)         self.rope_deltas = None  # cache rope_de...

[View in documentation](modeling_glm4v.py_docs.md)

### `text_len`

Occurrences: 2

Context: ...                    else:                         text_len = end_idx - start_idx                         llm...

[View in documentation](modeling_glm4v.py_docs.md)

### `text_position_ids`

Occurrences: 3

Context: ... == 3 and position_ids.shape[0] == 4:             text_position_ids = position_ids[0]             position_ids = posi...

[View in documentation](modeling_glm4v.py_docs.md)

### `tokens_per_second`

Occurrences: 2

Context: ...e frame is processed each second.                 tokens_per_second: This is a crucial parameter. It dictates how man...

[View in documentation](modeling_glm4v.py_docs.md)

### `torch`

Occurrences: 251

Context: ...s from typing import Any, Optional, Union  import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modeling_glm4v.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ... import Any, Optional, Union  import torch import torch.nn as nn import torch.nn.functional as F from torch....

[View in documentation](modeling_glm4v.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ... Union  import torch import torch.nn as nn import torch.nn.functional as F from torch.nn import LayerNorm  from ...acti...

[View in documentation](modeling_glm4v.py_docs.md)

### `total_input_ids`

Occurrences: 5

Context: ... None or video_grid_thw is not None):             total_input_ids = input_ids             if attention_mask is None...

[View in documentation](modeling_glm4v.py_docs.md)

### `total_seq`

Occurrences: 4

Context: ...        h_coords (torch.Tensor): Tensor of shape [total_seq] representing the h coordinate for each patch.   ...

[View in documentation](modeling_glm4v.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...   This file was automatically generated from src/transformers/models/glm4v/modular_glm4v.py. #               Do...

[View in documentation](modeling_glm4v.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch import ...

[View in documentation](modeling_glm4v.py_docs.md)

### `unsqueeze_dim`

Occurrences: 7

Context: ...dal_rotary_pos_emb(q, k, cos, sin, mrope_section, unsqueeze_dim=1):     """Applies Rotary Position Embedding with...

[View in documentation](modeling_glm4v.py_docs.md)

### `up_proj`

Occurrences: 4

Context: ..., self.intermediate_size, bias=bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modeling_glm4v.py_docs.md)

### `up_states`

Occurrences: 6

Context: ... torch.FloatTensor) -> torch.FloatTensor:         up_states = self.gate_up_proj(hidden_states)          gate,...

[View in documentation](modeling_glm4v.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_glm4v.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 2

Context: ...mport GenerationMixin from ...integrations import use_kernel_forward_from_hub from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_glm4v.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ue_heads * self.head_dim, bias=True)         self.v_proj = nn.Linear(self.hidden_size, self.num_key_value_...

[View in documentation](modeling_glm4v.py_docs.md)

### `value_states`

Occurrences: 13

Context: ...= repeat_kv(key, module.num_key_value_groups)     value_states = repeat_kv(value, module.num_key_value_groups)  ...

[View in documentation](modeling_glm4v.py_docs.md)

### `variance_epsilon`

Occurrences: 3

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_check_flg`

Occurrences: 5

Context: ...            input_token_type = []                 video_check_flg = False                 for token in input_tokens...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_counts`

Occurrences: 2

Context: ...age_counts = standalone_images.sum(dim=1)         video_counts = is_video_start.sum(dim=1)          return image...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_embeds`

Occurrences: 9

Context: ...id_thw = torch.cat(temp_frames_hw, dim=0)         video_embeds = self.visual(pixel_values_videos, grid_thw=flatt...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_end_token_id`

Occurrences: 5

Context: ...ken_id = self.config.video_start_token_id         video_end_token_id = self.config.video_end_token_id          mrope_p...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_features`

Occurrences: 5

Context: ...ures: Optional[torch.FloatTensor] = None,         video_features: Optional[torch.FloatTensor] = None,     ):      ...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_frame_num`

Occurrences: 5

Context: ...            llm_pos_ids_list = []                 video_frame_num = 1                 for modality_type, start_idx,...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_grid_thw`

Occurrences: 30

Context: ...d_thw: Optional[torch.LongTensor] = None,         video_grid_thw: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_group_index`

Occurrences: 4

Context: ...      image_index, video_index = 0, 0             video_group_index = 0             attention_mask = attention_mask.t...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_index`

Occurrences: 5

Context: ...ds.device,             )             image_index, video_index = 0, 0             video_group_index = 0         ...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_level`

Occurrences: 2

Context: ...ideo tags (i.e. matching starts and ends)         video_level = torch.cumsum(is_video_start.int() - is_video_en...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_mask`

Occurrences: 2

Context: ...mbeds.device, inputs_embeds.dtype)             _, video_mask = self.get_placeholder_mask(input_ids, inputs_emb...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_nums`

Occurrences: 5

Context: ...pe `(batch_size, num_images_sample)`)             video_nums (`torch.LongTensor` of shape `(batch_size, num_vi...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_start_token_id`

Occurrences: 5

Context: ...age_token_id = self.config.image_token_id         video_start_token_id = self.config.video_start_token_id         video_...

[View in documentation](modeling_glm4v.py_docs.md)

### `video_token_id`

Occurrences: 1

Context: ...dings()(                 torch.tensor(self.config.video_token_id, dtype=torch.long, device=inputs_embeds.device)  ...

[View in documentation](modeling_glm4v.py_docs.md)

### `vision_config`

Occurrences: 2

Context: ...elf.visual = Glm4vVisionModel._from_config(config.vision_config)         self.language_model = Glm4vTextModel._fr...

[View in documentation](modeling_glm4v.py_docs.md)

### `vision_infos`

Occurrences: 2

Context: ...> inputs = processor(text=[text], images=[image], vision_infos=[vision_infos])          >>> # Generate         >...

[View in documentation](modeling_glm4v.py_docs.md)

### `visual`

Occurrences: 10

Context: ...s 3D positions         # where each dim indicates visual spatial positions for temporal/height/width grids...

[View in documentation](modeling_glm4v.py_docs.md)

### `visual_keys`

Occurrences: 2

Context: ...          return input_ids, model_kwargs          visual_keys = ["pixel_values", "image_grid_thw", "pixel_value...

[View in documentation](modeling_glm4v.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.padding_idx = config.pad_token_id         self.vocab_size = config.vocab_size          self.embed_tokens = ...

[View in documentation](modeling_glm4v.py_docs.md)

### `w_coords`

Occurrences: 7

Context: ...elf, embeddings, lengths, image_shapes, h_coords, w_coords) -> torch.Tensor:         """         Forward pas...

[View in documentation](modeling_glm4v.py_docs.md)

### `w_index`

Occurrences: 4

Context: ...-1, llm_grid_w).flatten()                         w_index = torch.arange(llm_grid_w).view(1, 1, -1).expand(...

[View in documentation](modeling_glm4v.py_docs.md)

### `wpos_ids`

Occurrences: 8

Context: ...       hpos_ids = hpos_ids.flatten()              wpos_ids = torch.arange(w).unsqueeze(0).expand(h, -1)     ...

[View in documentation](modeling_glm4v.py_docs.md)

