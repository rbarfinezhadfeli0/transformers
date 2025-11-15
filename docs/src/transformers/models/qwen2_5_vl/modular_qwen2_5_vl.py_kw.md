# Keywords: modular_qwen2_5_vl.py

**File**: `src/transformers/models/qwen2_5_vl/modular_qwen2_5_vl.py`
**Keywords extracted**: 288

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...port Qwen2VLProcessor  from ...activations import ACT2FN from ...cache_utils import Cache from ...configur...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoProcessor, Qwen2_5_VLForConditionalGeneration          >>> ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `BatchFeature`

Occurrences: 5

Context: ...nedConfig from ...feature_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...mod...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `FloatTensor`

Occurrences: 4

Context: ...he] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...processing_utils import MultiModalData, P...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ding=utf-8 # Copyright 2025 The Qwen Team and The HuggingFace Inc. team. All rights reserved. # # This code is ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...ls import BatchFeature from ...image_utils import ImageInput from ...modeling_flash_attention_utils import is_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `LongTensor`

Occurrences: 27

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.L...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...mbedding(head_dim // 2)          self.blocks = nn.ModuleList([Qwen2_5_VLVisionBlock(config) for _ in range(con...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `MultiModalData`

Occurrences: 4

Context: ...heckpointingLayer from ...processing_utils import MultiModalData, ProcessingKwargs, Unpack from ...tokenization_ut...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `NumPy`

Occurrences: 3

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Optional`

Occurrences: 42

Context: ..."PyTorch Qwen2.5-VL model."""  from typing import Optional, Union  import numpy as np import torch import to...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `PatchEmbed`

Occurrences: 2

Context: ...rs.models.qwen2_vl.modeling_qwen2_vl import (     PatchEmbed,     PatchMerger,     Qwen2RMSNorm,     Qwen2VLCa...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `PatchMerger`

Occurrences: 2

Context: ...vl.modeling_qwen2_vl import (     PatchEmbed,     PatchMerger,     Qwen2RMSNorm,     Qwen2VLCausalLMOutputWithP...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...gs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging from ...v...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeat...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...r from ...processing_utils import MultiModalData, ProcessingKwargs, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch Qwen2.5-VL model."""  from typing import Optional...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2VLConfig`

Occurrences: 2

Context: ...ers.models.qwen2_vl.configuration_qwen2_vl import Qwen2VLConfig, Qwen2VLTextConfig from transformers.models.qwen2...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2VLProcessor`

Occurrences: 2

Context: ...ormers.models.qwen2_vl.processing_qwen2_vl import Qwen2VLProcessor  from ...activations import ACT2FN from ...cache_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLCausalLMOutputWithPast`

Occurrences: 3

Context: ...put if return_dict else output.to_tuple()   class Qwen2_5_VLCausalLMOutputWithPast(Qwen2VLCausalLMOutputWithPast):     pass   class ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLConfig`

Occurrences: 3

Context: ...nfig):     model_type = "qwen2_5_vl_text"   class Qwen2_5_VLConfig(Qwen2VLConfig):     model_type = "qwen2_5_vl"    ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLForConditionalGeneration`

Occurrences: 4

Context: ...(Qwen2VLCausalLMOutputWithPast):     pass   class Qwen2_5_VLForConditionalGeneration(Qwen2VLForConditionalGeneration):     # Reference...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLMLP`

Occurrences: 2

Context: ...fig, "text_config": Qwen2_5_VLTextConfig}   class Qwen2_5_VLMLP(nn.Module):     def __init__(self, config, bias: ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLModel`

Occurrences: 2

Context: ...ast(Qwen2VLModelOutputWithPast):     pass   class Qwen2_5_VLModel(Qwen2VLModel):     config: Qwen2_5_VLConfig     b...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLModelOutputWithPast`

Occurrences: 3

Context: ...indices, :]          return hidden_states   class Qwen2_5_VLModelOutputWithPast(Qwen2VLModelOutputWithPast):     pass   class Qwe...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLPatchMerger`

Occurrences: 2

Context: ...mbedding(VisionRotaryEmbedding):     pass   class Qwen2_5_VLPatchMerger(PatchMerger):     def __init__(self, dim: int, co...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLPreTrainedModel`

Occurrences: 3

Context: ...den_states))         return hidden_states   class Qwen2_5_VLPreTrainedModel(Qwen2VLPreTrainedModel):     pass   class Qwen2_5...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLProcessor`

Occurrences: 5

Context: ...kwargs": {"return_metadata": True},     }   class Qwen2_5_VLProcessor(Qwen2VLProcessor):     r"""     Constructs a Qwen...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLProcessorKwargs`

Occurrences: 5

Context: ...eos"] = None          return model_inputs   class Qwen2_5_VLProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLTextConfig`

