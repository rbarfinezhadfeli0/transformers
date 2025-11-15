# Keywords: modular_qwen3_vl.py

**File**: `src/transformers/models/qwen3_vl/modular_qwen3_vl.py`
**Keywords extracted**: 409

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...ch.nn.functional as F  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...dardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import ProcessingKwargs,...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, Qwen3VLForConditionalGeneration          >>> mod...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 3

Context: ...shAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...nedConfig from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...mas...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...h Qwen3-VL model."""  from collections.abc import Callable from typing import Any, Optional, Union  import n...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `DeepStack`

Occurrences: 2

Context: ...wen3VL, "         "not a pure text-only model, as DeepStack integrates visual features into the early hidden ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 3

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...masking_utils import create_causal_mask f...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...orm = use_postshuffle_norm         self.norm = nn.LayerNorm(self.hidden_size if use_postshuffle_norm else con...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `LlamaRotaryEmbedding`

Occurrences: 2

Context: ...ort VideoInput from ..llama.modeling_llama import LlamaRotaryEmbedding from ..qwen2_5_vl.modeling_qwen2_5_vl import (   ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `LongTensor`

Occurrences: 31

Context: ...e] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwargs: Unpack[FlashAttentionK...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...mbedding(head_dim // 2)          self.blocks = nn.ModuleList([Qwen3VLVisionBlock(config) for _ in range(config...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `PatchEmbed`

Occurrences: 2

Context: ... ) from ..qwen2_vl.modeling_qwen2_vl import (     PatchEmbed,     Qwen2VLModelOutputWithPast,     Qwen2VLPreTr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...gs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import auto_docstring, i...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `PreTrainedConfig`

Occurrences: 10

Context: ..., DynamicCache from ...configuration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeat...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...TENTION_FUNCTIONS from ...processing_utils import ProcessingKwargs, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch Qwen3-VL model."""  from collections.abc import C...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen2VLProcessor`

Occurrences: 2

Context: ...ing, ) from ..qwen2_vl.processing_qwen2_vl import Qwen2VLProcessor from ..qwen3.modeling_qwen3 import (     Qwen3Att...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLCausalLMOutputWithPast`

Occurrences: 3

Context: ...  rope_deltas=self.rope_deltas,         )   class Qwen3VLCausalLMOutputWithPast(Qwen2_5_VLCausalLMOutputWithPast):     pass   cla...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLConfig`

Occurrences: 7

Context: ...embeddings=tie_word_embeddings, **kwargs)   class Qwen3VLConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLForConditionalGeneration`

Occurrences: 6

Context: ....      ```python     >>> from transformers import Qwen3VLForConditionalGeneration, Qwen3VLConfig      >>> # Initializing a Qwen3-VL...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLModel`

Occurrences: 4

Context: ...he             `inputs_ids` passed when calling [`Qwen3VLModel`]         hidden_size (`int`, *optional*, default...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLModelOutputWithPast`

Occurrences: 3

Context: ...position,             **kwargs,         )   class Qwen3VLModelOutputWithPast(Qwen2VLModelOutputWithPast):     pass   class Qwe...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLPreTrainedModel`

Occurrences: 4

Context: ...ast(Qwen2VLModelOutputWithPast):     pass   class Qwen3VLPreTrainedModel(Qwen2VLPreTrainedModel):     config: Qwen3VLConfi...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLProcessor`

Occurrences: 5

Context: ...kwargs": {"return_metadata": True},     }   class Qwen3VLProcessor(Qwen2VLProcessor):     r"""     Constructs a Qwen...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLProcessorKwargs`

Occurrences: 3

Context: ...)          return input_ids, model_kwargs   class Qwen3VLProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLTextAttention`

Occurrences: 2

Context: ....to(dtype=x.dtype), sin.to(dtype=x.dtype)   class Qwen3VLTextAttention(Qwen3Attention):     def __init__(self, config: Q...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLTextConfig`

Occurrences: 11

Context: ...visual_indexes = deepstack_visual_indexes   class Qwen3VLTextConfig(PreTrainedConfig):     r"""     This is the confi...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLTextDecoderLayer`

Occurrences: 5

Context: ...         return attn_output, attn_weights   class Qwen3VLTextDecoderLayer(Qwen3DecoderLayer):     def __init__(self, config...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLTextModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`Qwen3VLTextModel`]. It is used to instantiate a     Qwen3-VL model...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLTextRotaryEmbedding`

Occurrences: 1

Context: ...elf.mlp = Qwen3VLVisionMLP(config=config)   class Qwen3VLTextRotaryEmbedding(LlamaRotaryEmbedding):     inv_freq: torch.Tensor...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLVisionAttention`

Occurrences: 2

Context: ..._fn(self.linear_fc1(x)))         return x   class Qwen3VLVisionAttention(VisionAttention):     def __init__(self, config: ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLVisionBlock`

Occurrences: 5

Context: ..._()         self.dim = config.hidden_size   class Qwen3VLVisionBlock(Qwen2_5_VLVisionBlock):     def __init__(self, co...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLVisionConfig`

Occurrences: 6

Context: ...)   logger = logging.get_logger(__name__)   class Qwen3VLVisionConfig(PreTrainedConfig):     model_type = "qwen3_vl"   ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLVisionMLP`

Occurrences: 2

Context: ... tie_word_embeddings=tie_word_embeddings)   class Qwen3VLVisionMLP(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLVisionModel`

Occurrences: 3

Context: ..."attentions": Qwen3VLTextAttention,     }   class Qwen3VLVisionModel(Qwen3VLPreTrainedModel):     config: Qwen3VLVisio...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLVisionPatchEmbed`

Occurrences: 2

Context: ...lf.act_fn(self.linear_fc1(hidden_state)))   class Qwen3VLVisionPatchEmbed(PatchEmbed):     def __init__(self, config) -> No...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLVisionPatchMerger`

Occurrences: 3

Context: ...mbedding(VisionRotaryEmbedding):     pass   class Qwen3VLVisionPatchMerger(nn.Module):     def __init__(self, config: Qwen3V...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `Qwen3VLVisionRotaryEmbedding`

Occurrences: 2

Context: ...rnel_size, stride=kernel_size, bias=True)   class Qwen3VLVisionRotaryEmbedding(VisionRotaryEmbedding):     pass   class Qwen3VLV...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `RopeParameters`

Occurrences: 4

Context: ...OutputWithPast from ...modeling_rope_utils import RopeParameters, dynamic_rope_update, rope_config_validation, sta...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ed.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import auto_docstring, is_torchdyna...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...elOutputWithPast,     Qwen2VLPreTrainedModel,     TransformersKwargs,     VisionAttention,     VisionRotaryEmbedding, ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: ...ort check_model_inputs from ...video_utils import VideoInput from ..llama.modeling_llama import LlamaRotaryEmb...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `VisionAttention`

Occurrences: 2

Context: ...en2VLPreTrainedModel,     TransformersKwargs,     VisionAttention,     VisionRotaryEmbedding, ) from ..qwen2_vl.pro...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `VisionRotaryEmbedding`

Occurrences: 2

Context: ...     TransformersKwargs,     VisionAttention,     VisionRotaryEmbedding, ) from ..qwen2_vl.processing_qwen2_vl import Qwe...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...2TokenizerFast`]. See the     [`~Qwen3VLProcessor.__call__`] and [`~Qwen3VLProcessor.decode`] for more infor...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         depth=27,         hidden_s...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `_calculate_timestamps`

Occurrences: 2

Context: ...te them                     curr_timestamp = self._calculate_timestamps(                         metadata.frames_indices,...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `_deepstack_process`

Occurrences: 2

Context: ...fig)         del self.has_sliding_layers      def _deepstack_process(         self, hidden_states: torch.Tensor, visua...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `_expand_dict_for_generation`

Occurrences: 3

Context: ... )             return dict_to_expand          def _expand_dict_for_generation(dict_to_expand):             for key in dict_to_e...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `_expand_dict_for_generation_visual`

Occurrences: 2

Context: ...el_values_videos", "video_grid_thw"]          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = mod...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `_expand_inputs_for_generation`

Occurrences: 1

Context: ...os"] = None          return model_inputs      def _expand_inputs_for_generation(         self,         expand_size: int = 1,     ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `_repeat_interleave_samples`

Occurrences: 5

Context: ...es(1), video_boundary_indices]))              def _repeat_interleave_samples(x, lengths, repeat_times):                 sample...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `act_fn`

Occurrences: 4

Context: ...e_size, self.hidden_size, bias=True)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ... messages,             tokenize=True,             add_generation_prompt=True,             return_dict=True,             r...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...      }         ]          >>> inputs = processor.apply_chat_template(             messages,             tokenize=True,...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `apply_interleaved_mrope`

Occurrences: 2

Context: ...eters.get("mrope_section", [24, 20, 20])      def apply_interleaved_mrope(self, freqs, mrope_section):         """Apply int...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `apply_rotary_pos_emb`

