# Keywords: modular_sam2_video.py

**File**: `src/transformers/models/sam2_video/modular_sam2_video.py`
**Keywords extracted**: 473

---

## Keyword Index

### `ACT2FN`

Occurrences: 5

Context: ...initialization as init from ...activations import ACT2FN from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_sam2_video.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...tCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_sam2_video.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...ort VideoInput from ..auto import CONFIG_MAPPING, AutoConfig from ..sam2.configuration_sam2 import (     Sam2M...

[View in documentation](modular_sam2_video.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 2

Context: ....video_utils import VideoInput from ..auto import CONFIG_MAPPING, AutoConfig from ..sam2.configuration_sam2 import...

[View in documentation](modular_sam2_video.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns import OrderedDict from collections.abc import Callable, Iterator from dataclasses import dataclass from ...

[View in documentation](modular_sam2_video.py_docs.md)

### `ConvNeXt`

Occurrences: 1

Context: ...rom ConvNext (https://github.com/facebookresearch/ConvNeXt) class Sam2VideoMemoryFuserCXBlock(GradientCheckp...

[View in documentation](modular_sam2_video.py_docs.md)

### `ConvNext`

Occurrences: 1

Context: ...    return normed_output   # Lightly adapted from ConvNext (https://github.com/facebookresearch/ConvNeXt) cl...

[View in documentation](modular_sam2_video.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...fig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_sam2_video.py_docs.md)

### `FloatTensor`

Occurrences: 39

Context: ...state and cache.      Args:         video (`torch.FloatTensor`, *optional*):             The video to process. ...

[View in documentation](modular_sam2_video.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_sam2_video.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2025 The Meta AI Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_sam2_video.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...size, hidden_size)          self.layer_norm1 = nn.LayerNorm(hidden_size)         self.layer_norm2 = nn.LayerN...

[View in documentation](modular_sam2_video.py_docs.md)

### `Llama`

Occurrences: 1

Context: ...of the hidden dims of the input. Differerent from Llama Half-Tensor Rotation.      This is an optimized v...

[View in documentation](modular_sam2_video.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...sor] = None,         input_labels: Optional[torch.LongTensor] = None,         input_boxes: Optional[torch.Floa...

[View in documentation](modular_sam2_video.py_docs.md)

### `MemDim`

Occurrences: 2

Context: ...ral_positional_encoding shape: (NumMaskMem, 1, 1, MemDim)             combined_memory_pos_embed = (       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ProcessorMixin, Unpack from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from ...utils...

[View in documentation](modular_sam2_video.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...      super().__init__()         self.layers = nn.ModuleList(             [Sam2VideoMemoryAttentionLayer(confi...

[View in documentation](modular_sam2_video.py_docs.md)

### `NumMaskMem`

Occurrences: 1

Context: ... self.memory_temporal_positional_encoding shape: (NumMaskMem, 1, 1, MemDim)             combined_memory_pos_em...

[View in documentation](modular_sam2_video.py_docs.md)

### `OrderedDict`

Occurrences: 3

Context: ... 2 model."""  import math from collections import OrderedDict from collections.abc import Callable, Iterator fr...

[View in documentation](modular_sam2_video.py_docs.md)

### `OutputRecorder`

Occurrences: 2

Context: ...ring,     logging, ) from ...utils.generic import OutputRecorder, TransformersKwargs from ...video_utils import Vi...

[View in documentation](modular_sam2_video.py_docs.md)

### `PreTrainedConfig`

Occurrences: 4

Context: ... import ACT2FN from ...configuration_utils import PreTrainedConfig from ...modeling_flash_attention_utils import Fla...

[View in documentation](modular_sam2_video.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ProcessorMixin, U...

[View in documentation](modular_sam2_video.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ..., PreTrainedModel from ...processing_utils import ProcessorMixin, Unpack from ...utils import (     ModelOutput,  ...

[View in documentation](modular_sam2_video.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch SAM 2 model."""  import math from collections imp...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2Processor`

Occurrences: 2

Context: ...ion_forward, ) from ..sam2.processing_sam2 import Sam2Processor   logger = logging.get_logger(__name__)   class S...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoConfig`

Occurrences: 13

Context: ...erConfig(Sam2MaskDecoderConfig):     pass   class Sam2VideoConfig(PreTrainedConfig):     r"""     [`Sam2Config`] is...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoFeedForward`

Occurrences: 2

Context: ...Block(Sam2TwoWayAttentionBlock):     pass   class Sam2VideoFeedForward(Sam2FeedForward):     pass   class Sam2VideoImage...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoImageSegmentationOutput`

Occurrences: 5

Context: ...deoFeedForward(Sam2FeedForward):     pass   class Sam2VideoImageSegmentationOutput(Sam2ImageSegmentationOutput):     r"""     iou_sc...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoInferenceCache`

Occurrences: 2

Context: ...user_hidden_act = memory_fuser_hidden_act   class Sam2VideoInferenceCache:     """Cache for vision features and model const...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoInferenceSession`

Occurrences: 22

Context: ..."""         self._vision_features.clear()   class Sam2VideoInferenceSession:     r"""     Manages video inference session par...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoLayerNorm`

Occurrences: 3

Context: ...nce_session.obj_with_new_inputs = obj_ids   class Sam2VideoLayerNorm(Sam2LayerNorm):     pass   class Sam2VideoPositio...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoMaskDecoderConfig`

Occurrences: 5

Context: ...Config(Sam2PromptEncoderConfig):     pass   class Sam2VideoMaskDecoderConfig(Sam2MaskDecoderConfig):     pass   class Sam2Vide...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoMaskDownSampler`

Occurrences: 2

Context: ...activation(self.layer_norm(self.conv(x)))   class Sam2VideoMaskDownSampler(nn.Module):     """     Progressively downsample ...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoMaskDownSamplerLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Sam2VideoMaskDownSamplerLayer(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoMemoryAttention`

Occurrences: 2

Context: ...lf.dropout3(query)         return queries   class Sam2VideoMemoryAttention(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoMemoryAttentionLayer`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class Sam2VideoMemoryAttentionLayer(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoMemoryEncoder`

Occurrences: 2

Context: ...  x = self.final_conv(x)         return x   class Sam2VideoMemoryEncoder(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoMemoryFuser`

Occurrences: 2

Context: ...idden_states         return hidden_states   class Sam2VideoMemoryFuser(nn.Module):     def __init__(self, config: Sam2Vi...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoMemoryFuserCXBlock`

Occurrences: 3

Context: ...mbedding_parameter)         if isinstance(module, Sam2VideoMemoryFuserCXBlock):             if module.scale is not None:       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoModel`

Occurrences: 5

Context: ...pscaled to the original image size. Only used for Sam2VideoModel.     object_pointer (`torch.FloatTensor` of shape...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoPositionEmbeddingSine`

Occurrences: 2

Context: ...m2VideoLayerNorm(Sam2LayerNorm):     pass   class Sam2VideoPositionEmbeddingSine(Sam2SinePositionEmbedding):     pass   class Sam2...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoPreTrainedModel`

Occurrences: 2

Context: ...idx: Optional[int] = None   @auto_docstring class Sam2VideoPreTrainedModel(PreTrainedModel):     config_class = Sam2VideoCon...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoProcessor`

Occurrences: 5

Context: ...nputs = []         self.cache.clear_all()   class Sam2VideoProcessor(Sam2Processor):     r"""     Constructs a SAM2 pr...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoPromptEncoderConfig`

Occurrences: 5

Context: ...r   logger = logging.get_logger(__name__)   class Sam2VideoPromptEncoderConfig(Sam2PromptEncoderConfig):     pass   class Sam2Vi...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoRoPEAttention`

Occurrences: 3

Context: ...2)     return q_embed.type_as(q), k_embed   class Sam2VideoRoPEAttention(nn.Module):     """Attention with rotary position...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoSegmentationOutput`

Occurrences: 5

Context: ...="Base class for the Sam2 model's output.") class Sam2VideoSegmentationOutput(ModelOutput):     r"""     pred_masks (`torch.Flo...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoTwoWayAttentionBlock`

Occurrences: 2

Context: ...Sine(Sam2SinePositionEmbedding):     pass   class Sam2VideoTwoWayAttentionBlock(Sam2TwoWayAttentionBlock):     pass   class Sam2V...

[View in documentation](modular_sam2_video.py_docs.md)

### `Sam2VideoVisionRotaryEmbedding`

Occurrences: 2

Context: ...                init.zeros_(module.scale)   class Sam2VideoVisionRotaryEmbedding(nn.Module):     """     Vision Rotary Position Em...

[View in documentation](modular_sam2_video.py_docs.md)

### `SeqLen`

Occurrences: 4

Context: ... if self.num_maskmem == 0:             # Permute (SeqLen, Batch, Channels) -> (Batch, Channels, SeqLen) th...

[View in documentation](modular_sam2_video.py_docs.md)

### `Tensor`

Occurrences: 95

Context: ...import torch.nn.functional as F from torch import Tensor from tqdm import tqdm  from ... import initializa...

[View in documentation](modular_sam2_video.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...g, ) from ...utils.generic import OutputRecorder, TransformersKwargs from ...video_utils import VideoInput from ..auto...

[View in documentation](modular_sam2_video.py_docs.md)

### `ValueError`

Occurrences: 17

Context: ... != (input_labels is not None):             raise ValueError("points and labels must be provided together")   ...

[View in documentation](modular_sam2_video.py_docs.md)

### `VideoInput`

Occurrences: 3

Context: ...er, TransformersKwargs from ...video_utils import VideoInput from ..auto import CONFIG_MAPPING, AutoConfig fro...

[View in documentation](modular_sam2_video.py_docs.md)

### `__init__`

Occurrences: 26

Context: ...nfig": Sam2VideoMaskDecoderConfig,     }      def __init__(         self,         vision_config=None,       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `_build_memory_attention_inputs`

Occurrences: 2

Context: ... temporal_positions_and_previous_outputs      def _build_memory_attention_inputs(         self,         temporal_positions_and_pre...

[View in documentation](modular_sam2_video.py_docs.md)

### `_encode_new_memory`

Occurrences: 2

Context: ...         maskmem_features, maskmem_pos_enc = self._encode_new_memory(                 current_vision_feats=current_vis...

[View in documentation](modular_sam2_video.py_docs.md)

### `_gather_memory_frame_outputs`

Occurrences: 2

Context: ...eatures + [backbone_features],         )      def _gather_memory_frame_outputs(         self,         inference_session: Sam2Vid...

[View in documentation](modular_sam2_video.py_docs.md)

### `_get_object_pointers`

Occurrences: 2

Context: ...ory_positional_embeddings_to_concatenate      def _get_object_pointers(         self,         inference_session: Sam2Vid...

[View in documentation](modular_sam2_video.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...tion_backend = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modular_sam2_video.py_docs.md)

### `_prepare_memory_conditioned_features`

Occurrences: 2

Context: ...ject_pointers, object_pointers_pos_embed      def _prepare_memory_conditioned_features(         self,         inference_session: Sam2Vid...

[View in documentation](modular_sam2_video.py_docs.md)

### `_prepare_vision_features`

Occurrences: 2

Context: ...,         )         return prompt_output      def _prepare_vision_features(         self,         inference_session: Sam2Vid...

[View in documentation](modular_sam2_video.py_docs.md)

### `_process_object_pointers`

Occurrences: 2

Context: ...inter_tokens, max_object_pointers_to_use      def _process_object_pointers(         self,         temporal_offsets: list[int...

[View in documentation](modular_sam2_video.py_docs.md)

### `_run_single_frame_inference`

Occurrences: 2

Context: ...       )         return multimask_output      def _run_single_frame_inference(         self,         inference_session: Sam2Vid...

[View in documentation](modular_sam2_video.py_docs.md)

### `_single_frame_forward`

Occurrences: 3

Context: ...  return vision_feats, vision_pos_embeds      def _single_frame_forward(         self,         pixel_values: Optional[tor...

[View in documentation](modular_sam2_video.py_docs.md)

### `_use_mask_as_output`

Occurrences: 3

Context: ..._attentions=vision_attentions,         )      def _use_mask_as_output(         self,         backbone_features: torch.T...

[View in documentation](modular_sam2_video.py_docs.md)

### `_use_multimask`

Occurrences: 2

Context: ...)         return conditioned_feature_map      def _use_multimask(self, is_init_cond_frame: bool, point_inputs: Opt...

[View in documentation](modular_sam2_video.py_docs.md)

### `add_inputs_to_inference_session`

Occurrences: 1

Context: ...      )         return inference_session      def add_inputs_to_inference_session(         self,         inference_session: Sam2Vid...

[View in documentation](modular_sam2_video.py_docs.md)

### `add_mask_inputs`

Occurrences: 2

Context: ...ts_per_obj[obj_idx].pop(frame_idx, None)      def add_mask_inputs(self, obj_idx: int, frame_idx: int, inputs: torch...

[View in documentation](modular_sam2_video.py_docs.md)

### `add_new_frame`

Occurrences: 2

Context: ...eturn value      # Video frame management     def add_new_frame(self, pixel_values: torch.Tensor, frame_idx: Opti...

[View in documentation](modular_sam2_video.py_docs.md)

### `add_point_inputs`

Occurrences: 2

Context: ...  # Input management with device handling     def add_point_inputs(self, obj_idx: int, frame_idx: int, inputs: dict)...

[View in documentation](modular_sam2_video.py_docs.md)

### `align_corners`

Occurrences: 4

Context: ...rget_size, self.target_size),                     align_corners=False,                     mode="bilinear",      ...

[View in documentation](modular_sam2_video.py_docs.md)

### `all_pred_masks`

Occurrences: 3

Context: ...      if len(pred_masks_per_obj) > 1:             all_pred_masks = torch.cat(pred_masks_per_obj, dim=0)         el...

[View in documentation](modular_sam2_video.py_docs.md)

### `apply_rotary_pos_emb_2d`

Occurrences: 2

Context: ...mplex tensors in the original implementation. def apply_rotary_pos_emb_2d(     q: torch.Tensor,     k: torch.Tensor,     co...

[View in documentation](modular_sam2_video.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...xclude_rope=num_k_exclude_rope         )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_sam2_video.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...,             key,             value,             attention_mask=None,             dropout=0.0 if not self.trainin...

[View in documentation](modular_sam2_video.py_docs.md)

### `attention_similarity`

Occurrences: 4

Context: ...e,         multimask_output: bool = True,         attention_similarity: Optional[torch.FloatTensor] = None,         targ...

[View in documentation](modular_sam2_video.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...CTIONS[self.config._attn_implementation]          attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_sam2_video.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ...onfig._attn_implementation]          attn_output, attn_weights = attention_interface(             self,         ...

[View in documentation](modular_sam2_video.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...npack from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from ...utils.generic import Outp...

[View in documentation](modular_sam2_video.py_docs.md)

### `backbone_feature_sizes`

Occurrences: 5

Context: ...    for feat, feat_size in zip(feature_maps, self.backbone_feature_sizes)             ]          if input_points is not No...

[View in documentation](modular_sam2_video.py_docs.md)

### `backbone_features`

Occurrences: 8

Context: ...   def _use_mask_as_output(         self,         backbone_features: torch.Tensor,         high_res_features: list[to...

[View in documentation](modular_sam2_video.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...nedModel):     config_class = Sam2VideoConfig     base_model_prefix = "sam2_video"     main_input_name = "pixel_value...

[View in documentation](modular_sam2_video.py_docs.md)

### `batch_inds`

Occurrences: 4

Context: ...ds = torch.argmax(iou_scores, dim=-1)             batch_inds = torch.arange(batch_size, device=high_res_multim...

[View in documentation](modular_sam2_video.py_docs.md)

### `batch_size`

Occurrences: 50

Context: ...""     iou_scores (`torch.FloatTensor` of shape `(batch_size, point_batch_size, num_masks)`):         The Inte...

[View in documentation](modular_sam2_video.py_docs.md)

### `best_iou_inds`

Occurrences: 4

Context: ...ion (with the highest IoU estimation)             best_iou_inds = torch.argmax(iou_scores, dim=-1)             ba...

[View in documentation](modular_sam2_video.py_docs.md)

### `both`

Occurrences: 1

Context: ... it retrieves and integrates memory features from both         conditioning frames (user interactions) a...

[View in documentation](modular_sam2_video.py_docs.md)

### `box_coords`

Occurrences: 3

Context: ...ints=True instead)"                 )             box_coords = input_boxes.reshape(1, -1, 2, 2)             bo...

[View in documentation](modular_sam2_video.py_docs.md)

### `box_labels`

Occurrences: 2

Context: ...ds = input_boxes.reshape(1, -1, 2, 2)             box_labels = torch.tensor([2, 3], dtype=torch.int32).repeat(...

[View in documentation](modular_sam2_video.py_docs.md)

### `cache_vision_features`

Occurrences: 2

Context: ...size          self._vision_features = {}      def cache_vision_features(self, frame_idx: int, features: dict):         ""...

[View in documentation](modular_sam2_video.py_docs.md)

### `cached_features`

Occurrences: 3

Context: ...        # Check if features are cached         if cached_features := inference_session.cache.get_vision_features(fr...

[View in documentation](modular_sam2_video.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ...ig.memory_fuser_embed_dim, eps=1e-6, data_format="channels_first")         self.activation = ACT2FN[config.memory_...

[View in documentation](modular_sam2_video.py_docs.md)

### `clear_all`

Occurrences: 2

Context: ... moved[key] = value         return moved      def clear_all(self):         """Clear all cached data."""      ...

[View in documentation](modular_sam2_video.py_docs.md)

### `clear_old_inputs`

Occurrences: 7

Context: ...l_size: Optional[tuple[int, int]] = None,         clear_old_inputs: bool = True,     ) -> Sam2VideoInferenceSession:...

[View in documentation](modular_sam2_video.py_docs.md)

### `clear_old_points`

Occurrences: 1

Context: ...y point prompt "                     "(please use clear_old_points=True instead)"                 )             box_...

[View in documentation](modular_sam2_video.py_docs.md)

### `collections`

Occurrences: 2

Context: ...nse. """PyTorch SAM 2 model."""  import math from collections import OrderedDict from collections.abc import Ca...

[View in documentation](modular_sam2_video.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ort math from collections import OrderedDict from collections.abc import Callable, Iterator from dataclasses import...

[View in documentation](modular_sam2_video.py_docs.md)

### `combined_memory`

Occurrences: 2

Context: ... memories and their positional embeddings         combined_memory = torch.cat(memories_to_concatenate, dim=0)      ...

[View in documentation](modular_sam2_video.py_docs.md)

### `combined_memory_pos_embed`

Occurrences: 2

Context: ...ing shape: (NumMaskMem, 1, 1, MemDim)             combined_memory_pos_embed = (                 spatial_memory_pos_embed + se...

[View in documentation](modular_sam2_video.py_docs.md)

### `combined_memory_positional_embeddings`

Occurrences: 2

Context: ...torch.cat(memories_to_concatenate, dim=0)         combined_memory_positional_embeddings = torch.cat(memory_positional_embeddings_to_conca...

[View in documentation](modular_sam2_video.py_docs.md)

### `cond_frame_outputs`

Occurrences: 7

Context: ...elf.output_dict_per_obj[obj_idx] = {             "cond_frame_outputs": {},             "non_cond_frame_outputs": {},  ...

[View in documentation](modular_sam2_video.py_docs.md)

### `conditioned_feature_map`

Occurrences: 4

Context: ...e to (Batch, Channels, Height, Width)             conditioned_feature_map = conditioned_feature_map_flat.permute(1, 2, 0).v...

[View in documentation](modular_sam2_video.py_docs.md)

### `conditioned_feature_map_flat`

Occurrences: 4

Context: ...s has shape (SeqLen, Batch, Channels)             conditioned_feature_map_flat = current_vision_features + self.no_memory_embedd...

[View in documentation](modular_sam2_video.py_docs.md)

### `conditioning`

Occurrences: 18

Context: ...tioning_frame (bool): Whether the output is for a conditioning frame.         """         storage_key = "cond_fr...

[View in documentation](modular_sam2_video.py_docs.md)

### `conditioning_outputs`

Occurrences: 6

Context: ... is the case in the original checkpoints)         conditioning_outputs = inference_session.output_dict_per_obj[obj_idx][...

[View in documentation](modular_sam2_video.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ss Sam2VideoPreTrainedModel(PreTrainedModel):     config_class = Sam2VideoConfig     base_model_prefix = "sam2_v...

[View in documentation](modular_sam2_video.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...configuration_utils import PreTrainedConfig from ...modeling_flash_at...

[View in documentation](modular_sam2_video.py_docs.md)

### `cos_k`

Occurrences: 3

Context: ...t_factor = k_rot.shape[-2] // q.shape[-2]         cos_k = cos.repeat(1, 1, repeat_factor, 1)         sin_...

[View in documentation](modular_sam2_video.py_docs.md)

### `cross_attn_image`

Occurrences: 2

Context: ...ttn = Sam2VideoRoPEAttention(config)         self.cross_attn_image = Sam2VideoRoPEAttention(config, kv_in_dim=64, ro...

[View in documentation](modular_sam2_video.py_docs.md)

### `current_feature_map`

Occurrences: 2

Context: ...ight * Width for the last feature map             current_feature_map = current_vision_features.permute(1, 2, 0).view( ...

[View in documentation](modular_sam2_video.py_docs.md)

### `current_out`

Occurrences: 6

Context: ... mask_inputs is not None),             )          current_out = {             "pred_masks": sam_outputs.pred_ma...

[View in documentation](modular_sam2_video.py_docs.md)

### `current_vision_feats`

Occurrences: 10

Context: ...        # Retrieve correct image features         current_vision_feats, current_vision_pos_embeds = self._prepare_vision...

[View in documentation](modular_sam2_video.py_docs.md)

### `current_vision_features`

Occurrences: 13

Context: ...g=config)      def forward(         self,         current_vision_features: torch.Tensor,         memory: torch.Tensor,     ...

[View in documentation](modular_sam2_video.py_docs.md)

### `current_vision_pos_embeds`

Occurrences: 2

Context: ...rect image features         current_vision_feats, current_vision_pos_embeds = self._prepare_vision_features(             infe...

[View in documentation](modular_sam2_video.py_docs.md)

### `current_vision_position_embeddings`

Occurrences: 5

Context: ...rch.Tensor,         memory: torch.Tensor,         current_vision_position_embeddings: Optional[Tensor] = None,         memory_posision...

[View in documentation](modular_sam2_video.py_docs.md)

### `current_vision_positional_embeddings`

Occurrences: 4

Context: ...rent_vision_features: list[torch.Tensor],         current_vision_positional_embeddings: list[torch.Tensor],         num_total_frames: in...

[View in documentation](modular_sam2_video.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ....FloatTensor] = None   @dataclass @auto_docstring(custom_intro="Base class for the Sam2 model's output.") class ...

[View in documentation](modular_sam2_video.py_docs.md)

### `data_format`

Occurrences: 2

Context: ...ayerNorm(config.memory_fuser_embed_dim, eps=1e-6, data_format="channels_first")         self.activation = ACT2F...

[View in documentation](modular_sam2_video.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...import Callable, Iterator from dataclasses import dataclass from typing import Any, Optional, Union  import n...

[View in documentation](modular_sam2_video.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...om collections.abc import Callable, Iterator from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modular_sam2_video.py_docs.md)

### `dense_embeddings`

Occurrences: 2

Context: ...to(input_masks.dtype)          sparse_embeddings, dense_embeddings = self.prompt_encoder(             input_points=i...

[View in documentation](modular_sam2_video.py_docs.md)

### `dense_prompt_embeddings`

Occurrences: 1

Context: ..._prompt_embeddings=sparse_embeddings,             dense_prompt_embeddings=dense_embeddings,             multimask_output=mu...

[View in documentation](modular_sam2_video.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ...oConfig):         super().__init__()         self.depthwise_conv = nn.Conv2d(             config.memory_fuser_embe...

[View in documentation](modular_sam2_video.py_docs.md)

### `device_inputs`

Occurrences: 4

Context: ...nputs with automatic device placement."""         device_inputs = {}         for key, value in inputs.items():   ...

[View in documentation](modular_sam2_video.py_docs.md)

### `dim_t`

Occurrences: 4

Context: ...nsformer paper.     """     pe_dim = dim // 2     dim_t = torch.arange(pe_dim, dtype=torch.float32, devic...

[View in documentation](modular_sam2_video.py_docs.md)

### `dropout_p`

Occurrences: 2

Context: ...  self.rope_k_repeat = rope_k_repeat         self.dropout_p = config.memory_attention_rope_dropout      def f...

[View in documentation](modular_sam2_video.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...itionEmbedding,     Sam2TwoWayAttentionBlock,     eager_attention_forward, ) from ..sam2.processing_sam2 import Sam2Process...

[View in documentation](modular_sam2_video.py_docs.md)

### `earlier`

Occurrences: 1

Context: ...       # e.g. in demo where such logits come from earlier interaction instead of correction sampling       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `eligible_conditioning_outputs`

Occurrences: 3

Context: ...ct_per_obj[obj_idx]["cond_frame_outputs"]         eligible_conditioning_outputs = conditioning_outputs         if not self.traini...

[View in documentation](modular_sam2_video.py_docs.md)

### `embed_dim`

Occurrences: 1

Context: ...me factor.     In the end, we linearly project to embed_dim channels.     """      def __init__(self, config:...

[View in documentation](modular_sam2_video.py_docs.md)

### `enable_occlusion_spatial_embedding`

Occurrences: 5

Context: ...e sigmoid function in the memory encoder.         enable_occlusion_spatial_embedding (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `enable_temporal_pos_encoding_for_object_pointers`

Occurrences: 6

Context: ...number of object pointers in the encoder.         enable_temporal_pos_encoding_for_object_pointers (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `encoded_inputs`

Occurrences: 4

Context: ..._height, inference_session.video_width]]          encoded_inputs = self(             input_points=input_points,   ...

[View in documentation](modular_sam2_video.py_docs.md)

### `end_frame_idx`

Occurrences: 4

Context: ...rack = num_frames         if reverse:             end_frame_idx = max(start_frame_idx - max_frame_num_to_track, 0...

[View in documentation](modular_sam2_video.py_docs.md)

### `end_x`

Occurrences: 4

Context: ...n must be divisible by 4 for axial RoPE")         end_x, end_y = config.memory_attention_rope_feat_sizes ...

[View in documentation](modular_sam2_video.py_docs.md)

### `end_y`

Occurrences: 2

Context: ...be divisible by 4 for axial RoPE")         end_x, end_y = config.memory_attention_rope_feat_sizes        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `existing_points`

Occurrences: 4

Context: ...         if not clear_old_inputs:                 existing_points = inference_session.point_inputs_per_obj[obj_idx]...

[View in documentation](modular_sam2_video.py_docs.md)

### `feat_size`

Occurrences: 2

Context: ...      feat.permute(1, 2, 0).view(batch_size, -1, *feat_size)                 for feat, feat_size in zip(featu...

[View in documentation](modular_sam2_video.py_docs.md)

### `feature_maps`

Occurrences: 4

Context: ...         if pixel_values is not None:             feature_maps, _, vision_hidden_states, vision_attentions = sel...

[View in documentation](modular_sam2_video.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...r = Sam2VideoMaskDownSampler(config)         self.feature_projection = nn.Conv2d(hidden_size, hidden_size, kernel_size...

[View in documentation](modular_sam2_video.py_docs.md)

### `final_conv`

Occurrences: 2

Context: ...     mask_in_chans = mask_out_chans          self.final_conv = nn.Conv2d(mask_out_chans, config.mask_downsampl...

[View in documentation](modular_sam2_video.py_docs.md)

### `flattened_indices`

Occurrences: 3

Context: ...sition indices for axial rotary embedding         flattened_indices = torch.arange(end_x * end_y, dtype=torch.long)  ...

[View in documentation](modular_sam2_video.py_docs.md)

### `forward`

Occurrences: 13

Context: ..., persistent=False)      @torch.no_grad()     def forward(self) -> tuple[torch.Tensor, torch.Tensor]:      ...

[View in documentation](modular_sam2_video.py_docs.md)

### `fpn_hidden_size`

Occurrences: 1

Context: ...           torch.zeros(1, 1, config.vision_config.fpn_hidden_size)         )         self.mem_dim = config.memory_e...

[View in documentation](modular_sam2_video.py_docs.md)

### `frame`

Occurrences: 62

Context: ...self.num_maskmem = num_maskmem  # default 1 input frame + 6 previous frames         self.image_size = ima...

[View in documentation](modular_sam2_video.py_docs.md)

### `frame_idx`

Occurrences: 88

Context: ...eatures = {}      def cache_vision_features(self, frame_idx: int, features: dict):         """Cache vision fe...

[View in documentation](modular_sam2_video.py_docs.md)

### `frames_tracked_per_obj`

Occurrences: 6

Context: ...       self.output_dict_per_obj = {}         self.frames_tracked_per_obj = {}          # Session state flags         self....

[View in documentation](modular_sam2_video.py_docs.md)

### `frames_with_inputs`

Occurrences: 3

Context: ... the earliest frame with input points             frames_with_inputs = [                 frame_idx                 for...

[View in documentation](modular_sam2_video.py_docs.md)

### `freqs_x`

Occurrences: 2

Context: ...ed_indices, end_x, rounding_mode="floor")         freqs_x = torch.outer(x_positions, freqs).float()        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `freqs_y`

Occurrences: 2

Context: ...= torch.outer(x_positions, freqs).float()         freqs_y = torch.outer(y_positions, freqs).float()        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `from`

Occurrences: 53

Context: ... License. """PyTorch SAM 2 model."""  import math from collections import OrderedDict from collections.a...

[View in documentation](modular_sam2_video.py_docs.md)

### `get_1d_sine_pe`

Occurrences: 2

Context: ... for missing objects NO_OBJ_SCORE = -1024.0   def get_1d_sine_pe(pos_inds, dim, temperature=10000):     """     Ge...

[View in documentation](modular_sam2_video.py_docs.md)

### `get_frame`

Occurrences: 2

Context: ...= pixel_values          return frame_idx      def get_frame(self, frame_idx: int) -> torch.Tensor:         ""...

[View in documentation](modular_sam2_video.py_docs.md)

### `get_image_embeddings`

Occurrences: 1

Context: ...an first retrieve the image embeddings using the `get_image_embeddings`             method, and then feed them to the `f...

[View in documentation](modular_sam2_video.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...     vision_feats, vision_pos_embeds, _, _ = self.get_image_features(image_batch)             # Cache features        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `get_image_wide_positional_embeddings`

Occurrences: 1

Context: ...s = 1          image_positional_embeddings = self.get_image_wide_positional_embeddings()         # repeat with batch size         batch_...

[View in documentation](modular_sam2_video.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...sing_sam2 import Sam2Processor   logger = logging.get_logger(__name__)   class Sam2VideoPromptEncoderConfig(Sa...

[View in documentation](modular_sam2_video.py_docs.md)

### `get_obj_num`

Occurrences: 3

Context: ...     return self._obj_idx_to_id[obj_idx]      def get_obj_num(self) -> int:         """Get the total number of ...

[View in documentation](modular_sam2_video.py_docs.md)

### `get_output`

Occurrences: 4

Context: ...y][frame_idx][output_key] = output_value      def get_output(         self,         obj_idx: int,         fram...

[View in documentation](modular_sam2_video.py_docs.md)

### `get_prompt_embeddings`

Occurrences: 1

Context: ...   self.post_init()      @torch.no_grad()     def get_prompt_embeddings(         self,         input_points: Optional[tor...

[View in documentation](modular_sam2_video.py_docs.md)

### `get_vision_features`

Occurrences: 2

Context: ...elf._vision_features[frame_idx] = cached      def get_vision_features(self, frame_idx: int) -> Optional[dict]:         ...

[View in documentation](modular_sam2_video.py_docs.md)

### `has_cond_output`

Occurrences: 2

Context: ...inference_session.obj_with_new_inputs             has_cond_output = frame_idx in inference_session.output_dict_per_...

[View in documentation](modular_sam2_video.py_docs.md)

### `has_new_inputs`

Occurrences: 3

Context: ...erence_session.obj_idx_to_id(obj_idx)             has_new_inputs = obj_id in inference_session.obj_with_new_inputs...

[View in documentation](modular_sam2_video.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...:         q: Query tensor of shape (..., seq_len, head_dim)         k: Key tensor of shape (..., seq_len, he...

[View in documentation](modular_sam2_video.py_docs.md)

### `hidden_dim`

Occurrences: 8

Context: ..._pointer = torch.nn.Parameter(torch.zeros(1, self.hidden_dim))         # A conv layer to downsample the mask p...

[View in documentation](modular_sam2_video.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...each stage) of shape `(batch_size, height, width, hidden_size)`.         Hidden-states of the vision model at t...

[View in documentation](modular_sam2_video.py_docs.md)

### `hidden_states`

Occurrences: 26

Context: ...uires_grad=True,         )      def forward(self, hidden_states):         input = hidden_states         hidden_st...

[View in documentation](modular_sam2_video.py_docs.md)

### `high_res_features`

Occurrences: 7

Context: ...         backbone_features: torch.Tensor,         high_res_features: list[torch.Tensor],         mask_inputs: torch.T...

[View in documentation](modular_sam2_video.py_docs.md)

### `high_res_masks`

Occurrences: 13

Context: ...      Attentions weights of the mask decoder.     high_res_masks (`torch.FloatTensor` of shape `(batch_size, point...

[View in documentation](modular_sam2_video.py_docs.md)

### `high_res_multimasks`

Occurrences: 5

Context: ... 2.1 don't support `interpolate` on bf16)         high_res_multimasks = (             F.interpolate(                 lo...

[View in documentation](modular_sam2_video.py_docs.md)

### `high_resolution_features`

Occurrences: 1

Context: ...   multimask_output=multimask_output,             high_resolution_features=image_embeddings[:-1],             attention_simi...

[View in documentation](modular_sam2_video.py_docs.md)

### `image_batch`

Occurrences: 2

Context: ... Compute features using image encoder             image_batch = inference_session.get_frame(frame_idx).unsqueez...

[View in documentation](modular_sam2_video.py_docs.md)

### `image_embeddings`

Occurrences: 18

Context: ...ct score, indicating if an object is present.     image_embeddings (`tuple(torch.FloatTensor)`):         The feature...

[View in documentation](modular_sam2_video.py_docs.md)

### `image_positional_embeddings`

Occurrences: 5

Context: ...       else:             num_objects = 1          image_positional_embeddings = self.get_image_wide_positional_embeddings()    ...

[View in documentation](modular_sam2_video.py_docs.md)

### `image_processor`

Occurrences: 4

Context: ...call__`] for more information.      Args:         image_processor (`Sam2ImageProcessorFast`):             An instan...

[View in documentation](modular_sam2_video.py_docs.md)

### `image_size`

Occurrences: 16

Context: ...mber of memory slots for the mask memory.         image_size (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_sam2_video.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...:     def __init__(self, config: Sam2VideoConfig, in_channels: int, out_channels: int):         super().__init_...

[View in documentation](modular_sam2_video.py_docs.md)

### `inference_device`

Occurrences: 23

Context: ...ants."""      def __init__(         self,         inference_device: Union[torch.device, str] = "cpu",         infere...

[View in documentation](modular_sam2_video.py_docs.md)

### `inference_mode`

Occurrences: 2

Context: ...urn maskmem_features, maskmem_pos_enc      @torch.inference_mode()     @auto_docstring(custom_intro="Propagate the...

[View in documentation](modular_sam2_video.py_docs.md)

### `inference_session`

Occurrences: 68

Context: ...th = processed_video.original_sizes[0][1]         inference_session = Sam2VideoInferenceSession(             video=pi...

[View in documentation](modular_sam2_video.py_docs.md)

### `inference_state_device`

Occurrences: 19

Context: ...device: Union[torch.device, str] = "cpu",         inference_state_device: Union[torch.device, str] = "cpu",         max_vi...

[View in documentation](modular_sam2_video.py_docs.md)

### `init_video_session`

Occurrences: 1

Context: ...else self.image_processor.size["height"]      def init_video_session(         self,         video: Optional[VideoInput...

[View in documentation](modular_sam2_video.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...ort Tensor from tqdm import tqdm  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_sam2_video.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ... to initialize [`Sam2MaskDecoderConfig`].         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_sam2_video.py_docs.md)

### `input_boxes`

Occurrences: 30

Context: ...[list[list[int]]], torch.Tensor]] = None,         input_boxes: Optional[Union[list[list[list[float]]], torch.Te...

[View in documentation](modular_sam2_video.py_docs.md)

### `input_labels`

Occurrences: 29

Context: ...st[list[float]]]], torch.Tensor]] = None,         input_labels: Optional[Union[list[list[list[int]]], torch.Tens...

[View in documentation](modular_sam2_video.py_docs.md)

### `input_labels_for_obj`

Occurrences: 5

Context: ...put_points[:, idx, :, :].unsqueeze(1)             input_labels_for_obj = input_labels[:, idx, :].unsqueeze(1)           ...

[View in documentation](modular_sam2_video.py_docs.md)

### `input_masks`

Occurrences: 31

Context: ...ist[list[float]]], torch.Tensor]] = None,         input_masks: Optional[Union[np.ndarray, torch.Tensor, list[np...

[View in documentation](modular_sam2_video.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...2_video"     main_input_name = "pixel_values"     input_modalities = "video"     _supports_sdpa = True     _supports...

[View in documentation](modular_sam2_video.py_docs.md)

### `input_points`

Occurrences: 38

Context: ...,         obj_ids: Union[list[int], int],         input_points: Optional[Union[list[list[list[list[float]]]], to...

[View in documentation](modular_sam2_video.py_docs.md)

### `input_points_for_obj`

Occurrences: 5

Context: ...ference_session.obj_id_to_idx(obj_id)             input_points_for_obj = input_points[:, idx, :, :].unsqueeze(1)        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `internal_dim`

Occurrences: 6

Context: ... config.memory_attention_hidden_size         self.internal_dim = self.hidden_size // config.memory_attention_dow...

[View in documentation](modular_sam2_video.py_docs.md)

### `inv_freq`

Occurrences: 5

Context: ...= torch.outer(y_positions, freqs).float()         inv_freq = torch.cat([freqs_x, freqs_y], dim=-1)         i...

[View in documentation](modular_sam2_video.py_docs.md)

### `iou_scores`

Occurrences: 8

Context: ...Output(Sam2ImageSegmentationOutput):     r"""     iou_scores (`torch.FloatTensor` of shape `(batch_size, point...

[View in documentation](modular_sam2_video.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ...  self.scaling = self.head_dim**-0.5         self.is_causal = False          self.kv_in_dim = kv_in_dim if kv...

[View in documentation](modular_sam2_video.py_docs.md)

### `is_conditioning_frame`

Occurrences: 9

Context: ...tional[Union[torch.Tensor, dict]] = None,         is_conditioning_frame: bool = True,     ):         """         Store ou...

[View in documentation](modular_sam2_video.py_docs.md)

### `is_init_cond_frame`

Occurrences: 14

Context: ...itioned_feature_map      def _use_multimask(self, is_init_cond_frame: bool, point_inputs: Optional[dict]) -> bool:    ...

[View in documentation](modular_sam2_video.py_docs.md)

### `is_initial_conditioning_frame`

Occurrences: 5

Context: ... in conditioning outputs cannot be empty when not is_initial_conditioning_frame"             )          # Store (temporal_positio...

[View in documentation](modular_sam2_video.py_docs.md)

### `is_mask_from_pts`

Occurrences: 3

Context: ...=sam_outputs.object_score_logits,                 is_mask_from_pts=(point_inputs is not None or mask_inputs is not N...

[View in documentation](modular_sam2_video.py_docs.md)

### `is_obj_appearing`

Occurrences: 9

Context: ...bedding,             **kwargs,         )          is_obj_appearing = object_score_logits > 0         # Mask used for...

[View in documentation](modular_sam2_video.py_docs.md)

### `k_embed`

Occurrences: 8

Context: ...e-07 max diff and ~1e-09 avg diff for q_embed and k_embed from the original implementation, most likely due...

[View in documentation](modular_sam2_video.py_docs.md)

### `k_pass`

Occurrences: 3

Context: ...        Rotated (q, k) tensors     """     k_rot, k_pass = k[..., : k.shape[-2] - num_k_exclude_rope, :], ...

[View in documentation](modular_sam2_video.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...self.hidden_size, self.internal_dim)         self.k_proj = nn.Linear(self.kv_in_dim, self.internal_dim)   ...

[View in documentation](modular_sam2_video.py_docs.md)

### `k_rot`

Occurrences: 6

Context: ...turns:         Rotated (q, k) tensors     """     k_rot, k_pass = k[..., : k.shape[-2] - num_k_exclude_ro...

[View in documentation](modular_sam2_video.py_docs.md)

### `kernel_size`

Occurrences: 6

Context: ...       config.memory_fuser_embed_dim,             kernel_size=config.memory_fuser_kernel_size,             padd...

[View in documentation](modular_sam2_video.py_docs.md)

### `key_point_embedding`

Occurrences: 3

Context: ...   queries: Tensor,         keys: Tensor,         key_point_embedding: Tensor,         rope_position_embeddings: tuple[...

[View in documentation](modular_sam2_video.py_docs.md)

### `kv_in_dim`

Occurrences: 7

Context: ...   self,         config: Sam2VideoConfig,         kv_in_dim: Optional[int] = None,         rope_k_repeat=Fals...

[View in documentation](modular_sam2_video.py_docs.md)

### `lambda_is_obj_appearing`

Occurrences: 7

Context: ...elf.object_pointer_proj(sam_output_token)         lambda_is_obj_appearing = is_obj_appearing.to(object_pointer.dtype)      ...

[View in documentation](modular_sam2_video.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...ory_attention_num_layers)]         )         self.layer_norm = nn.LayerNorm(config.memory_attention_hidden_siz...

[View in documentation](modular_sam2_video.py_docs.md)

### `low_res_masks`

Occurrences: 6

Context: ...icted low-resolution masks. This is an alias for `low_res_masks`. These masks need to be post-processed         b...

[View in documentation](modular_sam2_video.py_docs.md)

### `low_res_multimasks`

Occurrences: 7

Context: ...       input_masks=input_masks,         )         low_res_multimasks, iou_scores, sam_output_tokens, object_score_logi...

[View in documentation](modular_sam2_video.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...eoConfig     base_model_prefix = "sam2_video"     main_input_name = "pixel_values"     input_modalities = "video"  ...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_decoder`

Occurrences: 1

Context: ...es, sam_output_tokens, object_score_logits = self.mask_decoder(             image_embeddings=image_embeddings[-1...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_decoder_attentions`

Occurrences: 2

Context: ...      Attentions weights of the vision model.     mask_decoder_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_decoder_config`

Occurrences: 13

Context: ...o initialize [`Sam2PromptEncoderConfig`].         mask_decoder_config (Union[`dict`, `Sam2MaskDecoderConfig`], *optiona...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_downsample`

Occurrences: 2

Context: ... mask decoder to generate a pointer.         self.mask_downsample = torch.nn.Conv2d(1, 1, kernel_size=4, stride=4) ...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_downsampler`

Occurrences: 2

Context: ...onfig.memory_encoder_output_channels         self.mask_downsampler = Sam2VideoMaskDownSampler(config)         self.f...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_downsampler_embed_dim`

Occurrences: 5

Context: ...f output channels for the memory encoder.         mask_downsampler_embed_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_downsampler_hidden_act`

Occurrences: 6

Context: ...he total stride for the mask downsampler.         mask_downsampler_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_downsampler_kernel_size`

Occurrences: 5

Context: ...ension of the mask downsampler embedding.         mask_downsampler_kernel_size (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_downsampler_padding`

Occurrences: 5

Context: ...     The stride for the mask downsampler.         mask_downsampler_padding (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_downsampler_stride`

Occurrences: 7

Context: ...The kernel size for the mask downsampler.         mask_downsampler_stride (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_downsampler_total_stride`

Occurrences: 5

Context: ...    The padding for the mask downsampler.         mask_downsampler_total_stride (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_for_mem`

Occurrences: 7

Context: ...           # binarize the mask logits             mask_for_mem = (pred_masks_high_res > 0).to(pred_masks_high_re...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_in_chans`

Occurrences: 4

Context: ...CT2FN[config.mask_downsampler_hidden_act]         mask_in_chans, mask_out_chans = 1, 1         for _ in range(num...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_input`

Occurrences: 2

Context: ...pointer         # In this method, we are treating mask_input as output, e.g. using it directly to create spati...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_input_size`

Occurrences: 2

Context: ... if input_masks.shape[-2:] != self.prompt_encoder.mask_input_size:                 input_masks = F.interpolate(    ...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_inputs`

Occurrences: 27

Context: ...ze or mask_W != self.target_size:                 mask_inputs = torch.nn.functional.interpolate(               ...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_inputs_float`

Occurrences: 3

Context: ... 20.0, -10.0  # sigmoid(-10.0)=4.5398e-05         mask_inputs_float = mask_inputs.to(backbone_features[0].dtype)     ...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_inputs_orig`

Occurrences: 5

Context: ...     mask_H, mask_W = mask.shape[-2:]             mask_inputs_orig = mask.to(device)             mask_inputs_orig = ...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_inputs_per_obj`

Occurrences: 7

Context: ...      self.point_inputs_per_obj = {}         self.mask_inputs_per_obj = {}          # Persistent model outputs/history ...

[View in documentation](modular_sam2_video.py_docs.md)

### `mask_out_chans`

Occurrences: 5

Context: ...sk_downsampler_hidden_act]         mask_in_chans, mask_out_chans = 1, 1         for _ in range(num_layers):       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `maskmem_features`

Occurrences: 14

Context: ...s:             raise ValueError(                 "maskmem_features in conditioning outputs cannot be empty when not ...

[View in documentation](modular_sam2_video.py_docs.md)

### `maskmem_pos_enc`

Occurrences: 10

Context: ...     spatial_memory_pos_embed = prev_output_data["maskmem_pos_enc"].to(device, non_blocking=True)              # Ad...

[View in documentation](modular_sam2_video.py_docs.md)

### `math`

Occurrences: 3

Context: ...r the License. """PyTorch SAM 2 model."""  import math from collections import OrderedDict from collecti...

[View in documentation](modular_sam2_video.py_docs.md)

### `max_frame_num_to_track`

Occurrences: 6

Context: ...   start_frame_idx: Optional[int] = None,         max_frame_num_to_track: Optional[int] = None,         reverse: bool = Fa...

[View in documentation](modular_sam2_video.py_docs.md)

### `max_object_pointers_in_encoder`

Occurrences: 6

Context: ...her to use multimask output for tracking.         max_object_pointers_in_encoder (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_sam2_video.py_docs.md)

### `max_object_pointers_to_use`

Occurrences: 10

Context: ...      Tuple of (temporal_offsets, pointer_tokens, max_object_pointers_to_use).         """         temporal_position_sign_mult...

[View in documentation](modular_sam2_video.py_docs.md)

### `max_temporal_diff`

Occurrences: 2

Context: ...ral_pos_encoding_for_object_pointers:             max_temporal_diff = float(max_object_pointers_to_use - 1)          ...

[View in documentation](modular_sam2_video.py_docs.md)

### `max_vision_features_cache_size`

Occurrences: 14

Context: ...device: Union[torch.device, str] = "cpu",         max_vision_features_cache_size: int = 1,     ):         self.inference_device = ...

[View in documentation](modular_sam2_video.py_docs.md)

### `mem_dim`

Occurrences: 9

Context: ...on_config.fpn_hidden_size)         )         self.mem_dim = config.memory_encoder_output_channels         s...

[View in documentation](modular_sam2_video.py_docs.md)

### `memories_to_concatenate`

Occurrences: 7

Context: ...s frames.          Returns:             Tuple of (memories_to_concatenate, memory_positional_embeddings_to_concatenate).   ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_attention`

Occurrences: 2

Context: ... self.image_size = config.image_size         self.memory_attention = Sam2VideoMemoryAttention(config)         self.m...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_attention_downsample_rate`

Occurrences: 6

Context: ... attention layer in the memory attention.         memory_attention_downsample_rate (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_attention_dropout`

Occurrences: 8

Context: ...d network in the memory attention module.         memory_attention_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_attention_feed_forward_hidden_act`

Occurrences: 5

Context: ...d network in the memory attention module.         memory_attention_feed_forward_hidden_act (`str`, *optional*, defaults to `"relu"`):       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_attention_feed_forward_hidden_size`

Occurrences: 6

Context: ...downsample rate for the attention layers.         memory_attention_feed_forward_hidden_size (`int`, *optional*, defaults to 2048):           ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_attention_hidden_size`

Occurrences: 8

Context: ... positional encoding for object pointers.         memory_attention_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_attention_num_attention_heads`

Occurrences: 7

Context: ...of layers in the memory attention module.         memory_attention_num_attention_heads (`int`, *optional*, defaults to 1):             N...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_attention_num_layers`

Occurrences: 5

Context: ...ty of the memory attention hidden states.         memory_attention_num_layers (`int`, *optional*, defaults to 4):             T...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_attention_rope_dropout`

Occurrences: 5

Context: ...e sizes for the Rope positional encoding.         memory_attention_rope_dropout (`float`, *optional*, defaults to 0.1):          ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_attention_rope_feat_sizes`

Occurrences: 8

Context: ...0):             The Rope theta parameter.         memory_attention_rope_feat_sizes (`list[int]`, *optional*, defaults to `[64, 64]`)...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_attention_rope_theta`

Occurrences: 5

Context: ...out rate for the memory attention module.         memory_attention_rope_theta (`float`, *optional*, defaults to 10000):        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_encoder`

Occurrences: 2

Context: ...n = Sam2VideoMemoryAttention(config)         self.memory_encoder = Sam2VideoMemoryEncoder(config)         self.no_...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_encoder_hidden_size`

Occurrences: 5

Context: ...ut rate for the Rope positional encoding.         memory_encoder_hidden_size (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_encoder_output_channels`

Occurrences: 6

Context: ...lity of the memory encoder hidden states.         memory_encoder_output_channels (`int`, *optional*, defaults to 64):             ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_features`

Occurrences: 2

Context: ...nels, H, W) -> (H*W, Batch, Channels)             memory_features = prev_output_data["maskmem_features"].to(device,...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_fuser`

Occurrences: 2

Context: ...en_size, hidden_size, kernel_size=1)         self.memory_fuser = Sam2VideoMemoryFuser(config)         self.posit...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_fuser_embed_dim`

Occurrences: 11

Context: ...The number of layers in the memory fuser.         memory_fuser_embed_dim (`int`, *optional*, defaults to 256):            ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_fuser_hidden_act`

Occurrences: 5

Context: ... for the layer scale in the memory fuser.         memory_fuser_hidden_act (`str`, *optional*, defaults to `"gelu"`):       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_fuser_intermediate_dim`

Occurrences: 6

Context: ... the embedding layer in the memory fuser.         memory_fuser_intermediate_dim (`int`, *optional*, defaults to 1024):           ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_fuser_kernel_size`

Occurrences: 5

Context: ...e intermediate layer in the memory fuser.         memory_fuser_kernel_size (`int`, *optional*, defaults to 7):             T...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_fuser_layer_scale_init_value`

Occurrences: 5

Context: ...        The padding for the memory fuser.         memory_fuser_layer_scale_init_value (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_fuser_num_layers`

Occurrences: 5

Context: ...ivation function in the mask downsampler.         memory_fuser_num_layers (`int`, *optional*, defaults to 2):             T...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_fuser_padding`

Occurrences: 5

Context: ...    The kernel size for the memory fuser.         memory_fuser_padding (`int`, *optional*, defaults to 3):             T...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_posision_embeddings`

Occurrences: 6

Context: ...tion_embeddings: Optional[Tensor] = None,         memory_posision_embeddings: Optional[Tensor] = None,         num_object_poin...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_positional_embeddings_to_concatenate`

Occurrences: 7

Context: ...s:             Tuple of (memories_to_concatenate, memory_positional_embeddings_to_concatenate).         """         memories_to_concatenate = [...

[View in documentation](modular_sam2_video.py_docs.md)

### `memory_temporal_positional_encoding`

Occurrences: 5

Context: ...memory_positional_encoding)             if module.memory_temporal_positional_encoding is not None:                 init.zeros_(module.m...

[View in documentation](modular_sam2_video.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...oder_config, mask_decoder_config)     ```"""      model_type = "sam2_video"     sub_configs = {         "visio...

[View in documentation](modular_sam2_video.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modular_sam2_video.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_sam2_video.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_sam2_video.py_docs.md)

### `multimask_max_pt_num`

Occurrences: 5

Context: ...er of points to trigger multimask output.         multimask_max_pt_num (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_sam2_video.py_docs.md)

### `multimask_min_pt_num`

Occurrences: 5

Context: ... output multiple masks from the SAM head.         multimask_min_pt_num (`int`, *optional*, defaults to 0):             T...

[View in documentation](modular_sam2_video.py_docs.md)

### `multimask_output`

Occurrences: 11

Context: ...ings: Optional[torch.FloatTensor] = None,         multimask_output: bool = True,         attention_similarity: Optio...

[View in documentation](modular_sam2_video.py_docs.md)

### `multimask_output_for_tracking`

Occurrences: 5

Context: ...er of points to trigger multimask output.         multimask_output_for_tracking (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `multimask_output_in_sam`

Occurrences: 5

Context: ... enable spatial embedding for occlusions.         multimask_output_in_sam (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `nb_dim`

Occurrences: 5

Context: ... torch.tensor(mask, dtype=torch.bool)             nb_dim = mask.dim()             if nb_dim > 4 or nb_dim ...

[View in documentation](modular_sam2_video.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...under mask input         iou_scores = mask_inputs.new_ones(mask_inputs.size(0), 1).to(backbone_features[0].d...

[View in documentation](modular_sam2_video.py_docs.md)

### `new_shape`

Occurrences: 4

Context: ..._size, point_batch_size = query.shape[:2]         new_shape = (batch_size * point_batch_size, -1, self.num_at...

[View in documentation](modular_sam2_video.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...      object_pointers_pos_embed = object_pointers.new_zeros(                 len(temporal_offsets), batch_siz...

[View in documentation](modular_sam2_video.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...   _supports_attention_backend = True      @torch.no_grad()     def _init_weights(self, module):         su...

[View in documentation](modular_sam2_video.py_docs.md)

### `no_memory_embedding`

Occurrences: 2

Context: ...       feature_maps[-1] = feature_maps[-1] + self.no_memory_embedding              # reshape feature maps to the same s...

[View in documentation](modular_sam2_video.py_docs.md)

### `no_memory_positional_encoding`

Occurrences: 3

Context: ...ce(module, Sam2VideoModel):             if module.no_memory_positional_encoding is not None:                 init.zeros_(module.n...

[View in documentation](modular_sam2_video.py_docs.md)

### `no_object_pointer`

Occurrences: 5

Context: ...mporal_positional_encoding)             if module.no_object_pointer is not None:                 init.zeros_(module.n...

[View in documentation](modular_sam2_video.py_docs.md)

### `non_blocking`

Occurrences: 12

Context: ...ched[key] = value.to(self.inference_state_device, non_blocking=True)             elif isinstance(value, (list, t...

[View in documentation](modular_sam2_video.py_docs.md)

### `non_cond_frame_outputs`

Occurrences: 5

Context: ...           "cond_frame_outputs": {},             "non_cond_frame_outputs": {},         }         self.frames_tracked_per_o...

[View in documentation](modular_sam2_video.py_docs.md)

### `normalized_temporal_diffs`

Occurrences: 2

Context: ...ifferences before sine PE calculation             normalized_temporal_diffs = (                 torch.tensor(temporal_offsets...

[View in documentation](modular_sam2_video.py_docs.md)

### `normed_output`

Occurrences: 4

Context: ...num_object_pointer_tokens,             )          normed_output = self.layer_norm(output)          # Convert back...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...fig.memory_attention_downsample_rate         self.num_attention_heads = config.memory_attention_num_attention_heads    ...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_boxes`

Occurrences: 1

Context: ...boxes (`torch.FloatTensor` of shape `(batch_size, num_boxes, 4)`):             Input boxes for the points, th...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_boxes_per_image`

Occurrences: 1

Context: ...boxes (`torch.FloatTensor` of shape `(batch_size, num_boxes_per_image, 4)`):                 Optional input boxes for t...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_channels`

Occurrences: 9

Context: ...ers_to_use: int,         batch_size: int,         num_channels: int,         device: torch.device,     ) -> tupl...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_frames`

Occurrences: 6

Context: ...f.obj_with_new_inputs = []      @property     def num_frames(self) -> Optional[int]:         return len(self.p...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length, sequence_length)`.         Atte...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_k_exclude_rope`

Occurrences: 10

Context: ...    cos: torch.Tensor,     sin: torch.Tensor,     num_k_exclude_rope: int = 0,     repeat_freqs_k: bool = False, ) -> ...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...VideoConfig):         super().__init__()          num_layers = int(math.log2(config.mask_downsampler_total_str...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_maskmem`

Occurrences: 11

Context: ...d deviation for parameter initialization.         num_maskmem (`int`, *optional*, defaults to 7):             T...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_masks`

Occurrences: 4

Context: ...tTensor` of shape `(batch_size, point_batch_size, num_masks)`):         The Intersection over Union (IoU) sco...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_object_pointer_tokens`

Occurrences: 7

Context: ...sion_embeddings: Optional[Tensor] = None,         num_object_pointer_tokens: int = 0,     ):         """         Args:       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_objects`

Occurrences: 8

Context: ...       elif input_points is not None:             num_objects = input_points.shape[1]         elif input_boxes ...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_points`

Occurrences: 2

Context: ...oints (`torch.FloatTensor` of shape `(batch_size, num_points, 2)`):             Input 2D spatial points, this ...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_points_per_image`

Occurrences: 2

Context: ...tTensor` of shape `(batch_size, point_batch_size, num_points_per_image, 2)`):                 Optional input points for ...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_pos_feats`

Occurrences: 1

Context: ...osition_encoding = Sam2VideoPositionEmbeddingSine(num_pos_feats=output_channels // 2, normalize=True)         sel...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_pts`

Occurrences: 2

Context: ... use multimask output in the SAM head."""         num_pts = 0 if point_inputs is None else point_inputs["po...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_splits`

Occurrences: 4

Context: ...inters and repeat positional encoding             num_splits = num_channels // self.mem_dim             object...

[View in documentation](modular_sam2_video.py_docs.md)

### `num_total_frames`

Occurrences: 8

Context: ...    obj_idx: int,         frame_idx: int,         num_total_frames: int,         device: torch.device,         track...

[View in documentation](modular_sam2_video.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...s from typing import Any, Optional, Union  import numpy as np import torch import torch.nn as nn import t...

[View in documentation](modular_sam2_video.py_docs.md)

### `o_proj`

Occurrences: 2

Context: ...r(self.kv_in_dim, self.internal_dim)         self.o_proj = nn.Linear(self.internal_dim, self.hidden_size) ...

[View in documentation](modular_sam2_video.py_docs.md)

### `obj_id`

Occurrences: 11

Context: ...  # Object management     def obj_id_to_idx(self, obj_id: int) -> int:         """Map object ID to index, ...

[View in documentation](modular_sam2_video.py_docs.md)

### `obj_id_to_idx`

Occurrences: 3

Context: ...t None else None      # Object management     def obj_id_to_idx(self, obj_id: int) -> int:         """Map object ...

[View in documentation](modular_sam2_video.py_docs.md)

### `obj_ids`

Occurrences: 30

Context: ... self._obj_idx_to_id = OrderedDict()         self.obj_ids = []          # Persistent user inputs         se...

[View in documentation](modular_sam2_video.py_docs.md)

### `obj_idx`

Occurrences: 64

Context: ...o index, creating new entry if needed."""         obj_idx = self._obj_id_to_idx.get(obj_id, None)         i...

[View in documentation](modular_sam2_video.py_docs.md)

### `obj_idx_to_id`

Occurrences: 2

Context: ...     # Video Inference specific functions     def obj_idx_to_id(self, obj_idx: int) -> int:         """Map model-...

[View in documentation](modular_sam2_video.py_docs.md)

### `obj_output_dict`

Occurrences: 2

Context: ...= [                 frame_idx                 for obj_output_dict in inference_session.output_dict_per_obj.values()...

[View in documentation](modular_sam2_video.py_docs.md)

### `obj_with_new_inputs`

Occurrences: 7

Context: ... = {}          # Session state flags         self.obj_with_new_inputs = []      @property     def num_frames(self) -> O...

[View in documentation](modular_sam2_video.py_docs.md)

### `object_batch_inds`

Occurrences: 4

Context: ...e, device=high_res_multimasks.device)             object_batch_inds = torch.arange(num_objects, device=high_res_multi...

[View in documentation](modular_sam2_video.py_docs.md)

### `object_pointer`

Occurrences: 24

Context: ...inference state device         if output_key in ["object_pointer", "object_score_logits"]:  # Small tensors       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `object_pointer_proj`

Occurrences: 2

Context: ...ns to turn them into object pointers         self.object_pointer_proj = Sam2VideoFeedForward(self.hidden_dim, self.hidd...

[View in documentation](modular_sam2_video.py_docs.md)

### `object_pointers`

Occurrences: 14

Context: ...beddings.          Returns:             Tuple of (object_pointers, object_pointers_pos_embed).         """         ...

[View in documentation](modular_sam2_video.py_docs.md)

### `object_pointers_pos_embed`

Occurrences: 8

Context: ...  Returns:             Tuple of (object_pointers, object_pointers_pos_embed).         """         if not pointer_tokens:     ...

[View in documentation](modular_sam2_video.py_docs.md)

### `object_score_logits`

Occurrences: 16

Context: ...vice         if output_key in ["object_pointer", "object_score_logits"]:  # Small tensors             self.output_dict_...

[View in documentation](modular_sam2_video.py_docs.md)

### `object_scores`

Occurrences: 1

Context: ...ppears or not instead of relying         # on the object_scores from the SAM decoder.         is_obj_appearing = ...

[View in documentation](modular_sam2_video.py_docs.md)

### `occlusion_spatial_embedding_parameter`

Occurrences: 6

Context: ..._(module.no_object_pointer)             if module.occlusion_spatial_embedding_parameter is not None:                 init.zeros_(module.o...

[View in documentation](modular_sam2_video.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ..._labels is None:             input_labels = torch.ones_like(input_points[:, :, :, 0], dtype=torch.int, device...

[View in documentation](modular_sam2_video.py_docs.md)

### `original_size`

Occurrences: 9

Context: ...np.ndarray], list[torch.Tensor]]] = None,         original_size: Optional[tuple[int, int]] = None,         clear_...

[View in documentation](modular_sam2_video.py_docs.md)

### `original_sizes`

Occurrences: 5

Context: ...eos[0]             video_height = processed_video.original_sizes[0][0]             video_width = processed_video.o...

[View in documentation](modular_sam2_video.py_docs.md)

### `out_bias`

Occurrences: 3

Context: ...to 0/1 in prob after sigmoid).         out_scale, out_bias = 20.0, -10.0  # sigmoid(-10.0)=4.5398e-05       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `out_channels`

Occurrences: 3

Context: ...(self, config: Sam2VideoConfig, in_channels: int, out_channels: int):         super().__init__()         self.co...

[View in documentation](modular_sam2_video.py_docs.md)

### `out_data`

Occurrences: 5

Context: ...ame_idx)             }          for temporal_idx, out_data in eligible_conditioning_outputs.items():        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `out_scale`

Occurrences: 3

Context: ...very close to 0/1 in prob after sigmoid).         out_scale, out_bias = 20.0, -10.0  # sigmoid(-10.0)=4.5398e...

[View in documentation](modular_sam2_video.py_docs.md)

### `output_attentions`

Occurrences: 2

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True`):         Tuple of `torch.FloatTensor` (one...

[View in documentation](modular_sam2_video.py_docs.md)

### `output_channels`

Occurrences: 4

Context: ..._size = config.memory_encoder_hidden_size         output_channels = config.memory_encoder_output_channels         s...

[View in documentation](modular_sam2_video.py_docs.md)

### `output_data`

Occurrences: 4

Context: ...s:             List of (relative_temporal_offset, output_data) tuples.         """         temporal_positions_a...

[View in documentation](modular_sam2_video.py_docs.md)

### `output_dict_per_obj`

Occurrences: 15

Context: ...  # Persistent model outputs/history         self.output_dict_per_obj = {}         self.frames_tracked_per_obj = {}    ...

[View in documentation](modular_sam2_video.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True`):         Tuple of `torch.FloatTensor` (one...

[View in documentation](modular_sam2_video.py_docs.md)

### `output_key`

Occurrences: 11

Context: ...    obj_idx: int,         frame_idx: int,         output_key: Optional[str] = None,         output_value: Opti...

[View in documentation](modular_sam2_video.py_docs.md)

### `output_value`

Occurrences: 9

Context: ...        output_key: Optional[str] = None,         output_value: Optional[Union[torch.Tensor, dict]] = None,     ...

[View in documentation](modular_sam2_video.py_docs.md)

### `past`

Occurrences: 2

Context: ...ect pointers and their positional embeddings from past frames.          Returns:             Tuple of (t...

[View in documentation](modular_sam2_video.py_docs.md)

### `pe_dim`

Occurrences: 3

Context: ...as in the original Transformer paper.     """     pe_dim = dim // 2     dim_t = torch.arange(pe_dim, dtype...

[View in documentation](modular_sam2_video.py_docs.md)

### `pix_feat`

Occurrences: 8

Context: ... a SAM prompt encoder + mask decoder.             pix_feat = current_vision_feats[-1].permute(1, 2, 0)      ...

[View in documentation](modular_sam2_video.py_docs.md)

### `pixel_features`

Occurrences: 1

Context: ...ks = self.mask_downsampler(masks)         ## Fuse pixel_features and downsampled masks          vision_features = ...

[View in documentation](modular_sam2_video.py_docs.md)

### `pixel_values`

Occurrences: 18

Context: ...ideo frame management     def add_new_frame(self, pixel_values: torch.Tensor, frame_idx: Optional[int] = None) -...

[View in documentation](modular_sam2_video.py_docs.md)

### `pixel_values_video`

Occurrences: 3

Context: ..._device is not None else inference_device         pixel_values_video = None         video_height = None         video_...

[View in documentation](modular_sam2_video.py_docs.md)

### `pixel_values_videos`

Occurrences: 1

Context: ...             pixel_values_video = processed_video.pixel_values_videos[0]             video_height = processed_video.ori...

[View in documentation](modular_sam2_video.py_docs.md)

### `point_batch_size`

Occurrences: 13

Context: ...cores (`torch.FloatTensor` of shape `(batch_size, point_batch_size, num_masks)`):         The Intersection over Unio...

[View in documentation](modular_sam2_video.py_docs.md)

### `point_coords`

Occurrences: 3

Context: ...ch.cat(                         [existing_points["point_coords"].to(input_points_for_obj.device), input_points_f...

[View in documentation](modular_sam2_video.py_docs.md)

### `point_inputs`

Occurrences: 20

Context: ...for_obj], dim=2                     )             point_inputs = {                 "point_coords": input_points_...

[View in documentation](modular_sam2_video.py_docs.md)

### `point_inputs_per_obj`

Occurrences: 8

Context: ...[]          # Persistent user inputs         self.point_inputs_per_obj = {}         self.mask_inputs_per_obj = {}       ...

[View in documentation](modular_sam2_video.py_docs.md)

### `point_labels`

Occurrences: 4

Context: ...ch.cat(                         [existing_points["point_labels"].to(input_labels_for_obj.device), input_labels_f...

[View in documentation](modular_sam2_video.py_docs.md)

### `point_pad_value`

Occurrences: 4

Context: ...size) to which the image will be resized.         point_pad_value (`int`, *optional*, defaults to -10):            ...

[View in documentation](modular_sam2_video.py_docs.md)

### `pointer_tokens`

Occurrences: 11

Context: ... Returns:             Tuple of (temporal_offsets, pointer_tokens, max_object_pointers_to_use).         """        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `pointer_tpos_dim`

Occurrences: 2

Context: ...poral positional encoding of pointers             pointer_tpos_dim = num_channels              # Normalize temporal ...

[View in documentation](modular_sam2_video.py_docs.md)

### `pos_embed`

Occurrences: 5

Context: ...= temperature ** (2 * (dim_t // 2) / pe_dim)      pos_embed = pos_inds.unsqueeze(-1) / dim_t     pos_embed = ...

[View in documentation](modular_sam2_video.py_docs.md)

### `pos_inds`

Occurrences: 3

Context: ...jects NO_OBJ_SCORE = -1024.0   def get_1d_sine_pe(pos_inds, dim, temperature=10000):     """     Get 1D sine...

[View in documentation](modular_sam2_video.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...orch.Tensor,         value: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         num_k...

[View in documentation](modular_sam2_video.py_docs.md)

### `position_encoding`

Occurrences: 2

Context: ...fuser = Sam2VideoMemoryFuser(config)         self.position_encoding = Sam2VideoPositionEmbeddingSine(num_pos_feats=ou...

[View in documentation](modular_sam2_video.py_docs.md)

### `positional_embedding`

Occurrences: 3

Context: ...keys = {         "prompt_encoder.shared_embedding.positional_embedding": "shared_image_embedding.positional_embedding"  ...

[View in documentation](modular_sam2_video.py_docs.md)

### `possibly`

Occurrences: 1

Context: ...BJ_SCORE,         )          # convert masks from possibly bfloat16 (or float16) to float32         # (older...

[View in documentation](modular_sam2_video.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...meter(torch.zeros(1, self.mem_dim))          self.post_init()      @torch.no_grad()     def get_prompt_embedd...

[View in documentation](modular_sam2_video.py_docs.md)

### `pred_masks`

Occurrences: 14

Context: ...er Union (IoU) scores of the predicted masks.     pred_masks (`torch.FloatTensor` of shape `(batch_size, point...

[View in documentation](modular_sam2_video.py_docs.md)

### `pred_masks_high_res`

Occurrences: 6

Context: ...n_feats=current_vision_feats[-1],                 pred_masks_high_res=sam_outputs.high_res_masks,                 objec...

[View in documentation](modular_sam2_video.py_docs.md)

### `pred_masks_per_obj`

Occurrences: 5

Context: ...objects = inference_session.get_obj_num()         pred_masks_per_obj = [None] * num_objects         # Note: We avoid b...

[View in documentation](modular_sam2_video.py_docs.md)

### `prev_output_data`

Occurrences: 4

Context: ...enate = []          for relative_temporal_offset, prev_output_data in temporal_positions_and_previous_outputs:      ...

[View in documentation](modular_sam2_video.py_docs.md)

### `prev_sam_mask_logits`

Occurrences: 4

Context: ...rse: bool,         run_mem_encoder: bool,         prev_sam_mask_logits: Optional[torch.Tensor] = None,         streaming...

[View in documentation](modular_sam2_video.py_docs.md)

### `previous`

Occurrences: 5

Context: ...askmem = num_maskmem  # default 1 input frame + 6 previous frames         self.image_size = image_size      ...

[View in documentation](modular_sam2_video.py_docs.md)

### `previous_frame_idx`

Occurrences: 3

Context: ...    if not track_in_reverse_time:                 previous_frame_idx = frame_idx - relative_temporal_offset           ...

[View in documentation](modular_sam2_video.py_docs.md)

### `process_new_mask_for_video_frame`

Occurrences: 2

Context: ... input_masks is not None:             return self.process_new_mask_for_video_frame(inference_session, frame_idx, obj_ids, input_mask...

[View in documentation](modular_sam2_video.py_docs.md)

### `process_new_points_or_boxes_for_video_frame`

Occurrences: 2

Context: ...nput_masks)         else:             return self.process_new_points_or_boxes_for_video_frame(                 inference_session,              ...

[View in documentation](modular_sam2_video.py_docs.md)

### `processed_frames`

Occurrences: 9

Context: ...ith torch.cat when adding new frames         self.processed_frames = (             dict(enumerate(video.to(video_sto...

[View in documentation](modular_sam2_video.py_docs.md)

### `processed_video`

Occurrences: 4

Context: ... = None         if video is not None:             processed_video = self.video_processor(videos=video, device=proce...

[View in documentation](modular_sam2_video.py_docs.md)

### `processing_device`

Occurrences: 6

Context: ...ional[Union[str, "torch.device"]] = None,         processing_device: Optional[Union[str, "torch.device"]] = None,    ...

[View in documentation](modular_sam2_video.py_docs.md)

### `processing_order`

Occurrences: 4

Context: ...          if start_frame_idx > 0:                 processing_order = range(start_frame_idx, end_frame_idx - 1, -1)  ...

[View in documentation](modular_sam2_video.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ProcessorMixin, Unpack from ...utils impor...

[View in documentation](modular_sam2_video.py_docs.md)

### `projected_sine_pe`

Occurrences: 2

Context: ...r_tpos_dim).to(object_pointers.dtype)             projected_sine_pe = self.temporal_positional_encoding_projection_la...

[View in documentation](modular_sam2_video.py_docs.md)

### `prompt_encoder`

Occurrences: 6

Context: ...deo", "text"]     _tied_weights_keys = {         "prompt_encoder.shared_embedding.positional_embedding": "shared_i...

[View in documentation](modular_sam2_video.py_docs.md)

### `prompt_encoder_config`

Occurrences: 13

Context: ... used to initialize [`Sam2VisionConfig`].         prompt_encoder_config (Union[`dict`, `Sam2PromptEncoderConfig`], *optio...

[View in documentation](modular_sam2_video.py_docs.md)

### `prompt_output`

Occurrences: 2

Context: ...masks for the prompt encoder.         """         prompt_output = self.prompt_encoder(             input_points=i...

[View in documentation](modular_sam2_video.py_docs.md)

### `propagate_in_video_iterator`

Occurrences: 1

Context: ...nOutput for each frame.         """     )     def propagate_in_video_iterator(         self,         inference_session: Sam2Vid...

[View in documentation](modular_sam2_video.py_docs.md)

### `q_embed`

Occurrences: 7

Context: ... leads to ~1e-07 max diff and ~1e-09 avg diff for q_embed and k_embed from the original implementation, mos...

[View in documentation](modular_sam2_video.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...m is not None else self.hidden_size          self.q_proj = nn.Linear(self.hidden_size, self.internal_dim) ...

[View in documentation](modular_sam2_video.py_docs.md)

### `ref_frame_idx`

Occurrences: 4

Context: ...range(1, max_object_pointers_to_use):             ref_frame_idx = frame_idx + t_diff_offset if track_in_reverse_t...

[View in documentation](modular_sam2_video.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...ngs as we have a fixed feature shape         self.register_buffer("rope_embeddings_cos", inv_freq.cos(), persistent...

[View in documentation](modular_sam2_video.py_docs.md)

### `relative_temporal_offset`

Occurrences: 8

Context: ...g outputs.          Returns:             List of (relative_temporal_offset, output_data) tuples.         """         tempora...

[View in documentation](modular_sam2_video.py_docs.md)

### `remove_mask_inputs`

Occurrences: 2

Context: ...=self.dtype, non_blocking=True         )      def remove_mask_inputs(self, obj_idx: int, frame_idx: int):         """R...

[View in documentation](modular_sam2_video.py_docs.md)

### `remove_point_inputs`

Occurrences: 2

Context: ..._obj[obj_idx][frame_idx] = device_inputs      def remove_point_inputs(self, obj_idx: int, frame_idx: int):         """R...

[View in documentation](modular_sam2_video.py_docs.md)

### `repeat_factor`

Occurrences: 3

Context: ...peat cos/sin to match key sequence length         repeat_factor = k_rot.shape[-2] // q.shape[-2]         cos_k = ...

[View in documentation](modular_sam2_video.py_docs.md)

### `repeat_freqs_k`

Occurrences: 4

Context: ...orch.Tensor,     num_k_exclude_rope: int = 0,     repeat_freqs_k: bool = False, ) -> tuple[torch.Tensor, torch.Ten...

[View in documentation](modular_sam2_video.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ..._x, freqs_y], dim=-1)         inv_freq = inv_freq.repeat_interleave(2, dim=-1)         # directly register the cos an...

[View in documentation](modular_sam2_video.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ....ones(config.memory_fuser_embed_dim),             requires_grad=True,         )      def forward(self, hidden_sta...

[View in documentation](modular_sam2_video.py_docs.md)

### `reset_inference_session`

Occurrences: 1

Context: ...Note: cache and video data are preserved      def reset_inference_session(self):         """Reset tracking data and cache."...

[View in documentation](modular_sam2_video.py_docs.md)

### `reset_tracking_data`

Occurrences: 1

Context: ...elf.inference_device, non_blocking=True)      def reset_tracking_data(self):         """Reset tracking data but keep ca...

[View in documentation](modular_sam2_video.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...processor(videos=video, device=processing_device, return_tensors="pt")             pixel_values_video = processed_...

[View in documentation](modular_sam2_video.py_docs.md)

### `rope_embeddings_cos`

Occurrences: 2

Context: ...fixed feature shape         self.register_buffer("rope_embeddings_cos", inv_freq.cos(), persistent=False)         self....

[View in documentation](modular_sam2_video.py_docs.md)

### `rope_embeddings_sin`

Occurrences: 2

Context: ..., persistent=False)         self.register_buffer("rope_embeddings_sin", inv_freq.sin(), persistent=False)      @torch.n...

[View in documentation](modular_sam2_video.py_docs.md)

### `rope_k_repeat`

Occurrences: 5

Context: ...         kv_in_dim: Optional[int] = None,         rope_k_repeat=False,     ):         super().__init__()         ...

[View in documentation](modular_sam2_video.py_docs.md)

### `rope_position_embeddings`

Occurrences: 6

Context: ...sor,         key_point_embedding: Tensor,         rope_position_embeddings: tuple[Tensor, Tensor],         num_k_exclude_rop...

[View in documentation](modular_sam2_video.py_docs.md)

### `rotary_emb`

Occurrences: 2

Context: ...config.memory_attention_hidden_size)         self.rotary_emb = Sam2VideoVisionRotaryEmbedding(config=config)  ...

[View in documentation](modular_sam2_video.py_docs.md)

### `rotate_pairwise`

Occurrences: 3

Context: ...pe_embeddings_cos, self.rope_embeddings_sin   def rotate_pairwise(x):     """     pairwise rotation of the hidden d...

[View in documentation](modular_sam2_video.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...y_positions = torch.div(flattened_indices, end_x, rounding_mode="floor")         freqs_x = torch.outer(x_position...

[View in documentation](modular_sam2_video.py_docs.md)

### `run_mem_encoder`

Occurrences: 4

Context: ...nal[torch.Tensor],         reverse: bool,         run_mem_encoder: bool,         prev_sam_mask_logits: Optional[tor...

[View in documentation](modular_sam2_video.py_docs.md)

### `sam_output_token`

Occurrences: 3

Context: ...  .to(low_res_multimasks.dtype)         )         sam_output_token = sam_output_tokens[:, :, 0]         if multimask...

[View in documentation](modular_sam2_video.py_docs.md)

### `sam_output_tokens`

Occurrences: 4

Context: ...        )         low_res_multimasks, iou_scores, sam_output_tokens, object_score_logits = self.mask_decoder(        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `sam_outputs`

Occurrences: 7

Context: ...im, *self.backbone_feature_sizes[-1])             sam_outputs = self._use_mask_as_output(pix_feat, high_res_fea...

[View in documentation](modular_sam2_video.py_docs.md)

### `selected`

Occurrences: 2

Context: ...l without direct user input.         # Frames are selected with a stride, prioritizing the most recent ones....

[View in documentation](modular_sam2_video.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ... config.memory_attention_hidden_size         self.self_attn = Sam2VideoRoPEAttention(config)         self.cro...

[View in documentation](modular_sam2_video.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...     Args:         q: Query tensor of shape (..., seq_len, head_dim)         k: Key tensor of shape (..., s...

[View in documentation](modular_sam2_video.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length, sequence_length)`.         Attentions weights of...

[View in documentation](modular_sam2_video.py_docs.md)

### `shared_embedding`

Occurrences: 2

Context: ...   _tied_weights_keys = {         "prompt_encoder.shared_embedding.positional_embedding": "shared_image_embedding.po...

[View in documentation](modular_sam2_video.py_docs.md)

### `shared_image_embedding`

Occurrences: 1

Context: ..._encoder.shared_embedding.positional_embedding": "shared_image_embedding.positional_embedding"     }     # need to be igno...

[View in documentation](modular_sam2_video.py_docs.md)

### `sigmoid_bias_for_mem_enc`

Occurrences: 5

Context: ...e sigmoid function in the memory encoder.         sigmoid_bias_for_mem_enc (`float`, *optional*, defaults to -10.0):        ...

[View in documentation](modular_sam2_video.py_docs.md)

### `sigmoid_scale_for_mem_enc`

Occurrences: 5

Context: ...            The size of the input images.         sigmoid_scale_for_mem_enc (`float`, *optional*, defaults to 20.0):         ...

[View in documentation](modular_sam2_video.py_docs.md)

### `sin_k`

Occurrences: 3

Context: ...os_k = cos.repeat(1, 1, repeat_factor, 1)         sin_k = sin.repeat(1, 1, repeat_factor, 1)     else:   ...

[View in documentation](modular_sam2_video.py_docs.md)

### `sine_pe`

Occurrences: 2

Context: ...32) / max_temporal_diff             )             sine_pe = get_1d_sine_pe(normalized_temporal_diffs, dim=p...

[View in documentation](modular_sam2_video.py_docs.md)

### `sparse_embeddings`

Occurrences: 2

Context: ...                 ).to(input_masks.dtype)          sparse_embeddings, dense_embeddings = self.prompt_encoder(         ...

[View in documentation](modular_sam2_video.py_docs.md)

### `sparse_prompt_embeddings`

Occurrences: 1

Context: ...beddings=image_positional_embeddings,             sparse_prompt_embeddings=sparse_embeddings,             dense_prompt_embed...

[View in documentation](modular_sam2_video.py_docs.md)

### `spatial_memory_pos_embed`

Occurrences: 2

Context: ...ncoding (potentially from CPU to GPU)             spatial_memory_pos_embed = prev_output_data["maskmem_pos_enc"].to(device, ...

[View in documentation](modular_sam2_video.py_docs.md)

### `start_dim`

Occurrences: 1

Context: ...rch.stack((-x2, x1), dim=-1)     return x.flatten(start_dim=-2)   # TODO: This leads to ~1e-07 max diff and ~...

[View in documentation](modular_sam2_video.py_docs.md)

### `start_frame_idx`

Occurrences: 9

Context: ...rence_session: Sam2VideoInferenceSession,         start_frame_idx: Optional[int] = None,         max_frame_num_to_t...

[View in documentation](modular_sam2_video.py_docs.md)

### `storage_key`

Occurrences: 7

Context: ... is for a conditioning frame.         """         storage_key = "cond_frame_outputs" if is_conditioning_frame e...

[View in documentation](modular_sam2_video.py_docs.md)

### `store_output`

Occurrences: 3

Context: ...ut management with smart device placement     def store_output(         self,         obj_idx: int,         fram...

[View in documentation](modular_sam2_video.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...ig)     ```"""      model_type = "sam2_video"     sub_configs = {         "vision_config": AutoConfig,         ...

[View in documentation](modular_sam2_video.py_docs.md)

### `t_diff_offset`

Occurrences: 4

Context: ...up to max_object_pointers_to_use - 1)         for t_diff_offset in range(1, max_object_pointers_to_use):         ...

[View in documentation](modular_sam2_video.py_docs.md)

### `target_embedding`

Occurrences: 4

Context: ...rity: Optional[torch.FloatTensor] = None,         target_embedding: Optional[torch.FloatTensor] = None,         **kw...

[View in documentation](modular_sam2_video.py_docs.md)

### `target_size`

Occurrences: 11

Context: ... instance of [`Sam2VideoVideoProcessor`].         target_size (`int`, *optional*):             The target size ...

[View in documentation](modular_sam2_video.py_docs.md)

### `temporal_difference`

Occurrences: 2

Context: ...ligible_conditioning_outputs.items():             temporal_difference = (frame_idx - temporal_idx) * temporal_position_...

[View in documentation](modular_sam2_video.py_docs.md)

### `temporal_idx`

Occurrences: 6

Context: ...eligible_conditioning_outputs = {                 temporal_idx: out                 for temporal_idx, out in con...

[View in documentation](modular_sam2_video.py_docs.md)

### `temporal_offsets`

Occurrences: 10

Context: ...t frames.          Returns:             Tuple of (temporal_offsets, pointer_tokens, max_object_pointers_to_use).    ...

[View in documentation](modular_sam2_video.py_docs.md)

### `temporal_position`

Occurrences: 1

Context: ...nditioning_frame"             )          # Store (temporal_position, output_data) tuples         temporal_positions_a...

[View in documentation](modular_sam2_video.py_docs.md)

### `temporal_position_sign_multiplier`

Occurrences: 2

Context: ... max_object_pointers_to_use).         """         temporal_position_sign_multiplier = -1 if track_in_reverse_time else 1          # D...

[View in documentation](modular_sam2_video.py_docs.md)

### `temporal_positional_encoding_projection_layer`

Occurrences: 3

Context: ...with spatial positional encoding             self.temporal_positional_encoding_projection_layer = torch.nn.Linear(self.hidden_dim, self.mem_dim) ...

[View in documentation](modular_sam2_video.py_docs.md)

### `temporal_positions_and_previous_outputs`

Occurrences: 8

Context: ..._offset, output_data) tuples.         """         temporal_positions_and_previous_outputs = []          # Add conditioning frame outputs (n...

[View in documentation](modular_sam2_video.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...    prompt_encoder_config = prompt_encoder_config.to_dict()         if isinstance(mask_decoder_config, Sam2...

[View in documentation](modular_sam2_video.py_docs.md)

### `torch`

Occurrences: 226

Context: ...t Any, Optional, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_sam2_video.py_docs.md)

### `torch.nn`

Occurrences: 10

Context: ...al, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional as F from torch ...

[View in documentation](modular_sam2_video.py_docs.md)

### `torch.nn.functional`

Occurrences: 2

Context: ...y as np import torch import torch.nn as nn import torch.nn.functional as F from torch import Tensor from tqdm import tq...

[View in documentation](modular_sam2_video.py_docs.md)

### `total_stride`

Occurrences: 1

Context: ...):     """     Progressively downsample a mask by total_stride, each time by stride.     Note that LayerNorm is ...

[View in documentation](modular_sam2_video.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ....nn.functional as F from torch import Tensor from tqdm import tqdm  from ... import initialization as in...

[View in documentation](modular_sam2_video.py_docs.md)

### `track_in_reverse_time`

Occurrences: 11

Context: ...    obj_idx: int,         frame_idx: int,         track_in_reverse_time: bool = False,     ) -> list[tuple[int, dict]]:  ...

[View in documentation](modular_sam2_video.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...uments.      Example:      ```python     >>> from transformers import (     ...     Sam2VisionConfig,     ...   ...

[View in documentation](modular_sam2_video.py_docs.md)

### `type_as`

Occurrences: 3

Context: ...ht be empty due to dropout         return q_embed.type_as(q), torch.cat([k_rot, k_pass], dim=-2)      # Han...

[View in documentation](modular_sam2_video.py_docs.md)

### `typing`

Occurrences: 1

Context: ..., Iterator from dataclasses import dataclass from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modular_sam2_video.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...r(self.kv_in_dim, self.internal_dim)         self.v_proj = nn.Linear(self.kv_in_dim, self.internal_dim)   ...

[View in documentation](modular_sam2_video.py_docs.md)

### `video.`

Occurrences: 1

Context: ...f.processed_frames = (             dict(enumerate(video.to(video_storage_device, dtype=dtype))) if video i...

[View in documentation](modular_sam2_video.py_docs.md)

### `video_height`

Occurrences: 11

Context: ...ocess. No need to provide when streaming.         video_height (`int`, *optional*):             The height of th...

[View in documentation](modular_sam2_video.py_docs.md)

### `video_processor`

Occurrences: 4

Context: ...n instance of [`Sam2ImageProcessorFast`].         video_processor (`Sam2VideoVideoProcessor`):             An insta...

[View in documentation](modular_sam2_video.py_docs.md)

### `video_storage_device`

Occurrences: 14

Context: ...e device to store the inference state on.         video_storage_device (`torch.device`, *optional*, defaults to `"cpu"`)...

[View in documentation](modular_sam2_video.py_docs.md)

### `video_utils`

Occurrences: 1

Context: ...import OutputRecorder, TransformersKwargs from ...video_utils import VideoInput from ..auto import CONFIG_MAPPI...

[View in documentation](modular_sam2_video.py_docs.md)

### `video_width`

Occurrences: 11

Context: ...l*):             The height of the video.         video_width (`int`, *optional*):             The width of the...

[View in documentation](modular_sam2_video.py_docs.md)

### `vision_attentions`

Occurrences: 5

Context: ...the vision model at the output of each stage.     vision_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modular_sam2_video.py_docs.md)

### `vision_config`

Occurrences: 17

Context: ...Config`] for more information.      Args:         vision_config (Union[`dict`, `Sam2VisionConfig`], *optional*): ...

[View in documentation](modular_sam2_video.py_docs.md)

### `vision_feats`

Occurrences: 8

Context: ...cache.get_vision_features(frame_idx):             vision_feats = cached_features["vision_feats"]             vis...

[View in documentation](modular_sam2_video.py_docs.md)

### `vision_features`

Occurrences: 13

Context: ...l_size=1)      def forward(         self,         vision_features: torch.Tensor,         masks: torch.Tensor,     )...

[View in documentation](modular_sam2_video.py_docs.md)

### `vision_hidden_states`

Occurrences: 5

Context: ...hape `(batch_size, channels, height, width)`.     vision_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modular_sam2_video.py_docs.md)

### `vision_pos_embeds`

Occurrences: 8

Context: ...ats = cached_features["vision_feats"]             vision_pos_embeds = cached_features["vision_pos_embeds"]         el...

[View in documentation](modular_sam2_video.py_docs.md)

### `vision_pos_enc`

Occurrences: 2

Context: ...tures = self.projection(vision_features)          vision_pos_enc = self.position_encoding(vision_features.shape, v...

[View in documentation](modular_sam2_video.py_docs.md)

### `window_size`

Occurrences: 2

Context: ...atTensor` of shape `(batch_size, output_channels, window_size, window_size)`):             Image embeddings, th...

[View in documentation](modular_sam2_video.py_docs.md)

### `x_positions`

Occurrences: 2

Context: ...h.arange(end_x * end_y, dtype=torch.long)         x_positions = flattened_indices % end_x         y_positions =...

[View in documentation](modular_sam2_video.py_docs.md)

### `x_rotated`

Occurrences: 4

Context: ...g more explicit implementation:     ```python     x_rotated = torch.zeros_like(x, dtype=x.dtype, device=x.dev...

[View in documentation](modular_sam2_video.py_docs.md)

### `y_positions`

Occurrences: 2

Context: ...  x_positions = flattened_indices % end_x         y_positions = torch.div(flattened_indices, end_x, rounding_mo...

[View in documentation](modular_sam2_video.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...plementation:     ```python     x_rotated = torch.zeros_like(x, dtype=x.dtype, device=x.device)     x_rotated[...

[View in documentation](modular_sam2_video.py_docs.md)