Occurrences: 3

Context: ...elf.initializer_range = initializer_range   class Qwen2_5_VLTextConfig(Qwen2VLTextConfig):     model_type = "qwen2_5_vl_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLVisionAttention`

Occurrences: 2

Context: ...n_q = Qwen2RMSNorm(context_dim, eps=1e-6)   class Qwen2_5_VLVisionAttention(VisionAttention):     def __init__(self, config: ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLVisionBlock`

Occurrences: 4

Context: ...ig)         self.dim = config.hidden_size   class Qwen2_5_VLVisionBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VLVisionConfig`

Occurrences: 4

Context: ...s   logger = logging.get_logger(__name__)   class Qwen2_5_VLVisionConfig(PreTrainedConfig):     model_type = "qwen2_5_vl" ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VisionPatchEmbed`

Occurrences: 2

Context: ...den_state)) * self.up_proj(hidden_state))   class Qwen2_5_VisionPatchEmbed(PatchEmbed):     pass   class Qwen2_5_VisionRotar...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VisionRotaryEmbedding`

Occurrences: 2

Context: ..._5_VisionPatchEmbed(PatchEmbed):     pass   class Qwen2_5_VisionRotaryEmbedding(VisionRotaryEmbedding):     pass   class Qwen2_5_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `Qwen2_5_VisionTransformerPretrainedModel`

Occurrences: 2

Context: ...edModel(Qwen2VLPreTrainedModel):     pass   class Qwen2_5_VisionTransformerPretrainedModel(Qwen2_5_VLPreTrainedModel):     config: Qwen2_5_V...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `TensorType`

Occurrences: 1

Context: ...ed.             return_tensors (`str` or [`~utils.TensorType`], *optional*):                 If set, will retu...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging from ...video_utils ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `TransformersKwargs`

Occurrences: 3

Context: ...elOutputWithPast,     Qwen2VLPreTrainedModel,     TransformersKwargs,     VisionAttention,     VisionRotaryEmbedding, ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...p in fps]             else:                 raise ValueError(                     f"The length of fps ({len(fp...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `VideoInput`

Occurrences: 2

Context: .....utils import logging from ...video_utils import VideoInput   if is_flash_attn_available():     pass   logger...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `VisionAttention`

Occurrences: 2

Context: ...en2VLPreTrainedModel,     TransformersKwargs,     VisionAttention,     VisionRotaryEmbedding, ) from transformers.m...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `VisionRotaryEmbedding`

Occurrences: 2