Occurrences: 2

Context: ...ntion,     Qwen3DecoderLayer,     Qwen3Model,     apply_rotary_pos_emb,     eager_attention_forward, )   logger = loggin...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `attention_bias`

Occurrences: 4

Context: ...   with longer `max_position_embeddings`.         attention_bias (`bool`, defaults to `False`, *optional*, default...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ... projection layers during self-attention.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `attention_mask`

Occurrences: 38

Context: ...dings: tuple[torch.Tensor, torch.Tensor],         attention_mask: Optional[torch.Tensor],         past_key_values:...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `attention_mask_tensor`

Occurrences: 12

Context: ...eds          if position_ids is None:             attention_mask_tensor = (                 attention_mask if not isinsta...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `attention_scaling`

Occurrences: 2

Context: ...reqs), dim=-1)             cos = emb.cos() * self.attention_scaling             sin = emb.sin() * self.attention_scal...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `attention_type`

Occurrences: 1

Context: ...er().__init__(config, layer_idx)         del self.attention_type      def forward(         self,         hidden_st...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ..._5_VLVisionBlock):     def __init__(self, config, attn_implementation: str = "sdpa") -> None:         super().__init__(...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...PreTokenizedInput, TextInput from ...utils import auto_docstring, is_torchdynamo_compiling, logging from ...utils....

[View in documentation](modular_qwen3_vl.py_docs.md)

### `base_config_key`

Occurrences: 2

Context: ...reTrainedConfig):     model_type = "qwen3_vl"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `base_h`

Occurrences: 3

Context: ...          dw = w_idxs - w_idxs_floor              base_h = h_idxs_floor * self.num_grid_per_side          ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `base_h_ceil`

Occurrences: 3

Context: ...h_idxs_floor * self.num_grid_per_side             base_h_ceil = h_idxs_ceil * self.num_grid_per_side           ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(Qwen2_5_VLModel):     config: Qwen3VLConfig     base_model_prefix = "model"     _checkpoint_conversion_mapping = {}...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...nerated_ids)]         >>> output_text = processor.batch_decode(generated_ids_trimmed, skip_special_tokens=True, ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...      visual_pos_masks (`torch.Tensor` of shape `(batch_size, seqlen)`, *optional*):             The mask of t...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `block_cols`

Occurrences: 2

Context: ..., device=device)  # block row indices             block_cols = torch.arange(merged_w, device=device)  # block ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `block_rows`

Occurrences: 2

Context: ...t // merge_size, width // merge_size              block_rows = torch.arange(merged_h, device=device)  # block ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ..._position needed for the static cache             cache_kwargs = {"sin": sin, "cos": cos, "cache_position": cach...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `cache_position`

Occurrences: 31

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...l as F  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...configuration_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `chat_template`

Occurrences: 3

Context: ... The video processor is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `check_model_inputs`

Occurrences: 4

Context: ...o_compiling, logging from ...utils.generic import check_model_inputs from ...video_utils import VideoInput from ..llam...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `chunked`

Occurrences: 1

Context: ...ddings.         Reorganizes frequency layout from chunked [TTT...HHH...WWW] to         interleaved [THWTHWT...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...(generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         >>> print(output_text)         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `col_idx`

Occurrences: 4

Context: ...size + intra_row[None, None, :, None]             col_idx = block_cols[None, :, None, None] * merge_size + ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... the License. """PyTorch Qwen3-VL model."""  from collections.abc import Callable from typing import Any, Optional,...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ......cache_utils import Cache, DynamicCache from ...configuration_utils import PreTrainedConfig from ...feature_extractio...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 2

Context: ...start_token_id", None)             else tokenizer.convert_tokens_to_ids(self.vision_start_token)         )         self.v...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...ls import ImageInput from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `cu_seqlens`

Occurrences: 5

Context: ...tion_embeddings = (emb.cos(), emb.sin())          cu_seqlens = torch.repeat_interleave(grid_thw[:, 1] * grid_t...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `cu_seqlens_q`

Occurrences: 2

Context: ...owing factors:             #  - FA2 requires that cu_seqlens_q must have dtype int32             #  - torch.onnx...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `cumulative_frame_counts`

Occurrences: 3

Context: ...   if video_grid_thw is not None:                 cumulative_frame_counts = torch.cumsum(video_grid_thw[:, 0], dim=0)      ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `cumulative_token_video_counts`

Occurrences: 2

Context: ...msum(video_grid_thw[:, 0], dim=0)                 cumulative_token_video_counts = torch.cumsum(video_nums, dim=0)                ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `curr_time`

Occurrences: 2

Context: ...ideo_grid_thw[index][0]):                         curr_time = curr_timestamp[frame_idx]                      ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `curr_timestamp`

Occurrences: 2

Context: ... not provided, calculate them                     curr_timestamp = self._calculate_timestamps(                    ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...s, deepstack_feature_lists   @auto_docstring(     custom_intro=(         "Text part of Qwen3VL, "         "not a...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...          # decoder layers         for layer_idx, decoder_layer in enumerate(self.layers):             layer_outp...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `deepstack_feature`

Occurrences: 2

Context: ...in self.deepstack_visual_indexes:                 deepstack_feature = self.deepstack_merger_list[self.deepstack_visua...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `deepstack_feature_lists`

Occurrences: 3

Context: ...ens = F.pad(cu_seqlens, (1, 0), value=0)          deepstack_feature_lists = []         for layer_num, blk in enumerate(self...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `deepstack_image_embeds`

Occurrences: 5

Context: ...ues.type(self.visual.dtype)         image_embeds, deepstack_image_embeds = self.visual(pixel_values, grid_thw=image_grid_t...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `deepstack_merger_list`

Occurrences: 2

Context: ...es = config.deepstack_visual_indexes         self.deepstack_merger_list = nn.ModuleList(             [                 Qw...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `deepstack_video_embeds`

Occurrences: 3

Context: ...ues_videos is not None:             video_embeds, deepstack_video_embeds = self.get_video_features(pixel_values_videos, vi...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `deepstack_visual_embeds`

Occurrences: 13

Context: ...pos_masks: Optional[torch.Tensor] = None,         deepstack_visual_embeds: Optional[list[torch.Tensor]] = None,         **k...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `deepstack_visual_indexes`

Occurrences: 8

Context: ...84,         num_position_embeddings=2304,         deepstack_visual_indexes=[8, 16, 24],         initializer_range=0.02,     ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `device_type`

Occurrences: 3

Context: ...].float()  # shape (3, bs, 1, positions)          device_type = x.device.type if isinstance(x.device.type, str)...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `dict_to_expand`

Occurrences: 18

Context: ...]          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = model_kwargs.get("...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `dynamic_rope_update`

Occurrences: 2

Context: ...rom ...modeling_rope_utils import RopeParameters, dynamic_rope_update, rope_config_validation, standardize_rope_params ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...er,     Qwen3Model,     apply_rotary_pos_emb,     eager_attention_forward, )   logger = logging.get_logger(__name__)   clas...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `ed_image`

Occurrences: 4

Context: ...ns and remain_images > 0:                         ed_image = input_tokens.index(image_token_id, st)         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `ed_video`

Occurrences: 4

Context: ...ns and remain_videos > 0:                         ed_video = input_tokens.index(video_token_id, st)         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ...elf.in_channels = config.in_channels         self.embed_dim = config.hidden_size          kernel_size = [self...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `embed_joint`

Occurrences: 4

Context: ..._embeds, deepstack_video_embeds):                 embed_joint = img_embed.new_zeros(visual_pos_masks.sum(), img...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.embed_tokens(input_ids)          if cache_position is None:   ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...encoder_decoder:             if model_kwargs.get("encoder_outputs") is None:                 raise ValueError("If `...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `expand_size`

Occurrences: 8

Context: ...pand_inputs_for_generation(         self,         expand_size: int = 1,         is_encoder_decoder: bool = Fals...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `fast_pos_embed_interpolate`

Occurrences: 2

Context: ...ngs.flatten(1)         return embeddings      def fast_pos_embed_interpolate(self, grid_thw):         grid_ts, grid_hs, grid_w...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `forward`

Occurrences: 12

Context: ... self.act_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_state):         return self.linear_f...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `frame_idx`

Occurrences: 2

Context: ...:].prod() // merge_length                     for frame_idx in range(video_grid_thw[index][0]):              ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `frame_seqlen`

Occurrences: 2

Context: ...       video_placeholder = ""                     frame_seqlen = video_grid_thw[index][1:].prod() // merge_lengt...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `frames_indices`

Occurrences: 1

Context: ...late_timestamps(                         metadata.frames_indices,                         metadata.fps,           ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `freq_table`

Occurrences: 3

Context: ...ax_hw = int(grid_thw[:, 1:].max().item())         freq_table = self.rotary_pos_emb(max_hw)  # (max_hw, dim // ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `freqs_t`

Occurrences: 3

Context: ... (bs, seq_len, head_dim // 2)         """         freqs_t = freqs[0]  # just overwrite the first dimension ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...      >>> model = Qwen3VLForConditionalGeneration.from_pretrained("Qwen/Qwen3-VL-8B-Instruct")         >>> processo...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `full_attention`

Occurrences: 1

Context: ...stance(attention_mask, dict) else attention_mask["full_attention"]             )             if attention_mask_ten...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...27,         hidden_size=1152,         hidden_act="gelu_pytorch_tanh",         intermediate_size=4304,         num_hea...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...pt"         )          >>> # Generate         >>> generated_ids = model.generate(**inputs, max_new_tokens=1024)  ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `generated_ids_trimmed`

Occurrences: 2

Context: ...nerate(**inputs, max_new_tokens=1024)         >>> generated_ids_trimmed = [out_ids[len(in_ids) :] for in_ids, out_ids in ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `get_image_features`

Occurrences: 3

Context: ...turn position_ids, mrope_position_deltas      def get_image_features(self, pixel_values: torch.FloatTensor, image_grid...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          image_mask = None         v...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...    eager_attention_forward, )   logger = logging.get_logger(__name__)   class Qwen3VLVisionConfig(PreTrainedC...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...ts_embeds.dtype)             image_mask, _ = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `get_rope_index`

Occurrences: 2

Context: ...xtModel._from_config(config.text_config)      def get_rope_index(         self,         input_ids: Optional[torch....

[View in documentation](modular_qwen3_vl.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...e:             past_seen_tokens = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `get_video_features`

Occurrences: 2

Context: ...urn image_embeds, deepstack_image_embeds      def get_video_features(         self, pixel_values_videos: torch.FloatTe...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...l_indexes))             ]         )          self.gradient_checkpointing = False      def rot_pos_emb(self, grid_thw: torc...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `grid_hs`

Occurrences: 4

Context: ...bed_interpolate(self, grid_thw):         grid_ts, grid_hs, grid_ws = grid_thw[:, 0], grid_thw[:, 1], grid_t...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `grid_thw`

Occurrences: 19

Context: ..._checkpointing = False      def rot_pos_emb(self, grid_thw: torch.Tensor) -> torch.Tensor:         merge_siz...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `grid_ts`

Occurrences: 3

Context: ...st_pos_embed_interpolate(self, grid_thw):         grid_ts, grid_hs, grid_ws = grid_thw[:, 0], grid_thw[:, 1...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `grid_ws`

Occurrences: 4

Context: ...polate(self, grid_thw):         grid_ts, grid_hs, grid_ws = grid_thw[:, 0], grid_thw[:, 1], grid_thw[:, 2] ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `h_idxs`

Occurrences: 4

Context: ... w in zip(grid_ts, grid_hs, grid_ws):             h_idxs = torch.linspace(0, self.num_grid_per_side - 1, h...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `h_idxs_ceil`

Occurrences: 2

Context: ...          w_idxs_floor = w_idxs.int()             h_idxs_ceil = (h_idxs.int() + 1).clip(max=self.num_grid_per_s...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `h_idxs_floor`

Occurrences: 3

Context: ...ce(0, self.num_grid_per_side - 1, w)              h_idxs_floor = h_idxs.int()             w_idxs_floor = w_idxs....

[View in documentation](modular_qwen3_vl.py_docs.md)

### `h_index`

Occurrences: 2

Context: ...rid_h * llm_grid_w).flatten()                     h_index = torch.arange(llm_grid_h).view(1, -1, 1).expand(...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `has_sliding_layers`

Occurrences: 1

Context: ...        super().__init__(config)         del self.has_sliding_layers      def _deepstack_process(         self, hidden...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...t is not specified, will default to `32`.         head_dim (`int`, *optional*, defaults to 128):            ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `hidden_act`

Occurrences: 8

Context: ...      depth=27,         hidden_size=1152,         hidden_act="gelu_pytorch_tanh",         intermediate_size=43...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.head_dim)          quer...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...__init__(         self,         depth=27,         hidden_size=1152,         hidden_act="gelu_pytorch_tanh",    ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_state):         return self.linear_fc2(self.act_fn(self...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `hidden_states`

Occurrences: 45

Context: ...ng_window      def forward(         self,         hidden_states: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `idx_list`

Occurrences: 3

Context: ...w[:, 2]         device = grid_thw.device          idx_list = [[] for _ in range(4)]         weight_list = [[...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `idx_tensor`

Occurrences: 2

Context: ...ight_list[i].extend(weights[i].tolist())          idx_tensor = torch.tensor(idx_list, dtype=torch.long, device...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `ignore_keys`

Occurrences: 1

Context: ...=rope_theta)         rope_config_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_embeds`

Occurrences: 9

Context: ...es = pixel_values.type(self.visual.dtype)         image_embeds, deepstack_image_embeds = self.visual(pixel_value...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_features`

Occurrences: 1

Context: ...          input_ids, inputs_embeds=inputs_embeds, image_features=image_embeds             )             inputs_emb...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_grid_thw`

Occurrences: 33

Context: ...t_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         video...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_index`

Occurrences: 5

Context: ...evice=input_ids.device,             )             image_index, video_index = 0, 0             attention_mask = ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ...     )         if images is not None:             image_inputs = self.image_processor(images=images, **output_kw...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_mask`

Occurrences: 12

Context: ...= self.get_input_embeddings()(input_ids)          image_mask = None         video_mask = None          if pixe...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_mask_joint`

Occurrences: 2

Context: ...         deepstack_visual_embeds = []             image_mask_joint = image_mask[visual_pos_masks]             video_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_nums`

Occurrences: 7

Context: ...input_ids[attention_mask[i] == 1]                 image_nums, video_nums = 0, 0                 vision_start_i...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ....decode`] for more information.     Args:         image_processor ([`Qwen2VLImageProcessor`], *optional*):         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The tensors corre...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...i in range(len(text)):                 while self.image_token in text[i]:                     num_image_tokens ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_token_id`

Occurrences: 10

Context: ...ect or dictionary of the vision backbone.         image_token_id (`int`, *optional*, defaults to 151655):         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...masking_utils import cr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             image_grid_thw = image_inputs["ima...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `img_embed`

Occurrences: 5

Context: ...nt = video_mask[visual_pos_masks]             for img_embed, vid_embed in zip(deepstack_image_embeds, deepsta...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `in_channels`

Occurrences: 6

Context: ...rmediate_size=4304,         num_heads=16,         in_channels=3,         patch_size=16,         spatial_merge_s...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `in_ids`

Occurrences: 2

Context: ...         >>> generated_ids_trimmed = [out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs.input_ids, ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )         if image...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `initializer_range`

Occurrences: 7

Context: ...    deepstack_visual_indexes=[8, 16, 24],         initializer_range=0.02,         **kwargs,     ):         super().__...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `input_ids`

Occurrences: 52

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `input_tokens`

Occurrences: 9

Context: ...n_tokens == video_token_id).sum()                 input_tokens = input_ids.tolist()                 llm_pos_ids_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `inputs`

Occurrences: 8

Context: ...3VLVisionBlock"]      def __init__(self, config, *inputs, **kwargs) -> None:         super().__init__(conf...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `inputs_embeds`

Occurrences: 42

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `inputs_ids`

Occurrences: 1

Context: ...okens that can be represented by the             `inputs_ids` passed when calling [`Qwen3VLModel`]         hid...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `intermediate_size`

Occurrences: 11

Context: ...,         hidden_act="gelu_pytorch_tanh",         intermediate_size=4304,         num_heads=16,         in_channels=3...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `intra_col`

Occurrences: 2

Context: ...ce=device)  # intra-block row offsets             intra_col = torch.arange(merge_size, device=device)  # intr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `intra_row`

Occurrences: 2

Context: ..., device=device)  # block col indices             intra_row = torch.arange(merge_size, device=device)  # intr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ...3VLTextRotaryEmbedding(LlamaRotaryEmbedding):     inv_freq: torch.Tensor  # fix linting for `register_buffer...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `inv_freq_expanded`

Occurrences: 2

Context: ......].expand(3, position_ids.shape[0], -1)         inv_freq_expanded = self.inv_freq[None, None, :, None].float().expa...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...all models). Only             relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *opti...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...      self,         expand_size: int = 1,         is_encoder_decoder: bool = False,         input_ids: Optional[torch....

[View in documentation](modular_qwen3_vl.py_docs.md)

### `is_floating_point`

Occurrences: 1

Context: ...s)                 if attention_mask_tensor.dtype.is_floating_point:                     attention_mask_tensor = atte...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 3

Context: ...t, TextInput from ...utils import auto_docstring, is_torchdynamo_compiling, logging from ...utils.generic import check_model...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...ion             dtype=grid_thw.dtype if torch.jit.is_tracing() else torch.int32,         )         cu_seqlens ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `k_norm`

Occurrences: 1

Context: ...shape)).transpose(1, 2)         key_states = self.k_norm(self.k_proj(hidden_states).view(hidden_shape)).tr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...spose(1, 2)         key_states = self.k_norm(self.k_proj(hidden_states).view(hidden_shape)).transpose(1, 2...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `kernel_size`

Occurrences: 4

Context: ...     self.embed_dim = config.hidden_size          kernel_size = [self.temporal_patch_size, self.patch_size, sel...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `key_states`

Occurrences: 6

Context: ...ates).view(hidden_shape)).transpose(1, 2)         key_states = self.k_norm(self.k_proj(hidden_states).view(hid...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `key_value`

Occurrences: 1

Context: ...efaults to 32):             This is the number of key_value heads that should be used to implement Grouped Qu...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...sionConfig, "text_config": Qwen3VLTextConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `language_model`

Occurrences: 2

Context: ...l._from_config(config.vision_config)         self.language_model = Qwen3VLTextModel._from_config(config.text_confi...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...      return BaseModelOutputWithPast(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `layer_idx`

Occurrences: 8

Context: ...    def __init__(self, config: Qwen3VLTextConfig, layer_idx: int):         super().__init__(config, layer_idx...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `layer_num`

Occurrences: 3

Context: ...         deepstack_feature_lists = []         for layer_num, blk in enumerate(self.blocks):             hidde...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...oder_layer in enumerate(self.layers):             layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `llm_grid_h`

Occurrences: 5

Context: ...    ed = ed_video                     llm_grid_t, llm_grid_h, llm_grid_w = (                         t.item(),...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `llm_grid_t`

Occurrences: 6

Context: ...                ed = ed_video                     llm_grid_t, llm_grid_h, llm_grid_w = (                      ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `llm_grid_w`

Occurrences: 5

Context: ...video                     llm_grid_t, llm_grid_h, llm_grid_w = (                         t.item(),            ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `llm_pos_ids_list`

Occurrences: 9

Context: ...input_tokens = input_ids.tolist()                 llm_pos_ids_list: list = []                 st = 0                ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `llm_positions`

Occurrences: 3

Context: ...w(1, -1).expand(3, -1) + st_idx)                  llm_positions = torch.cat(llm_pos_ids_list, dim=1).reshape(3, -...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `local_this`

Occurrences: 2

Context: ...    hidden_states = hidden_states.clone()         local_this = hidden_states[visual_pos_masks, :] + visual_emb...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...ong().cumsum(-1) - 1                 position_ids.masked_fill_(attention_mask == 0, 1)                 position_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(image_mask, image_embeds)          if pixel_value...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `max_hw`

Occurrences: 3

Context: ...    merge_size = self.spatial_merge_size          max_hw = int(grid_thw[:, 1:].max().item())         freq_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=1024)         >>> generated_ids_trimmed = [out_id...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...tion (function or string) in the decoder.         max_position_embeddings (`int`, *optional*, defaults to 128000):         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `max_position_ids`

Occurrences: 2

Context: ...-1, -1).to(attention_mask.device)                 max_position_ids = position_ids.max(0, keepdim=False)[0].max(-1, k...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `merge_length`

Occurrences: 4

Context: ...       if image_grid_thw is not None:             merge_length = self.image_processor.merge_size**2             ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `merge_size`

Occurrences: 26

Context: ... grid_thw: torch.Tensor) -> torch.Tensor:         merge_size = self.spatial_merge_size          max_hw = int(g...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `merged_h`

Occurrences: 4

Context: ...um_frames, height, width in grid_thw:             merged_h, merged_w = height // merge_size, width // merge_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `merged_w`

Occurrences: 4

Context: ... height, width in grid_thw:             merged_h, merged_w = height // merge_size, width // merge_size      ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `model_kwargs`

Occurrences: 13

Context: ...ids: Optional[torch.LongTensor] = None,         **model_kwargs,     ) -> tuple[torch.LongTensor, dict[str, Any]]...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `model_type`

Occurrences: 3

Context: ... class Qwen3VLVisionConfig(PreTrainedConfig):     model_type = "qwen3_vl"     base_config_key = "vision_config...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_outp...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `modeling_llama`

Occurrences: 1

Context: ...rom ...video_utils import VideoInput from ..llama.modeling_llama import LlamaRotaryEmbedding from ..qwen2_5_vl.mod...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_outputs import BaseModelOutputWithPast from ...modeling_r...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...ng_outputs import BaseModelOutputWithPast from ...modeling_rope_utils import RopeParameters, dynamic_rope_update, rope_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...onfig_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCTIONS from ...processing...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `mrope_interleaved`

Occurrences: 1

Context: ...g_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          super().__init__(tie_word_embeddings=...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `mrope_position_deltas`

Occurrences: 8

Context: ...en_id = self.config.vision_start_token_id         mrope_position_deltas = []         if input_ids is not None and (image_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `mrope_section`

Occurrences: 7

Context: ...       rope_config_validation(self, ignore_keys={"mrope_section", "mrope_interleaved"})          super().__init__...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...s = torch.diff(torch.cat([-video_boundary_indices.new_ones(1), video_boundary_indices]))              def _r...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ..._embeds):                 embed_joint = img_embed.new_zeros(visual_pos_masks.sum(), img_embed.shape[-1]).to(i...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...dim, ..., idx]         return freqs_t      @torch.no_grad()     @dynamic_rope_update  # power user: used wi...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size)`):                 The t...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_frames`

Occurrences: 3

Context: ...g, device=device)          offset = 0         for num_frames, height, width in grid_thw:             merged_h,...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_grid_per_side`

Occurrences: 7

Context: ...tion_embeddings, config.hidden_size)         self.num_grid_per_side = int(config.num_position_embeddings**0.5)       ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...ch_tanh",         intermediate_size=4304,         num_heads=16,         in_channels=3,         patch_size=16,...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_hidden_layers`

Occurrences: 4

Context: ...    Dimension of the MLP representations.         num_hidden_layers (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_image_tokens`

Occurrences: 2

Context: ... self.image_token in text[i]:                     num_image_tokens = image_grid_thw[index].prod() // merge_length   ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_images`

Occurrences: 4

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_images_or_videos`

Occurrences: 1

Context: ....             grid_thw (`torch.Tensor` of shape `(num_images_or_videos, 3)`):                 The temporal, height and w...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_key_value_heads`

Occurrences: 8

Context: ...tention layer in the Transformer encoder.         num_key_value_heads (`int`, *optional*, defaults to 32):             ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...   The deepstack visual embeddings. The shape is (num_layers, visual_seqlen, embed_dim).             The featu...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_position_embeddings`

Occurrences: 5

Context: ...tch_size=2,         out_hidden_size=3584,         num_position_embeddings=2304,         deepstack_visual_indexes=[8, 16, 24...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_tokens`

Occurrences: 3

Context: ...oords = coords.repeat(num_frames, 1)              num_tokens = coords.shape[0]             pos_ids[offset : of...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `num_videos`

Occurrences: 3

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...e from typing import Any, Optional, Union  import numpy as np import torch import torch.nn as nn import t...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `o_proj`

Occurrences: 1

Context: ...hape, -1).contiguous()         attn_output = self.o_proj(attn_output)         return attn_output, attn_wei...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...k is None:                 attention_mask = torch.ones_like(total_input_ids)             position_ids = torch...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `out_hidden_size`

Occurrences: 4

Context: ...ge_size=2,         temporal_patch_size=2,         out_hidden_size=3584,         num_position_embeddings=2304,      ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...tokens=1024)         >>> generated_ids_trimmed = [out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs....

[View in documentation](modular_qwen3_vl.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ... when `videos` is not `None`.         """         output_kwargs = self._merge_kwargs(             Qwen3VLProcesso...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...zip(inputs.input_ids, generated_ids)]         >>> output_text = processor.batch_decode(generated_ids_trimmed, s...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `past_key_values`

Occurrences: 33

Context: ...VLTextConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         text_c...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...)          if cache_position is None:             past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...erge_size * self.spatial_merge_size          self.patch_embed = Qwen3VLVisionPatchEmbed(             config=con...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `patch_pos_embeds`

Occurrences: 6

Context: ...r).to(device) * weight_tensor[:, :, None]         patch_pos_embeds = pos_embeds[0] + pos_embeds[1] + pos_embeds[2] +...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `patch_pos_embeds_permute`

Occurrences: 3

Context: ... * w for h, w in zip(grid_hs, grid_ws)])          patch_pos_embeds_permute = []         merge_size = self.config.spatial_mer...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...     num_heads=16,         in_channels=3,         patch_size=16,         spatial_merge_size=2,         tempora...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `pixel_values`

Occurrences: 20

Context: ...position_deltas      def get_image_features(self, pixel_values: torch.FloatTensor, image_grid_thw: Optional[torc...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `pixel_values_videos`

Occurrences: 17

Context: ...embeds      def get_video_features(         self, pixel_values_videos: torch.FloatTensor, video_grid_thw: Optional[torc...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `pos_embed`

Occurrences: 9

Context: ...           config=config,         )          self.pos_embed = nn.Embedding(config.num_position_embeddings, co...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `pos_embeds`

Occurrences: 7

Context: ...lf.pos_embed.weight.dtype, device=device)         pos_embeds = self.pos_embed(idx_tensor).to(device) * weight_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `pos_ids`

Occurrences: 3

Context: ...torch.prod(grid_thw, dim=1).sum().item())         pos_ids = torch.empty((total_tokens, 2), dtype=torch.long...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `position_embeddings`

Occurrences: 11

Context: ...elf,         hidden_states: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         atten...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `position_ids`

Occurrences: 57

Context: ...ypes (e.g. dynamic rope)     def forward(self, x, position_ids):         # In contrast to other models, Qwen3VL ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `position_ids_expanded`

Occurrences: 2

Context: ...).expand(3, position_ids.shape[1], -1, 1)         position_ids_expanded = position_ids[:, :, None, :].float()  # shape (3...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `prefill_compiled_stage`

Occurrences: 2

Context: ...urrently cannot do asssisted decoding             prefill_compiled_stage = is_torchdynamo_compiling() and (               ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `prefill_noncompiled_stage`

Occurrences: 2

Context: ...s_embeds.shape[1] != 1)             )             prefill_noncompiled_stage = not is_torchdynamo_compiling() and (           ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...pe_deltas=outputs.rope_deltas,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ling_utils import ALL_ATTENTION_FUNCTIONS from ...processing_utils import ProcessingKwargs, Unpack from ...tokenizat...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `q_norm`

Occurrences: 1

Context: ..., -1, self.head_dim)          query_states = self.q_norm(self.q_proj(hidden_states).view(hidden_shape)).tr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...ead_dim)          query_states = self.q_norm(self.q_proj(hidden_states).view(hidden_shape)).transpose(1, 2...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...hape = (*input_shape, -1, self.head_dim)          query_states = self.q_norm(self.q_proj(hidden_states).view(hid...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...):     inv_freq: torch.Tensor  # fix linting for `register_buffer`      def __init__(self, config: Qwen3VLTextConfi...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `remain_images`

Occurrences: 3

Context: ... list = []                 st = 0                 remain_images, remain_videos = image_nums, video_nums          ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `remain_videos`

Occurrences: 3

Context: ...            st = 0                 remain_images, remain_videos = image_nums, video_nums                 for _ in...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `repeat_args`

Occurrences: 2

Context: ...samples = torch.split(x, lengths)                 repeat_args = [repeat_times] + [1] * (x.dim() - 1)           ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `repeat_interleave`

Occurrences: 5

Context: ...emb.cos(), emb.sin())          cu_seqlens = torch.repeat_interleave(grid_thw[:, 1] * grid_thw[:, 2], grid_thw[:, 0])....

[View in documentation](modular_qwen3_vl.py_docs.md)

### `repeat_times`

Occurrences: 6

Context: ...       def _repeat_interleave_samples(x, lengths, repeat_times):                 samples = torch.split(x, length...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...          add_generation_prompt=True,             return_dict=True,             return_tensors="pt"         )  ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `return_metadata`

Occurrences: 2

Context: ...ds": False,         },         "videos_kwargs": {"return_metadata": True},     }   class Qwen3VLProcessor(Qwen2VLPr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...     "return_token_type_ids": False,             "return_mm_token_type_ids": False,         },         "videos_kwargs": {"re...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...t=True,             return_dict=True,             return_tensors="pt"         )          >>> # Generate         >>...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...gs": {             "padding": False,             "return_token_type_ids": False,             "return_mm_token_type_ids": ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `rms_norm_eps`

Occurrences: 4

Context: ...zer for initializing all weight matrices.         rms_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `rope_config_validation`

Occurrences: 2

Context: ...utils import RopeParameters, dynamic_rope_update, rope_config_validation, standardize_rope_params from ...modeling_utils i...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `rope_deltas`

Occurrences: 10

Context: ...piled_stage or prefill_noncompiled_stage) or self.rope_deltas is None:                 position_ids, rope_delta...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `rope_parameters`

Occurrences: 6

Context: ...nd output word embeddings should be tied.         rope_parameters (`RopeParameters`, *optional*):             Dicti...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `rope_scaling`

Occurrences: 4

Context: ...dropout = attention_dropout         # Try to set `rope_scaling` if available, otherwise use `rope_parameters`   ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `rope_theta`

Occurrences: 5

Context: ...ictionaty should contain             a value for `rope_theta` and optionally parameters used for scaling in ca...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `rot_pos_emb`

Occurrences: 2

Context: ...     self.gradient_checkpointing = False      def rot_pos_emb(self, grid_thw: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `rotary_emb`

Occurrences: 1

Context: ...decoder layers         position_embeddings = self.rotary_emb(hidden_states, position_ids)          # decoder l...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `rotary_pos_emb`

Occurrences: 7

Context: ...nfig.hidden_size // config.num_heads         self.rotary_pos_emb = Qwen3VLVisionRotaryEmbedding(head_dim // 2)    ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `row_idx`

Occurrences: 4

Context: ...  # Compute full-resolution positions             row_idx = block_rows[:, None, None, None] * merge_size + ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `second_per_grid_ts`

Occurrences: 1

Context: ... Overwritten -- Qwen3VL use timestamps and remove second_per_grid_ts         # Support for expanding tensors without a...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ... continuity.         args:             x: (3, bs, seq_len, head_dim // 2)             mrope_section: (3,)  ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ...ids             else:                 batch_size, seq_length, _ = inputs_embeds.shape                 delta = ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `seqlen_images`

Occurrences: 1

Context: ...o_grid_thw         # pixel_values.shape[0] is sum(seqlen_images for samples)         # image_grid_thw.shape[0] is...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...t = processor.batch_decode(generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `sliding_window`

Occurrences: 1

Context: ...er().__init__(config, layer_idx)         del self.sliding_window      def forward(         self,         hidden_st...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `spatial_merge_size`

Occurrences: 15

Context: ...    in_channels=3,         patch_size=16,         spatial_merge_size=2,         temporal_patch_size=2,         out_hid...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `spatial_merge_unit`

Occurrences: 1

Context: ... self.patch_size = config.patch_size         self.spatial_merge_unit = self.spatial_merge_size * self.spatial_merge_si...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `split_sizes`

Occurrences: 2

Context: ...al(pixel_values, grid_thw=image_grid_thw)         split_sizes = (image_grid_thw.prod(-1) // self.visual.spatial...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `st_idx`

Occurrences: 5

Context: ...          text_len = ed - st                      st_idx = llm_pos_ids_list[-1].max() + 1 if len(llm_pos_i...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `standardize_rope_params`

Occurrences: 2

Context: ...ers, dynamic_rope_update, rope_config_validation, standardize_rope_params from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `sub_configs`

Occurrences: 5

Context: ...onfig     ```"""      model_type = "qwen3_vl"     sub_configs = {"vision_config": Qwen3VLVisionConfig, "text_co...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `t_index`

Occurrences: 3

Context: ...1).expand(3, -1) + st_idx)                      # t_index is always 0 because llm_grid_t is always 1 (we us...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `temporal_patch_size`

Occurrences: 6

Context: ...ch_size=16,         spatial_merge_size=2,         temporal_patch_size=2,         out_hidden_size=3584,         num_posi...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...{**text_inputs, **image_inputs, **videos_inputs}, tensor_type=return_tensors)      def _calculate_timestamps(se...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `text_config`

Occurrences: 13

Context: ...del_type = "qwen3_vl_text"     base_config_key = "text_config"      def __init__(         self,         vocab_s...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ...s"].pop("return_mm_token_type_ids", None)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `text_len`

Occurrences: 5

Context: ...e_size,                     )                     text_len = ed - st                      st_idx = llm_pos_i...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `text_position_ids`

Occurrences: 4

Context: ... == 3 and position_ids.shape[0] == 4:             text_position_ids = position_ids[0]             position_ids = posi...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `tie_word_embeddings`

Occurrences: 8

Context: ...    relevant if `config.is_decoder=True`.         tie_word_embeddings (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...ing_utils import ProcessingKwargs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...(             Qwen3VLProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `torch`

Occurrences: 143

Context: ...t Any, Optional, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional as F  from ...ac...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...y as np import torch import torch.nn as nn import torch.nn.functional as F  from ...activations import ACT2FN from ...c...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `total_input_ids`

Occurrences: 5

Context: ... None or video_grid_thw is not None):             total_input_ids = input_ids             if attention_mask is None...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `total_tokens`

Occurrences: 2

Context: ...// 2)         device = freq_table.device          total_tokens = int(torch.prod(grid_thw, dim=1).sum().item())  ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...ention probabilities.      ```python     >>> from transformers import Qwen3VLTextModel, Qwen3VLTextConfig      >...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.         rms...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...lon used by the rms normalization layers.         use_cache (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `use_postshuffle_norm`

Occurrences: 7

Context: ...  def __init__(self, config: Qwen3VLVisionConfig, use_postshuffle_norm=False) -> None:         super().__init__()       ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...ape)).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).transpose(1, 2)...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `value_states`

Occurrences: 4

Context: ...ates).view(hidden_shape)).transpose(1, 2)         value_states = self.v_proj(hidden_states).view(hidden_shape).t...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vid_embed`

Occurrences: 2

Context: ...mask[visual_pos_masks]             for img_embed, vid_embed in zip(deepstack_image_embeds, deepstack_video_em...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_boundary_indices`

Occurrences: 4

Context: ...daries in cumulative_frame_counts                 video_boundary_indices = torch.searchsorted(cumulative_frame_counts, cum...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_embeds`

Occurrences: 5

Context: ...  if pixel_values_videos is not None:             video_embeds, deepstack_video_embeds = self.get_video_features...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_features`

Occurrences: 1

Context: ...          input_ids, inputs_embeds=inputs_embeds, video_features=video_embeds             )             inputs_emb...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_fps`

Occurrences: 2

Context: ...amps(self, indices: Union[list[int], np.ndarray], video_fps: float, merge_size: int = 2):         if not isin...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_grid_thw`

Occurrences: 41

Context: ...d_thw: Optional[torch.LongTensor] = None,         video_grid_thw: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_index`

Occurrences: 5

Context: ...ds.device,             )             image_index, video_index = 0, 0             attention_mask = attention_mas...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_mask`

Occurrences: 12

Context: ...s()(input_ids)          image_mask = None         video_mask = None          if pixel_values is not None:     ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_mask_joint`

Occurrences: 2

Context: ..._joint = image_mask[visual_pos_masks]             video_mask_joint = video_mask[visual_pos_masks]             for im...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_metadata`

Occurrences: 7

Context: ...ot kwargs.get("return_metadata"):                 video_metadata = videos_inputs.pop("video_metadata")            ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_nums`

Occurrences: 13

Context: ...tention_mask[i] == 1]                 image_nums, video_nums = 0, 0                 vision_start_indices = tor...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_placeholder`

Occurrences: 5

Context: ..._size,                     )                      video_placeholder = ""                     frame_seqlen = video_gri...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_processor`

Occurrences: 6

Context: ...       The tokenizer is a required input.         video_processor ([`Qwen3VLVideoProcessor`], *optional*):         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_token`

Occurrences: 5

Context: ...i in range(len(text)):                 while self.video_token in text[i]:                     metadata = video_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_token_id`

Occurrences: 9

Context: ...e token index to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 151656):         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `video_utils`

Occurrences: 1

Context: .....utils.generic import check_model_inputs from ...video_utils import VideoInput from ..llama.modeling_llama imp...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `videos_inputs`

Occurrences: 6

Context: ... None          if videos is not None:             videos_inputs = self.video_processor(videos=videos, **output_kw...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `videos_kwargs`

Occurrences: 2

Context: ...rn_mm_token_type_ids": False,         },         "videos_kwargs": {"return_metadata": True},     }   class Qwen3V...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vision_config`

Occurrences: 13

Context: ...   model_type = "qwen3_vl"     base_config_key = "vision_config"      def __init__(         self,         depth=2...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vision_end`

Occurrences: 3

Context: ...perate videos, like <t1> <vision_start> <frame1> <vision_end> <t2> <vision_start> <frame2> <vision_end>, the v...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vision_end_token`

Occurrences: 7

Context: ...kenizer.vision_start_token         )         self.vision_end_token = (             "<|vision_end|>" if not hasattr(t...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vision_end_token_id`

Occurrences: 7

Context: ...t token index to encode the image prompt.         vision_end_token_id (`int`, *optional*, defaults to 151653):         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vision_infos`

Occurrences: 2

Context: ...pare the vision inputs, this method forwards the `vision_infos` and `kwrags` arguments to         Qwen2VLImagePr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vision_start`

Occurrences: 5

Context: ... we use timestamps to seperate videos, like <t1> <vision_start> <frame1> <vision_end> <t2> <vision_start> <frame...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vision_start_indices`

Occurrences: 2

Context: ...    image_nums, video_nums = 0, 0                 vision_start_indices = torch.argwhere(input_ids == vision_start_token_...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vision_start_token`

Occurrences: 7

Context: ..._processor, chat_template, **kwargs)         self.vision_start_token = (             "<|vision_start|>" if not hasattr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vision_start_token_id`

Occurrences: 10

Context: ...o token index to encode the image prompt.         vision_start_token_id (`int`, *optional*, defaults to 151652):         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vision_tokens`

Occurrences: 3

Context: ...vision_start_token_id).squeeze(1)                 vision_tokens = input_ids[vision_start_indices + 1]            ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `visual_embeds`

Occurrences: 4

Context: ...es: torch.Tensor, visual_pos_masks: torch.Tensor, visual_embeds: torch.Tensor     ):         visual_pos_masks = v...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `visual_keys`

Occurrences: 2

Context: ...          return input_ids, model_kwargs          visual_keys = ["pixel_values", "image_grid_thw", "pixel_value...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `visual_pos_masks`

Occurrences: 18

Context: ...ocess(         self, hidden_states: torch.Tensor, visual_pos_masks: torch.Tensor, visual_embeds: torch.Tensor     ):...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `visual_seqlen`

Occurrences: 1

Context: ...tack visual embeddings. The shape is (num_layers, visual_seqlen, embed_dim).             The feature is extracted...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...Config`] for more information.      Args:         vocab_size (`int`, *optional*, defaults to 151936):         ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `w_idxs`

Occurrences: 4

Context: ...ace(0, self.num_grid_per_side - 1, h)             w_idxs = torch.linspace(0, self.num_grid_per_side - 1, w...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `w_idxs_ceil`

Occurrences: 3

Context: ....clip(max=self.num_grid_per_side - 1)             w_idxs_ceil = (w_idxs.int() + 1).clip(max=self.num_grid_per_s...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `w_idxs_floor`

Occurrences: 4

Context: ...          h_idxs_floor = h_idxs.int()             w_idxs_floor = w_idxs.int()             h_idxs_ceil = (h_idxs....

[View in documentation](modular_qwen3_vl.py_docs.md)

### `w_index`

Occurrences: 2

Context: ..._t, -1, llm_grid_w).flatten()                     w_index = torch.arange(llm_grid_w).view(1, 1, -1).expand(...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...adata.fps is None:                         logger.warning_once(                             "Qwen3VL requires fr...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `weight_list`

Occurrences: 3

Context: ...        idx_list = [[] for _ in range(4)]         weight_list = [[] for _ in range(4)]          for t, h, w in ...

[View in documentation](modular_qwen3_vl.py_docs.md)

### `weight_tensor`

Occurrences: 2

Context: ...dx_list, dtype=torch.long, device=device)         weight_tensor = torch.tensor(weight_list, dtype=self.pos_embed....

[View in documentation](modular_qwen3_vl.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](modular_qwen3_vl.py_docs.md)