Context: ...     TransformersKwargs,     VisionAttention,     VisionRotaryEmbedding, ) from transformers.models.qwen2_vl.processing_q...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...kenizerFast`]. See the     [`~Qwen2_5_VLProcessor.__call__`] and [`~Qwen2_5_VLProcessor.decode`] for more in...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...l"     base_config_key = "vision_config"      def __init__(         self,         depth=32,         hidden_s...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `_get_num_multimodal_tokens`

Occurrences: 1

Context: ...eos_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_tokens(self, image_sizes=None, video_sizes=None, **kwarg...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `accepts_loss_kwargs`

Occurrences: 2

Context: ...]     # Reference: fix gemma3 grad acc #37208     accepts_loss_kwargs = False      def __init__(self, config):         ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...e_size, self.hidden_size, bias=bias)         self.act_fn = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ... messages,             tokenize=True,             add_generation_prompt=True,             return_dict=True,             r...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...      }         ]          >>> inputs = processor.apply_chat_template(             messages,             tokenize=True,...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `as_tensor`

Occurrences: 1

Context: ...ce.                     second_per_grid_t = torch.as_tensor(                         second_per_grid_t, dtype...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `attention_mask`

Occurrences: 29

Context: ...r_grid_ts: Optional[torch.Tensor] = None,         attention_mask: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...eckpointingLayer):     def __init__(self, config, attn_implementation: str = "sdpa") -> None:         super().__init__(...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ...TrainedConfig):     model_type = "qwen2_5_vl"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...l(Qwen2VLModel):     config: Qwen2_5_VLConfig     base_model_prefix = ""     _no_split_modules = ["Qwen2_5_VLDecoderL...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...nerated_ids)]         >>> output_text = processor.batch_decode(generated_ids_trimmed, skip_special_tokens=True, ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of i...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `cache_position`

Occurrences: 16

Context: ...eltas: Optional[torch.LongTensor] = None,         cache_position: Optional[torch.LongTensor] = None,         secon...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...cessor  from ...activations import ACT2FN from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ... The video processor is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...(generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         >>> print(output_text)         ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...t ACT2FN from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...feature_extractio...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `context_dim`

Occurrences: 4

Context: ...er(PatchMerger):     def __init__(self, dim: int, context_dim: int, spatial_merge_size: int = 2) -> None:      ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `cu_seqlens`

Occurrences: 8

Context: ...elf,         hidden_states: torch.Tensor,         cu_seqlens: torch.Tensor,         rotary_pos_emb: Optional[t...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `cu_seqlens_now`

Occurrences: 3

Context: ...um in self.fullatt_block_indexes:                 cu_seqlens_now = cu_seqlens             else:                 cu...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `cu_seqlens_q`

Occurrences: 2

Context: ...owing factors:             #  - FA2 requires that cu_seqlens_q must have dtype int32             #  - torch.onnx...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `cu_seqlens_tmp`

Occurrences: 2

Context: ...x.append(index_new + window_index_id)             cu_seqlens_tmp = seqlens.cumsum(0) * self.spatial_merge_unit + c...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `cu_window_seqlens`

Occurrences: 10

Context: ...rid_thw):         window_index: list = []         cu_window_seqlens: list = [0]         window_index_id = 0         v...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ..., self.intermediate_size, bias=bias)         self.down_proj = nn.Linear(self.intermediate_size, self.hidden_s...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `ed_image`

Occurrences: 4

Context: ...ns and remain_images > 0:                         ed_image = input_tokens.index(image_token_id, st)         ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `ed_video`

Occurrences: 4

Context: ...ns and remain_videos > 0:                         ed_video = input_tokens.index(video_token_id, st)         ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...      in_channels=config.in_channels,             embed_dim=config.hidden_size,         )          head_dim =...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...          vision_positions = position_ids + delta.expand_as(position_ids)              # Concatenate "text + ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `expanded_range`

Occurrences: 2

Context: ...range(llm_grid_t).view(-1, 1)                     expanded_range = range_tensor.expand(-1, llm_grid_h * llm_grid_w...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeature from ...image_utils import Im...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `forward`

Occurrences: 6

Context: ... self.act_fn = ACT2FN[config.hidden_act]      def forward(self, hidden_state):         return self.down_pro...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...   >>> model = Qwen2_5_VLForConditionalGeneration.from_pretrained("Qwen/Qwen2.5-VL-7B-Instruct")         >>> proces...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `fullatt_block_indexes`

Occurrences: 6

Context: ...w_size=112,         out_hidden_size=3584,         fullatt_block_indexes=[7, 15, 23, 31],         initializer_range=0.02, ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `gate_proj`

Occurrences: 2

Context: ...iate_size = config.intermediate_size         self.gate_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...pt"         )          >>> # Generate         >>> generated_ids = model.generate(**inputs, max_new_tokens=1024)  ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `generated_ids_trimmed`

Occurrences: 2

Context: ...nerate(**inputs, max_new_tokens=1024)         >>> generated_ids_trimmed = [out_ids[len(in_ids) :] for in_ids, out_ids in ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `get_image_features`

Occurrences: 1

Context: ...lues is not None:             image_embeds = self.get_image_features(pixel_values, image_grid_thw)             image_e...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          if pixel_values is not None...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ash_attn_available():     pass   logger = logging.get_logger(__name__)   class Qwen2_5_VLVisionConfig(PreTrain...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `get_number_of_image_patches`

Occurrences: 1

Context: ..._patches = [                 self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for i...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `get_number_of_video_patches`

Occurrences: 1

Context: ..._patches = [                 self.video_processor.get_number_of_video_patches(*video_size, videos_kwargs)                 for v...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...ts_embeds.dtype)             image_mask, _ = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `get_rope_index`

Occurrences: 3

Context: ...Model._from_config(config.vision_config)      def get_rope_index(         self,         input_ids: Optional[torch....

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `get_video_features`

Occurrences: 1

Context: ...deos is not None:             video_embeds = self.get_video_features(pixel_values_videos, video_grid_thw)             ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `get_window_index`

Occurrences: 2

Context: ...flatten(1)         return rotary_pos_emb      def get_window_index(self, grid_thw):         window_index: list = [] ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...config.spatial_merge_size,         )         self.gradient_checkpointing = False      def rot_pos_emb(self, grid_thw):    ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `grid_h`

Occurrences: 2

Context: ...erge_size // self.patch_size          for grid_t, grid_h, grid_w in grid_thw:             llm_grid_h, llm_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `grid_t`

Occurrences: 6

Context: ...patial_merge_size // self.patch_size          for grid_t, grid_h, grid_w in grid_thw:             llm_grid...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `grid_thw`

Occurrences: 15

Context: ..._checkpointing = False      def rot_pos_emb(self, grid_thw):         pos_ids = []         for t, h, w in gri...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `grid_w`

Occurrences: 2

Context: ...e // self.patch_size          for grid_t, grid_h, grid_w in grid_thw:             llm_grid_h, llm_grid_w =...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `h_index`

Occurrences: 2

Context: ...= time_tensor_long.flatten()                      h_index = torch.arange(llm_grid_h).view(1, -1, 1).expand(...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `head_dim`

Occurrences: 2

Context: ... embed_dim=config.hidden_size,         )          head_dim = config.hidden_size // config.num_heads         ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...      depth=32,         hidden_size=3584,         hidden_act="silu",         intermediate_size=3420,         n...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `hidden_size`

Occurrences: 15

Context: ...__init__(         self,         depth=32,         hidden_size=3584,         hidden_act="silu",         intermed...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `hidden_state`

Occurrences: 3

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_state):         return self.down_proj(self.act_fn(self....

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `hidden_states`

Occurrences: 34

Context: ...ias=True)      def forward(         self,         hidden_states: torch.Tensor,         cu_seqlens: torch.Tensor, ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `hpos_ids`

Occurrences: 8

Context: ...= []         for t, h, w in grid_thw:             hpos_ids = torch.arange(h).unsqueeze(1).expand(-1, w)     ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_embeds`

Occurrences: 5

Context: ...         if pixel_values is not None:             image_embeds = self.get_image_features(pixel_values, image_gri...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_features`

Occurrences: 1

Context: ...          input_ids, inputs_embeds=inputs_embeds, image_features=image_embeds             )             inputs_emb...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_grid_thw`

Occurrences: 23

Context: ...t_ids: Optional[torch.LongTensor] = None,         image_grid_thw: Optional[torch.LongTensor] = None,         video...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_index`

Occurrences: 5

Context: ...evice=input_ids.device,             )             image_index, video_index = 0, 0             for i, input_ids ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_inputs`

Occurrences: 4

Context: ..._kwargs,             **kwargs,         )          image_inputs = videos_inputs = {}         if images is not Non...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             image_mask, _ = self.get_placeholder_mask(                 i...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_nums`

Occurrences: 4

Context: ...ds = input_ids[attention_mask[i]]                 image_nums, video_nums = 0, 0                 vision_start_i...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_processor`

Occurrences: 6

Context: ....decode`] for more information.     Args:         image_processor ([`Qwen2VLImageProcessor`], *optional*):         ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ..._names = self.tokenizer.model_input_names         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_size`

Occurrences: 2

Context: ...self.image_processor.get_number_of_image_patches(*image_size, images_kwargs)                 for image_size in...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_sizes`

Occurrences: 4

Context: ...ensors)      def _get_num_multimodal_tokens(self, image_sizes=None, video_sizes=None, **kwargs):         """   ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...i in range(len(text)):                 while self.image_token in text[i]:                     num_image_tokens ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...f.config.vision_config.spatial_merge_size         image_token_id = self.config.image_token_id         video_token_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import ImageInput from ...modeling_flash_attentio...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `images_kwargs`

Occurrences: 6

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             image_grid_thw = image_inputs["ima...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `in_channels`

Occurrences: 5

Context: ...rmediate_size=3420,         num_heads=16,         in_channels=3,         patch_size=14,         spatial_merge_s...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `in_ids`

Occurrences: 2

Context: ...         >>> generated_ids_trimmed = [out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs.input_ids, ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `index_new`

Occurrences: 2

Context: ...dex_padded = index_padded.reshape(-1)             index_new = index_padded[index_padded != -100]             ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `index_padded`

Occurrences: 10

Context: ..._w + pad_w) // vit_merger_window_size             index_padded = F.pad(index, (0, pad_w, 0, pad_h), "constant", ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          image_i...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ...   fullatt_block_indexes=[7, 15, 23, 31],         initializer_range=0.02,         **kwargs,     ):         super().__...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `input_ids`

Occurrences: 40

Context: ...g)      def get_rope_index(         self,         input_ids: Optional[torch.LongTensor] = None,         image...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `input_tokens`

Occurrences: 9

Context: ...n_tokens == video_token_id).sum()                 input_tokens = input_ids.tolist()                 llm_pos_ids_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `inputs_embeds`

Occurrences: 27

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `intermediate_size`

Occurrences: 8

Context: ...den_size=3584,         hidden_act="silu",         intermediate_size=3420,         num_heads=16,         in_channels=3...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `is_flash_attn_available`

Occurrences: 2

Context: ...put from ...modeling_flash_attention_utils import is_flash_attn_available from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `is_tracing`

Occurrences: 2

Context: ...ce,             dtype=grid_thw.dtype if torch.jit.is_tracing() else torch.int32,         )         cu_window_s...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...a.to(position_ids.device)          outputs = self.language_model(             input_ids=None,             position...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...tput = Qwen2_5_VLModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `layer_num`

Occurrences: 2

Context: ...= F.pad(cu_seqlens, (1, 0), value=0)          for layer_num, blk in enumerate(self.blocks):             if la...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `llm_grid_h`

Occurrences: 11

Context: ...r grid_t, grid_h, grid_w in grid_thw:             llm_grid_h, llm_grid_w = (                 grid_h // self.sp...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `llm_grid_t`

Occurrences: 5

Context: ...                ed = ed_video                     llm_grid_t, llm_grid_h, llm_grid_w = (                      ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `llm_grid_w`

Occurrences: 11

Context: ...id_h, grid_w in grid_thw:             llm_grid_h, llm_grid_w = (                 grid_h // self.spatial_merge_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `llm_pos_ids_list`

Occurrences: 9

Context: ...input_tokens = input_ids.tolist()                 llm_pos_ids_list: list = []                 st = 0                ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `llm_positions`

Occurrences: 4

Context: ...w(1, -1).expand(3, -1) + st_idx)                  llm_positions = torch.cat(llm_pos_ids_list, dim=1).reshape(3, -...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `ln_q`

Occurrences: 1

Context: ...im, context_dim, spatial_merge_size)         self.ln_q = Qwen2RMSNorm(context_dim, eps=1e-6)   class Qwe...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging from ...video_utils import VideoInput   if is_fla...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...r_grid_ts: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...ong().cumsum(-1) - 1                 position_ids.masked_fill_(attention_mask == 0, 1)                 position_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(image_mask, image_embeds)          if pixel_value...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `max_grid_size`

Occurrences: 2

Context: ...      pos_ids = torch.cat(pos_ids, dim=0)         max_grid_size = grid_thw[:, 1:].max()         rotary_pos_emb_fu...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...     >>> generated_ids = model.generate(**inputs, max_new_tokens=1024)         >>> generated_ids_trimmed = [out_id...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `max_position_ids`

Occurrences: 2

Context: ...-1, -1).to(attention_mask.device)                 max_position_ids = position_ids.max(0, keepdim=False)[0].max(-1, k...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `merge_length`

Occurrences: 4

Context: ...-place         if images is not None:             merge_length = self.image_processor.merge_size**2             ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `merge_size`

Occurrences: 7

Context: ...:             merge_length = self.image_processor.merge_size**2             index = 0             for i in ran...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `model_input_names`

Occurrences: 5

Context: ...okenizable string.     """      @property     def model_input_names(self):         tokenizer_input_names = self.token...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `model_inputs`

Occurrences: 10

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...ass Qwen2_5_VLVisionConfig(PreTrainedConfig):     model_type = "qwen2_5_vl"     base_config_key = "vision_conf...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ure from ...image_utils import ImageInput from ...modeling_flash_attention_utils import is_flash_attn_available from ...modeling_l...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tion_utils import is_flash_attn_available from ...modeling_layers import GradientCheckpointingLayer from ...process...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `mrope_position_deltas`

Occurrences: 9

Context: ...e `(3, batch_size, sequence_length)`)             mrope_position_deltas (`torch.Tensor` of shape `(batch_size)`)         ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `names_from_processor`

Occurrences: 2

Context: ... = self.video_processor.model_input_names         names_from_processor = list(             dict.fromkeys(tokenizer_input...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...*):                 The input sizes formatted as (num_frames, height, width) per each video.         Returns: ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...t="silu",         intermediate_size=3420,         num_heads=16,         in_channels=3,         patch_size=14,...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_image_patches`

Occurrences: 4

Context: ...) or self.image_processor.merge_size              num_image_patches = [                 self.image_processor.get_numb...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_image_tokens`

Occurrences: 5

Context: ... self.image_token in text[i]:                     num_image_tokens = image_grid_thw[index].prod() // merge_length   ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_images_or_videos`

Occurrences: 1

Context: ....             grid_thw (`torch.Tensor` of shape `(num_images_or_videos, 3)`):                 The temporal, height and w...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_patches`

Occurrences: 4

Context: ...es             ]             num_image_tokens = [(num_patches // merge_size**2) for num_patches in num_image_pa...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_video_patches`

Occurrences: 2

Context: ...         videos_kwargs.update(kwargs)             num_video_patches = [                 self.video_processor.get_numb...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_video_tokens`

Occurrences: 5

Context: ... self.video_token in text[i]:                     num_video_tokens = video_grid_thw[index].prod() // merge_length   ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_videos`

Occurrences: 6

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_windows_h`

Occurrences: 3

Context: ...- llm_grid_w % vit_merger_window_size             num_windows_h = (llm_grid_h + pad_h) // vit_merger_window_size ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `num_windows_w`

Occurrences: 3

Context: ..._h + pad_h) // vit_merger_window_size             num_windows_w = (llm_grid_w + pad_w) // vit_merger_window_size ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...l."""  from typing import Optional, Union  import numpy as np import torch import torch.nn as nn import t...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `out_hidden_size`

Occurrences: 4

Context: ...ns_per_second=4,         window_size=112,         out_hidden_size=3584,         fullatt_block_indexes=[7, 15, 23, 3...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `out_ids`

Occurrences: 2

Context: ...tokens=1024)         >>> generated_ids_trimmed = [out_ids[len(in_ids) :] for in_ids, out_ids in zip(inputs....

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ... when `videos` is not `None`.         """         output_kwargs = self._merge_kwargs(             Qwen2_5_VLProce...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...zip(inputs.input_ids, generated_ids)]         >>> output_text = processor.batch_decode(generated_ids_trimmed, s...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `pad_h`

Occurrences: 3

Context: ...shape(grid_t, llm_grid_h, llm_grid_w)             pad_h = vit_merger_window_size - llm_grid_h % vit_merge...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `pad_w`

Occurrences: 3

Context: ...- llm_grid_h % vit_merger_window_size             pad_w = vit_merger_window_size - llm_grid_w % vit_merge...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `past_key_values`

Occurrences: 13

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...erge_size * self.spatial_merge_size          self.patch_embed = Qwen2_5_VisionPatchEmbed(             patch_siz...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...     num_heads=16,         in_channels=3,         patch_size=14,         spatial_merge_size=2,         tempora...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...      return_dict: Optional[bool] = None,         pixel_values: Optional[torch.Tensor] = None,         pixel_val...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `pixel_values_videos`

Occurrences: 11

Context: ...el_values: Optional[torch.Tensor] = None,         pixel_values_videos: Optional[torch.FloatTensor] = None,         imag...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `pos_ids`

Occurrences: 5

Context: ...lse      def rot_pos_emb(self, grid_thw):         pos_ids = []         for t, h, w in grid_thw:            ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...y_pos_emb: Optional[torch.Tensor] = None,         position_embeddings: Optional[tuple[torch.Tensor, torch.Tensor]] = No...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `position_ids`

Occurrences: 54

Context: ... T], here T is for text.                 temporal position_ids: [0, 1, 2, 3, 4]                 height position_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...pe_deltas=outputs.rope_deltas,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...processing_utils import MultiModalData, ProcessingKwargs, Unpack f...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `range_tensor`

Occurrences: 4

Context: ... -1).expand(3, -1) + st_idx)                      range_tensor = torch.arange(llm_grid_t).view(-1, 1)           ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `remain_images`

Occurrences: 3

Context: ... list = []                 st = 0                 remain_images, remain_videos = image_nums, video_nums          ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `remain_videos`

Occurrences: 3

Context: ...            st = 0                 remain_images, remain_videos = image_nums, video_nums                 for _ in...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...emb.cos(), emb.sin())          cu_seqlens = torch.repeat_interleave(grid_thw[:, 1] * grid_thw[:, 2], grid_thw[:, 0])....

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `return_dict`

Occurrences: 8

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         pixel_values: Opt...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `return_metadata`

Occurrences: 2

Context: ...ds": False,         },         "videos_kwargs": {"return_metadata": True},     }   class Qwen2_5_VLProcessor(Qwen2V...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": False,         },         "videos_kwargs": {"re...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...t=True,             return_dict=True,             return_tensors="pt"         )          >>> # Generate         >>...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `reverse_indices`

Occurrences: 2

Context: ...idden_states = self.merger(hidden_states)         reverse_indices = torch.argsort(window_index)         hidden_stat...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `rope_deltas`

Occurrences: 19

Context: ...d_thw: Optional[torch.LongTensor] = None,         rope_deltas: Optional[torch.LongTensor] = None,         cache...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `rot_pos_emb`

Occurrences: 2

Context: ...     self.gradient_checkpointing = False      def rot_pos_emb(self, grid_thw):         pos_ids = []         for...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `rotary_pos_emb`

Occurrences: 16

Context: ...Tensor,         cu_seqlens: torch.Tensor,         rotary_pos_emb: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `rotary_pos_emb_full`

Occurrences: 2

Context: ...    max_grid_size = grid_thw[:, 1:].max()         rotary_pos_emb_full = self.rotary_pos_emb(max_grid_size)         rota...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `sampled_fps`

Occurrences: 1

Context: ...ts["video_metadata"]              fps = [metadata.sampled_fps for metadata in video_metadata]              if i...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `second_per_grid_t`

Occurrences: 6

Context: ...                        )                         second_per_grid_t = 0                         image_index += 1     ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `second_per_grid_ts`

Occurrences: 23

Context: ...d_thw: Optional[torch.LongTensor] = None,         second_per_grid_ts: Optional[torch.Tensor] = None,         attention...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...         hidden_states (`torch.Tensor` of shape `(seq_len, hidden_size)`):                 The final hidden...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...tas             else:                 batch_size, seq_length, _ = inputs_embeds.shape                 position...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of input sequence tok...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...t = processor.batch_decode(generated_ids_trimmed, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `spatial_merge_size`

Occurrences: 26

Context: ...    in_channels=3,         patch_size=14,         spatial_merge_size=2,         temporal_patch_size=2,         tokens_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `spatial_merge_unit`

Occurrences: 6

Context: ...elf.window_size = config.window_size         self.spatial_merge_unit = self.spatial_merge_size * self.spatial_merge_si...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `st_idx`

Occurrences: 5

Context: ...          text_len = ed - st                      st_idx = llm_pos_ids_list[-1].max() + 1 if len(llm_pos_i...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...Qwen2VLConfig):     model_type = "qwen2_5_vl"     sub_configs = {"vision_config": Qwen2_5_VLVisionConfig, "text...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `t_index`

Occurrences: 2

Context: ...sor_long = time_tensor.long()                     t_index = time_tensor_long.flatten()                     ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `temporal_patch_size`

Occurrences: 9

Context: ...ch_size=14,         spatial_merge_size=2,         temporal_patch_size=2,         tokens_per_second=4,         window_si...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...{**text_inputs, **image_inputs, **videos_inputs}, tensor_type=return_tensors)      def _get_num_multimodal_toke...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `text_config`

Occurrences: 2

Context: ...figs = {"vision_config": Qwen2_5_VLVisionConfig, "text_config": Qwen2_5_VLTextConfig}   class Qwen2_5_VLMLP(nn....

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ...s"].pop("return_mm_token_type_ids", None)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `text_len`

Occurrences: 5

Context: ...e_size,                     )                     text_len = ed - st                      st_idx = llm_pos_i...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `text_positions`

Occurrences: 2

Context: ...sion" positions into [4, bs, seq-len]             text_positions = model_inputs["position_ids"][None, ...]        ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `time_tensor`

Occurrences: 2

Context: ...device                     )                      time_tensor = expanded_range * second_per_grid_t * self.confi...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `time_tensor_long`

Occurrences: 2

Context: ...ion_config.tokens_per_second                      time_tensor_long = time_tensor.long()                     t_index ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `to_tuple`

Occurrences: 1

Context: ...         return output if return_dict else output.to_tuple()   class Qwen2_5_VLCausalLMOutputWithPast(Qwen2V...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... MultiModalData, ProcessingKwargs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...           Qwen2_5_VLProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `tokenizer_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         tokenizer_input_names = self.tokenizer.model_input_names         image_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `tokens_per_second`

Occurrences: 6

Context: ...ge_size=2,         temporal_patch_size=2,         tokens_per_second=4,         window_size=112,         out_hidden_si...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `torch`

Occurrences: 102

Context: ...import Optional, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional as F  from trans...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...y as np import torch import torch.nn as nn import torch.nn.functional as F  from transformers.models.qwen2_vl.configura...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `total_input_ids`

Occurrences: 3

Context: ... None or video_grid_thw is not None):             total_input_ids = input_ids             if attention_mask is not ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ch.nn as nn import torch.nn.functional as F  from transformers.models.qwen2_vl.configuration_qwen2_vl import Qwe...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `transformers.models.qwen2_vl.configuration_qwen2_vl`

Occurrences: 1

Context: ...ch.nn as nn import torch.nn.functional as F  from transformers.models.qwen2_vl.configuration_qwen2_vl import Qwen2VLConfig, Qwen2VLTextConfig from tran...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `transformers.models.qwen2_vl.modeling_qwen2_vl`

Occurrences: 1

Context: ...2_vl import Qwen2VLConfig, Qwen2VLTextConfig from transformers.models.qwen2_vl.modeling_qwen2_vl import (     PatchEmbed,     PatchMerger,     Qwe...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `transformers.models.qwen2_vl.processing_qwen2_vl`

Occurrences: 1

Context: ...isionAttention,     VisionRotaryEmbedding, ) from transformers.models.qwen2_vl.processing_qwen2_vl import Qwen2VLProcessor  from ...activations impo...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...he License. """PyTorch Qwen2.5-VL model."""  from typing import Optional, Union  import numpy as np import...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `unique_consecutive`

Occurrences: 1

Context: ...nt32,         )         cu_window_seqlens = torch.unique_consecutive(cu_window_seqlens)          seq_len, _ = hidden_s...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ..., self.intermediate_size, bias=bias)         self.up_proj = nn.Linear(self.hidden_size, self.intermediate_s...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `use_cache`

Occurrences: 9

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `use_return_dict`

Occurrences: 1

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if inputs_embeds is None:             in...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_embeds`

Occurrences: 5

Context: ...  if pixel_values_videos is not None:             video_embeds = self.get_video_features(pixel_values_videos, vi...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_features`

Occurrences: 1

Context: ...          input_ids, inputs_embeds=inputs_embeds, video_features=video_embeds             )             inputs_emb...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_grid_thw`

Occurrences: 27

Context: ...d_thw: Optional[torch.LongTensor] = None,         video_grid_thw: Optional[torch.LongTensor] = None,         secon...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_index`

Occurrences: 6

Context: ...ds.device,             )             image_index, video_index = 0, 0             for i, input_ids in enumerate(...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_mask`

Occurrences: 2

Context: ...mbeds.device, inputs_embeds.dtype)             _, video_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_metadata`

Occurrences: 5

Context: ...ot kwargs.get("return_metadata"):                 video_metadata = videos_inputs.pop("video_metadata")            ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_nums`

Occurrences: 4

Context: ...ds[attention_mask[i]]                 image_nums, video_nums = 0, 0                 vision_start_indices = tor...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_processor`

Occurrences: 7

Context: ...       The tokenizer is a required input.         video_processor ([`Qwen2_5_VLVideoProcessor`], *optional*):      ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_processor_input_names`

Occurrences: 2

Context: ... = self.image_processor.model_input_names         video_processor_input_names = self.video_processor.model_input_names         ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_size`

Occurrences: 2

Context: ...self.video_processor.get_number_of_video_patches(*video_size, videos_kwargs)                 for video_size in...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_sizes`

Occurrences: 4

Context: ...get_num_multimodal_tokens(self, image_sizes=None, video_sizes=None, **kwargs):         """         Computes the...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_token`

Occurrences: 3

Context: ...i in range(len(text)):                 while self.video_token in text[i]:                     num_video_tokens ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_token_id`

Occurrences: 5

Context: ...age_token_id = self.config.image_token_id         video_token_id = self.config.video_token_id         vision_start...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...t, TextInput from ...utils import logging from ...video_utils import VideoInput   if is_flash_attn_available():...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `videos_inputs`

Occurrences: 7

Context: ...      **kwargs,         )          image_inputs = videos_inputs = {}         if images is not None:             i...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `videos_kwargs`

Occurrences: 6

Context: ...rn_mm_token_type_ids": False,         },         "videos_kwargs": {"return_metadata": True},     }   class Qwen2_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `vision_config`

Occurrences: 5

Context: ... model_type = "qwen2_5_vl"     base_config_key = "vision_config"      def __init__(         self,         depth=3...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `vision_data`

Occurrences: 4

Context: ...long with other useful data.         """          vision_data = {}         if image_sizes is not None:         ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `vision_infos`

Occurrences: 2

Context: ...pare the vision inputs, this method forwards the `vision_infos` and `kwargs` arguments to         Qwen2VLImagePr...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `vision_positions`

Occurrences: 3

Context: ...r self.model.rope_deltas is None:                 vision_positions, rope_deltas = self.model.get_rope_index(        ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `vision_start_indices`

Occurrences: 2

Context: ...    image_nums, video_nums = 0, 0                 vision_start_indices = torch.argwhere(input_ids == vision_start_token_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `vision_start_token_id`

Occurrences: 3

Context: ...deo_token_id = self.config.video_token_id         vision_start_token_id = self.config.vision_start_token_id         mrope...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `vision_tokens`

Occurrences: 3

Context: ...vision_start_token_id).squeeze(1)                 vision_tokens = input_ids[vision_start_indices + 1]            ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `vit_merger_window_size`

Occurrences: 11

Context: ...s: list = [0]         window_index_id = 0         vit_merger_window_size = self.window_size // self.spatial_merge_size // ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `w_index`

Occurrences: 2

Context: ..._t, -1, llm_grid_w).flatten()                     w_index = torch.arange(llm_grid_w).view(1, 1, -1).expand(...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `window_index`

Occurrences: 9

Context: ...    def get_window_index(self, grid_thw):         window_index: list = []         cu_window_seqlens: list = [0] ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `window_index_id`

Occurrences: 3

Context: ... []         cu_window_seqlens: list = [0]         window_index_id = 0         vit_merger_window_size = self.window_...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `window_size`

Occurrences: 6

Context: ...atch_size=2,         tokens_per_second=4,         window_size=112,         out_hidden_size=3584,         fullat...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `wpos_ids`

Occurrences: 8

Context: ...       hpos_ids = hpos_ids.flatten()              wpos_ids = torch.arange(w).unsqueeze(0).expand(h, -1)     ...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](modular_qwen2_5_vl.py_docs.md)

