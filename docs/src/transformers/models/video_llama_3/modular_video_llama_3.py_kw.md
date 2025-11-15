# Keywords: modular_video_llama_3.py

**File**: `src/transformers/models/video_llama_3/modular_video_llama_3.py`
**Keywords extracted**: 354

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...Output, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `AttributeError`

Occurrences: 2

Context: ...it()      def get_rope_index(self):         raise AttributeError("Not needed for VideoLLaMA3")      def get_video_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...rder_videos, ) from ..auto import CONFIG_MAPPING, AutoConfig from ..auto.modeling_auto import AutoModel from ....

[View in documentation](modular_video_llama_3.py_docs.md)

### `AutoModel`

Occurrences: 3

Context: ...PING, AutoConfig from ..auto.modeling_auto import AutoModel from ..qwen2_vl.image_processing_qwen2_vl import ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...cess_arguments, ) from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_AT...

[View in documentation](modular_video_llama_3.py_docs.md)

### `BatchFeature`

Occurrences: 7

Context: ...nedConfig from ...feature_extraction_utils import BatchFeature from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](modular_video_llama_3.py_docs.md)

### `BoolTensor`

Occurrences: 7

Context: ...e,         video_compression_mask: Optional[torch.BoolTensor] = None,         cache_position: Optional[torch.L...

[View in documentation](modular_video_llama_3.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 3

Context: ...y_shape,     reorder_videos, ) from ..auto import CONFIG_MAPPING, AutoConfig from ..auto.modeling_auto import Auto...

[View in documentation](modular_video_llama_3.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...h.nn import LayerNorm  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConf...

[View in documentation](modular_video_llama_3.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ns under the License. from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modular_video_llama_3.py_docs.md)

### `ChannelDimension`

Occurrences: 15

Context: ...NET_STANDARD_MEAN,     IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](modular_video_llama_3.py_docs.md)

### `FloatTensor`

Occurrences: 36

Context: ...g.use_cache=True`):         Tuple of `tuple(torch.FloatTensor)` of length `config.n_layers`, with each tuple ha...

[View in documentation](modular_video_llama_3.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_video_llama_3.py_docs.md)

### `ImageInput`

Occurrences: 5

Context: ... IMAGENET_STANDARD_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict,     get_im...

[View in documentation](modular_video_llama_3.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_rescale: bool,         rescale_fact...

[View in documentation](modular_video_llama_3.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...ort torch.nn.functional as F from torch.nn import LayerNorm  from ...cache_utils import Cache from ...configu...

[View in documentation](modular_video_llama_3.py_docs.md)

### `LongTensor`

Occurrences: 42

Context: ...delOutput]:         r"""         grid_thw (`torch.LongTensor` of shape `(num_images_or_videos, 3)`):          ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modular_video_llama_3.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...super().__init__(config)         self.layers = nn.ModuleList([VideoLlama3VisionEncoderLayer(config) for _ in r...

[View in documentation](modular_video_llama_3.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...ort Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import (     TensorType,...

[View in documentation](modular_video_llama_3.py_docs.md)

### `PreTrainedConfig`

Occurrences: 8

Context: ...s import Cache from ...configuration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeat...

[View in documentation](modular_video_llama_3.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...to...

[View in documentation](modular_video_llama_3.py_docs.md)

### `Qwen2VLImageProcessor`

Occurrences: 2

Context: ... from ..qwen2_vl.image_processing_qwen2_vl import Qwen2VLImageProcessor, Qwen2VLImageProcessorKwargs, smart_resize from ....

[View in documentation](modular_video_llama_3.py_docs.md)

### `SiglipAttention`

Occurrences: 2

Context: ...Config from ..siglip.modeling_siglip import (     SiglipAttention,     SiglipEncoder,     SiglipEncoderLayer,     S...

[View in documentation](modular_video_llama_3.py_docs.md)

### `SiglipEncoder`

Occurrences: 2

Context: ...modeling_siglip import (     SiglipAttention,     SiglipEncoder,     SiglipEncoderLayer,     SiglipMLP, )   logge...

[View in documentation](modular_video_llama_3.py_docs.md)

### `SiglipEncoderLayer`

Occurrences: 2

Context: ...ort (     SiglipAttention,     SiglipEncoder,     SiglipEncoderLayer,     SiglipMLP, )   logger = logging.get_logger(_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 2

Context: ...args, ) from ..siglip.configuration_siglip import SiglipVisionConfig from ..siglip.modeling_siglip import (     Siglip...

[View in documentation](modular_video_llama_3.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict,     get_image_size,     make_flat_list_of_images...

[View in documentation](modular_video_llama_3.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...ing head (scores for each vocabulary token before SoftMax).     past_key_values (`Cache`, *optional*, retur...

[View in documentation](modular_video_llama_3.py_docs.md)

### `TensorType`

Occurrences: 6

Context: ...enizedInput, TextInput from ...utils import (     TensorType,     auto_docstring,     can_return_tuple,     lo...

[View in documentation](modular_video_llama_3.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import (     TensorType,     auto_d...

[View in documentation](modular_video_llama_3.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...    Qwen2VLModel,     Qwen2VLPreTrainedModel,     TransformersKwargs,     VisionRotaryEmbedding,     apply_rotary_pos_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...tokenization_utils_base import PreTokeniz...

[View in documentation](modular_video_llama_3.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...vision_config"]()         else:             raise ValueError(                 f"vision_config must be of type ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoInput`

Occurrences: 4

Context: ...eck_model_inputs from ...video_utils import (     VideoInput,     group_videos_by_shape,     reorder_videos, )...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3CausalLMOutputWithPast`

Occurrences: 3

Context: ...odel (or autoregressive) outputs.     """ ) class VideoLlama3CausalLMOutputWithPast(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3Config`

Occurrences: 6

Context: ...ializer_range         del self.image_size   class VideoLlama3Config(PreTrainedConfig):     """     This is the config...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3ForConditionalGeneration`

Occurrences: 2

Context: ...tates: Optional[torch.FloatTensor] = None   class VideoLlama3ForConditionalGeneration(Qwen2VLForConditionalGeneration):     _checkpoint...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3ImageProcessor`

Occurrences: 4

Context: ...a3Processor`] offers all the functionalities of [`VideoLlama3ImageProcessor`] and [`Qwen2Tokenizer`]. See the     [`~VideoLla...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3ImageProcessorFast`

Occurrences: 2

Context: ...re(data=data, tensor_type=return_tensors)   class VideoLlama3ImageProcessorFast(Qwen2VLImageProcessorFast):     image_mean = IMAG...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3ImageProcessorKwargs`

Occurrences: 4

Context: ...deos_inputs}, tensor_type=return_tensors)   class VideoLlama3ImageProcessorKwargs(Qwen2VLImageProcessorKwargs):     pass   class Vi...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3Model`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`VideoLlama3Model`]. It is used to instantiate a     VideoLLaMA3 mo...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3ModelOutputWithPast`

Occurrences: 3

Context: ...ith hidden states and attentions.     """ ) class VideoLlama3ModelOutputWithPast(ModelOutput):     r"""     past_key_values (`Cach...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3PreTrainedModel`

Occurrences: 3

Context: ...elOutput(last_hidden_state=hidden_states)   class VideoLlama3PreTrainedModel(Qwen2VLPreTrainedModel):     config: VideoLlama3C...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3Processor`

Occurrences: 5

Context: ...kwargs": {"return_metadata": True},     }   class VideoLlama3Processor(Qwen2VLProcessor):     r"""     Constructs a Vide...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3ProcessorKwargs`

Occurrences: 3

Context: ...)          return input_ids, model_kwargs   class VideoLlama3ProcessorKwargs(Qwen2VLProcessorKwargs):     _defaults = {       ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3Projector`

Occurrences: 2

Context: ...tput(last_hidden_state=last_hidden_state)   class VideoLlama3Projector(nn.Module):     def __init__(self, config: VideoL...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3VideoProcessor`

Occurrences: 3

Context: ...r is a required input.         video_processor ([`VideoLlama3VideoProcessor`], *optional*):             The video processor i...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3VideoProcessorInitKwargs`

Occurrences: 2

Context: ...e,         )         return batch_feature   class VideoLlama3VideoProcessorInitKwargs(Qwen2VLVideoProcessorInitKwargs):     use_token_c...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3VisionAttention`

Occurrences: 3

Context: ...VideoLlama3VisionMLP(SiglipMLP):     pass   class VideoLlama3VisionAttention(SiglipAttention):     def __init__(self, config):...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3VisionConfig`

Occurrences: 9

Context: ...)   logger = logging.get_logger(__name__)   class VideoLlama3VisionConfig(SiglipVisionConfig):     """     This is the conf...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3VisionEmbeddings`

Occurrences: 3

Context: ...1)          return (emb.cos(), emb.sin())   class VideoLlama3VisionEmbeddings(nn.Module):     def __init__(self, config: VideoL...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3VisionEncoder`

Occurrences: 2

Context: ...dden_states          return hidden_states   class VideoLlama3VisionEncoder(SiglipEncoder):     def __init__(self, config: Vi...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3VisionEncoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class VideoLlama3VisionEncoderLayer(SiglipEncoderLayer):     def __init__(self, confi...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3VisionMLP`

Occurrences: 2

Context: ...self.embed_dim)         return embeddings   class VideoLlama3VisionMLP(SiglipMLP):     pass   class VideoLlama3VisionAtt...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3VisionModel`

Occurrences: 3

Context: ...iguration class to store the configuration of a [`VideoLlama3VisionModel`]. It is used to instantiate a     VideoLLaMA3 vi...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VideoLlama3VisionRotaryEmbedding`

Occurrences: 2

Context: ...en_id          super().__init__(**kwargs)   class VideoLlama3VisionRotaryEmbedding(VisionRotaryEmbedding):     def forward(self, gri...

[View in documentation](modular_video_llama_3.py_docs.md)

### `VisionRotaryEmbedding`

Occurrences: 2

Context: ...en2VLPreTrainedModel,     TransformersKwargs,     VisionRotaryEmbedding,     apply_rotary_pos_emb_vision,     eager_atten...

[View in documentation](modular_video_llama_3.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...2Tokenizer`]. See the     [`~VideoLlama3Processor.__call__`] and [`~VideoLlama3Processor.decode`] for more i...

[View in documentation](modular_video_llama_3.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...n"     base_config_key = "vision_config"      def __init__(         self,         hidden_size=768,         i...

[View in documentation](modular_video_llama_3.py_docs.md)

### `_expand_dict_for_generation`

Occurrences: 3

Context: ...)              return dict_to_expand          def _expand_dict_for_generation(dict_to_expand):             for key in dict_to_e...

[View in documentation](modular_video_llama_3.py_docs.md)

### `_expand_dict_for_generation_visual`

Occurrences: 2

Context: ...s], dim=0)             return result          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = mod...

[View in documentation](modular_video_llama_3.py_docs.md)

### `_expand_inputs_for_generation`

Occurrences: 1

Context: ...x          return image_nums, video_nums      def _expand_inputs_for_generation(         self,         expand_size: int = 1,     ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `_get_compression_mask`

Occurrences: 2

Context: ..._merge_sizes", "video_compression_mask"]      def _get_compression_mask(         self,         pixel_values_videos: torch...

[View in documentation](modular_video_llama_3.py_docs.md)

### `_get_image_nums_and_video_nums`

Occurrences: 2

Context: ...os"] = None          return model_inputs      def _get_image_nums_and_video_nums(         self,         input_ids: Optional[torch....

[View in documentation](modular_video_llama_3.py_docs.md)

### `_preprocess`

Occurrences: 3

Context: ...s:                 patches, image_grid_thw = self._preprocess(                     image,                     d...

[View in documentation](modular_video_llama_3.py_docs.md)

### `_preprocess_image_like_inputs`

Occurrences: 1

Context: ...thw",         "image_merge_sizes",     ]      def _preprocess_image_like_inputs(         self,         images: ImageInput,       ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `_repeat_interleave_samples`

Occurrences: 8

Context: ... "video_compression_mask",         ]          def _repeat_interleave_samples(x, lengths, repeat_times):             samples = ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `apply_rotary_pos_emb_vision`

Occurrences: 2

Context: ...ransformersKwargs,     VisionRotaryEmbedding,     apply_rotary_pos_emb_vision,     eager_attention_forward, ) from ..qwen2_vl.p...

[View in documentation](modular_video_llama_3.py_docs.md)

### `array_ids`

Occurrences: 2

Context: ...         if return_mm_token_type_ids:             array_ids = np.array(text_inputs["input_ids"])             ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `attention_dropout`

Occurrences: 8

Context: ...n used by the layer normalization layers.         attention_dropout (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `attention_interface`

Occurrences: 4

Context: ...alue_states.transpose(0, 1).unsqueeze(0)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modular_video_llama_3.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...es,                 value_states,                 attention_mask=None,                 scaling=self.scaling,      ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `attn_output`

Occurrences: 9

Context: ..._seqlens[1:] - cu_seqlens[:-1]).max()             attn_output, attn_weights = attention_interface(             ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `attn_outputs`

Occurrences: 3

Context: ..._states, value_states)             ]              attn_outputs, attn_weights = [], []             for q, k, v in...

[View in documentation](modular_video_llama_3.py_docs.md)

### `attn_weight`

Occurrences: 2

Context: ..., v in zip(*splits):                 attn_output, attn_weight = attention_interface(                     self, ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `attn_weights`

Occurrences: 4

Context: ...- cu_seqlens[:-1]).max()             attn_output, attn_weights = attention_interface(                 self,     ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...tInput from ...utils import (     TensorType,     auto_docstring,     can_return_tuple,     logging, ) from ...uti...

[View in documentation](modular_video_llama_3.py_docs.md)

### `base_config_key`

Occurrences: 1

Context: ... """      model_type = "video_llama_3_vision"     base_config_key = "vision_config"      def __init__(         self...

[View in documentation](modular_video_llama_3.py_docs.md)

### `batch_feature`

Occurrences: 7

Context: ...chFeature:         # Prepare input images         batch_feature = BatchFeature()         if kwargs["temporal_patc...

[View in documentation](modular_video_llama_3.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...th each tuple having 2 tensors of shape         `(batch_size, num_heads, sequence_length, embed_size_per_head)...

[View in documentation](modular_video_llama_3.py_docs.md)

### `cache_position`

Occurrences: 11

Context: ..._mask: Optional[torch.BoolTensor] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_video_llama_3.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...onal as F from torch.nn import LayerNorm  from ...cache_utils import Cache from ...configuration_utils import P...

[View in documentation](modular_video_llama_3.py_docs.md)

### `can_return_tuple`

Occurrences: 4

Context: ... import (     TensorType,     auto_docstring,     can_return_tuple,     logging, ) from ...utils.generic import chec...

[View in documentation](modular_video_llama_3.py_docs.md)

### `channel_dim`

Occurrences: 2

Context: ...height, width = get_image_size(stacked_videos[0], channel_dim=ChannelDimension.FIRST)             resized_heigh...

[View in documentation](modular_video_llama_3.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](modular_video_llama_3.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](modular_video_llama_3.py_docs.md)

### `chat_template`

Occurrences: 1

Context: ... The video processor is a required input.         chat_template (`str`, *optional*): A Jinja template which will ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...uple,     logging, ) from ...utils.generic import check_model_inputs from ...video_utils import (     VideoInput,     ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...issions and # limitations under the License. from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modular_video_llama_3.py_docs.md)

### `compression_masks`

Occurrences: 4

Context: ...deo_grid_thw.prod(dim=1).tolist(), dim=0)         compression_masks = []          for images, grid_size, merge_size i...

[View in documentation](modular_video_llama_3.py_docs.md)

### `configuration_siglip`

Occurrences: 1

Context: ... Qwen2VLVideoProcessorInitKwargs, ) from ..siglip.configuration_siglip import SiglipVisionConfig from ..siglip.modeling_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...yerNorm  from ...cache_utils import Cache from ...configuration_utils import PreTrainedConfig from ...feature_extractio...

[View in documentation](modular_video_llama_3.py_docs.md)

### `cu_num_features`

Occurrences: 8

Context: ...k.sum(dim=1), video_mask.sum(dim=1)):             cu_num_features = 0             image_idx = start_image_idx      ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `cu_seq_lens_k`

Occurrences: 1

Context: ...        cu_seq_lens_q=cu_seqlens,                 cu_seq_lens_k=cu_seqlens,                 max_length_q=max_seql...

[View in documentation](modular_video_llama_3.py_docs.md)

### `cu_seq_lens_q`

Occurrences: 1

Context: ...ning else self.attention_dropout,                 cu_seq_lens_q=cu_seqlens,                 cu_seq_lens_k=cu_seql...

[View in documentation](modular_video_llama_3.py_docs.md)

### `cu_seqlens`

Occurrences: 22

Context: ...elf,         hidden_states: torch.Tensor,         cu_seqlens: torch.Tensor,         position_embeddings: tuple...

[View in documentation](modular_video_llama_3.py_docs.md)

### `cu_seqlens_q`

Occurrences: 2

Context: ...owing factors:             #  - FA2 requires that cu_seqlens_q must have dtype int32             #  - torch.onnx...

[View in documentation](modular_video_llama_3.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...n hidden_states   @dataclass @auto_docstring(     custom_intro="""     Base class for VideoLLaMA3 outputs, with ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `data_format`

Occurrences: 4

Context: ... Optional[Union[str, TensorType]] = None,         data_format: Optional[ChannelDimension] = ChannelDimension.FI...

[View in documentation](modular_video_llama_3.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import n...

[View in documentation](modular_video_llama_3.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...icense. from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modular_video_llama_3.py_docs.md)

### `dict_to_expand`

Occurrences: 24

Context: ...t          def _expand_dict_for_generation_visual(dict_to_expand):             image_grid_thw = model_kwargs.get("...

[View in documentation](modular_video_llama_3.py_docs.md)

### `do_convert_rgb`

Occurrences: 17

Context: ... of floats for each channel in the image.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `do_normalize`

Occurrences: 19

Context: ...ale factor to use if rescaling the image.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `do_rescale`

Occurrences: 18

Context: ...ng filter to use when resizing the image.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `do_resize`

Occurrences: 19

Context: ... based on the original images.      Args:         do_resize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...ryEmbedding,     apply_rotary_pos_emb_vision,     eager_attention_forward, ) from ..qwen2_vl.processing_qwen2_vl import (  ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `embed_dim`

Occurrences: 4

Context: ...nit__()         self.config = config         self.embed_dim = config.hidden_size         self.patch_size = co...

[View in documentation](modular_video_llama_3.py_docs.md)

### `embed_size_per_head`

Occurrences: 2

Context: ...        `(batch_size, num_heads, sequence_length, embed_size_per_head)`)          Contains pre-computed hidden-states (...

[View in documentation](modular_video_llama_3.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...ngs for vision attention.         """         for encoder_layer in self.layers:             hidden_states = encod...

[View in documentation](modular_video_llama_3.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...embeddings(pixel_values.type(self.dtype))         encoder_outputs: BaseModelOutput = self.encoder(             hidd...

[View in documentation](modular_video_llama_3.py_docs.md)

### `expand_size`

Occurrences: 11

Context: ...pand_inputs_for_generation(         self,         expand_size: int = 1,         is_encoder_decoder: bool = Fals...

[View in documentation](modular_video_llama_3.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nfiguration_utils import PreTrainedConfig from ...feature_extraction_utils import BatchFeature from ...image_utils import ( ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ... if images is not None:             images = self.fetch_images(images)             images = make_flat_list_of_im...

[View in documentation](modular_video_llama_3.py_docs.md)

### `flatten_patches`

Occurrences: 2

Context: ...permute(0, 1, 4, 7, 5, 8, 3, 2, 6, 9)             flatten_patches = patches.reshape(                 batch_size,   ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `forward`

Occurrences: 11

Context: ... Dimensionality of the "intermediate" (i.e., feed-forward) layer in the Transformer encoder.         num_hi...

[View in documentation](modular_video_llama_3.py_docs.md)

### `frame_compression_masks`

Occurrences: 2

Context: ... self.video_token in text[i]:                     frame_compression_masks = video_compression_masks[video_index].split(    ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `frame_prompts`

Occurrences: 2

Context: ...x in frame_compression_masks]                     frame_prompts = [                         f"Time {t:.1f}s:" + "...

[View in documentation](modular_video_llama_3.py_docs.md)

### `from`

Occurrences: 29

Context: ... permissions and # limitations under the License. from collections.abc import Callable from dataclasses ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...lf, config)         self.vision_model = AutoModel.from_config(config.vision_config)         self.projector = Vi...

[View in documentation](modular_video_llama_3.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...255                 pixel_diff = torch.cat([torch.full_like(pixel_diff[0:1], threshold + 1), pixel_diff], dim...

[View in documentation](modular_video_llama_3.py_docs.md)

### `gelu_new`

Occurrences: 1

Context: ...g, `"gelu"`,             `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_nor...

[View in documentation](modular_video_llama_3.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 2

Context: ...t (`str` or `function`, *optional*, defaults to `"gelu_pytorch_tanh"`):             The non-linear activation functio...

[View in documentation](modular_video_llama_3.py_docs.md)

### `get_image_features`

Occurrences: 3

Context: ...ch video feature.         """         return self.get_image_features(pixel_values_videos, video_grid_thw, video_merge_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...eInput,     PILImageResampling,     SizeDict,     get_image_size,     make_flat_list_of_images,     valid_images, ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...ayer_norm_eps)          self.post_init()      def get_input_embeddings(self) -> VideoLlama3VisionEmbeddings:         ret...

[View in documentation](modular_video_llama_3.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...EncoderLayer,     SiglipMLP, )   logger = logging.get_logger(__name__)   class VideoLlama3VisionConfig(SiglipV...

[View in documentation](modular_video_llama_3.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...ts_embeds.dtype)             image_mask, _ = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `get_rope_index`

Occurrences: 1

Context: ...g.text_config)          self.post_init()      def get_rope_index(self):         raise AttributeError("Not needed f...

[View in documentation](modular_video_llama_3.py_docs.md)

### `get_video_features`

Occurrences: 2

Context: ...ibuteError("Not needed for VideoLLaMA3")      def get_video_features(         self,         pixel_values_videos: torch...

[View in documentation](modular_video_llama_3.py_docs.md)

### `grid_h`

Occurrences: 4

Context: ...rid_t = grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_w...

[View in documentation](modular_video_llama_3.py_docs.md)

### `grid_size`

Occurrences: 2

Context: ...      compression_masks = []          for images, grid_size, merge_size in zip(videos, video_grid_thw, video_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `grid_t`

Occurrences: 6

Context: ...atches, repeats], dim=1)              batch_size, grid_t, channel = patches.shape[:3]             grid_t =...

[View in documentation](modular_video_llama_3.py_docs.md)

### `grid_thw`

Occurrences: 18

Context: ...ing(VisionRotaryEmbedding):     def forward(self, grid_thw, merge_sizes) -> tuple[torch.Tensor, torch.Tensor...

[View in documentation](modular_video_llama_3.py_docs.md)

### `grid_w`

Occurrences: 4

Context: ...grid_t // temporal_patch_size             grid_h, grid_w = resized_height // patch_size, resized_width // ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `group_videos_by_shape`

Occurrences: 3

Context: ... from ...video_utils import (     VideoInput,     group_videos_by_shape,     reorder_videos, ) from ..auto import CONFIG_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `grouped_videos`

Occurrences: 4

Context: ...Group videos by size for batched resizing         grouped_videos, grouped_videos_index = group_videos_by_shape(vid...

[View in documentation](modular_video_llama_3.py_docs.md)

### `grouped_videos_index`

Occurrences: 5

Context: ...size for batched resizing         grouped_videos, grouped_videos_index = group_videos_by_shape(videos)         resized_v...

[View in documentation](modular_video_llama_3.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ..._key_value_groups = 1         self.scaling = self.head_dim**-0.5         self.attention_dropout = config.att...

[View in documentation](modular_video_llama_3.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...     The size (resolution) of each patch.         hidden_act (`str` or `function`, *optional*, defaults to `"g...

[View in documentation](modular_video_llama_3.py_docs.md)

### `hidden_size`

Occurrences: 13

Context: ...lkhl/VideoLLaMA3-2B-Image-HF).      Args:         hidden_size (`int`, *optional*, defaults to 768):            ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `hidden_states`

Occurrences: 58

Context: ...padding="valid",         )      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modular_video_llama_3.py_docs.md)

### `hidden_states_chunks`

Occurrences: 2

Context: ...        merge_sizes: torch.Tensor,     ):         hidden_states_chunks = hidden_states.split(grid_thw.prod(dim=1).tolist...

[View in documentation](modular_video_llama_3.py_docs.md)

### `hpos_ids`

Occurrences: 8

Context: ...e_size in zip(grid_thw, merge_sizes):             hpos_ids = torch.arange(h).unsqueeze(1).expand(-1, w)     ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_embeds`

Occurrences: 13

Context: ... ratio of each image feature.         """         image_embeds = self.vision_model(             pixel_values=pix...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_features`

Occurrences: 1

Context: ...          input_ids, inputs_embeds=inputs_embeds, image_features=image_embeds             )             inputs_emb...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_grid_thw`

Occurrences: 38

Context: ...         pixel_values: torch.FloatTensor,         image_grid_thw: torch.LongTensor,         image_merge_sizes: tor...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_hidden_states`

Occurrences: 9

Context: ...lues` input) to speed up sequential decoding.     image_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_idx`

Occurrences: 6

Context: ...=1)):             cu_num_features = 0             image_idx = start_image_idx             while image_idx < l...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_index`

Occurrences: 4

Context: ...place          if images is not None:             image_index = 0             for i in range(len(text)):       ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_inputs`

Occurrences: 5

Context: ..._kwargs,             **kwargs,         )          image_inputs = videos_inputs = {}         if images is not Non...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_mask`

Occurrences: 5

Context: ...s_embeds.device, inputs_embeds.dtype)             image_mask, _ = self.get_placeholder_mask(                 i...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_mean`

Occurrences: 22

Context: ...          Whether to normalize the image.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_merge_sizes`

Occurrences: 28

Context: ...        image_grid_thw: torch.LongTensor,         image_merge_sizes: torch.LongTensor,     ):         """         Enc...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_nums`

Occurrences: 8

Context: ... in the vocabulary.          Returns:             image_nums (`torch.LongTensor` of shape `(batch_size, num_im...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ....decode`] for more information.     Args:         image_processor ([`VideoLlama3ImageProcessor`], *optional*):     ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_size`

Occurrences: 7

Context: ...alizer_range = initializer_range         del self.image_size   class VideoLlama3Config(PreTrainedConfig):     ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_std`

Occurrences: 22

Context: ... of floats for each channel in the image.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_token`

Occurrences: 3

Context: ...i in range(len(text)):                 while self.image_token in text[i]:                     num_image_tokens ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_token_id`

Occurrences: 9

Context: ...ect or dictionary of the vision backbone.         image_token_id (`int`, *optional*, defaults to 151655):         ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](modular_video_llama_3.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...f.image_processor(images=images, **output_kwargs["images_kwargs"])             image_grid_thw = image_inputs["ima...

[View in documentation](modular_video_llama_3.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...    self.patch_embedding = nn.Conv2d(             in_channels=config.num_channels,             out_channels=sel...

[View in documentation](modular_video_llama_3.py_docs.md)

### `in_hidden_size`

Occurrences: 2

Context: ...nfig) -> None:         super().__init__()         in_hidden_size = config.vision_config.hidden_size         out_hi...

[View in documentation](modular_video_llama_3.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          image_i...

[View in documentation](modular_video_llama_3.py_docs.md)

### `initializer_range`

Occurrences: 4

Context: ...ut ratio for the attention probabilities.         initializer_range (`float`, *optional*, defaults to 0.02):         ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `input_data_format`

Occurrences: 7

Context: ...annelDimension] = ChannelDimension.FIRST,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `input_ids`

Occurrences: 24

Context: ...turn_tuple     def forward(         self,         input_ids: torch.LongTensor = None,         attention_mask:...

[View in documentation](modular_video_llama_3.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...onConfig     main_input_name = "pixel_values"     input_modalities = "image"     _can_record_outputs = {         "hi...

[View in documentation](modular_video_llama_3.py_docs.md)

### `inputs`

Occurrences: 2

Context: ...ific circumstances we don't want to forward image inputs to the model          model_inputs = super().prep...

[View in documentation](modular_video_llama_3.py_docs.md)

### `inputs_embeds`

Occurrences: 31

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `interface`

Occurrences: 1

Context: ...the processor to avoid unpredictable impacts from interface modifications.          Args:             input_i...

[View in documentation](modular_video_llama_3.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ... the encoder layers and the pooler layer.         intermediate_size (`int`, *optional*, defaults to 3072):           ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ...     seq = torch.arange(max_grid_thw, device=self.inv_freq.device, dtype=self.inv_freq.dtype)         rotary...

[View in documentation](modular_video_llama_3.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...         max_length_k=max_seqlen,                 is_causal=False,                 **kwargs,             )   ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `is_encoder_decoder`

Occurrences: 3

Context: ...      self,         expand_size: int = 1,         is_encoder_decoder: bool = False,         input_ids: Optional[torch....

[View in documentation](modular_video_llama_3.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...ion             dtype=grid_thw.dtype if torch.jit.is_tracing() else torch.int32,         )         cu_seqlens ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `k_proj`

Occurrences: 1

Context: ...m_heads, self.head_dim)         key_states = self.k_proj(hidden_states).view(seq_length, self.num_heads, s...

[View in documentation](modular_video_llama_3.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...         out_channels=self.embed_dim,             kernel_size=self.patch_size,             stride=self.patch_si...

[View in documentation](modular_video_llama_3.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...eq_length, self.num_heads, self.head_dim)         key_states = self.k_proj(hidden_states).view(seq_length, sel...

[View in documentation](modular_video_llama_3.py_docs.md)

### `keys_to_ignore_at_inference`

Occurrences: 1

Context: ...lama3VisionConfig, "text_config": AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `language_model`

Occurrences: 2

Context: ...ector = VideoLlama3Projector(config)         self.language_model = AutoModel.from_config(config.text_config)      ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `last_hidden_state`

Occurrences: 12

Context: ...gs,             )          return BaseModelOutput(last_hidden_state=hidden_states)   class VideoLlama3PreTrainedModel...

[View in documentation](modular_video_llama_3.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ..."gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`, *optional*, defaults to 1e-06):        ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ... hidden_states = outputs[0]         logits = self.lm_head(hidden_states)          loss = None         if la...

[View in documentation](modular_video_llama_3.py_docs.md)

### `longest_edge`

Occurrences: 5

Context: ...tional*, defaults to `{"shortest_edge": 56 * 56, "longest_edge": 28 * 28 * 1280}`):             Size of the imag...

[View in documentation](modular_video_llama_3.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_video_llama_3.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...edModel):     config: VideoLlama3VisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...Resampling,     SizeDict,     get_image_size,     make_flat_list_of_images,     valid_images,     validate_preprocess_argume...

[View in documentation](modular_video_llama_3.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(image_mask, image_embeds)          video_embeds =...

[View in documentation](modular_video_llama_3.py_docs.md)

### `max_frames`

Occurrences: 1

Context: ...ENET_STANDARD_STD     temporal_patch_size = 1     max_frames = 180     return_metadata = True     valid_kwargs...

[View in documentation](modular_video_llama_3.py_docs.md)

### `max_grid_thw`

Occurrences: 2

Context: ...      pos_ids = torch.cat(pos_ids, dim=0)         max_grid_thw = grid_thw[:, 1:].max()          seq = torch.aran...

[View in documentation](modular_video_llama_3.py_docs.md)

### `max_length_k`

Occurrences: 1

Context: ...         max_length_q=max_seqlen,                 max_length_k=max_seqlen,                 is_causal=False,     ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `max_length_q`

Occurrences: 1

Context: ...        cu_seq_lens_k=cu_seqlens,                 max_length_q=max_seqlen,                 max_length_k=max_seql...

[View in documentation](modular_video_llama_3.py_docs.md)

### `max_pixels`

Occurrences: 17

Context: ... pixels of the image to resize the image.         max_pixels (`int`, *optional*, defaults to `28 * 28 * 1280`)...

[View in documentation](modular_video_llama_3.py_docs.md)

### `max_seqlen`

Occurrences: 3

Context: ...seqlens for variable length attention             max_seqlen = (cu_seqlens[1:] - cu_seqlens[:-1]).max()       ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `merge_size`

Occurrences: 48

Context: ...sor]:         pos_ids = []         for (t, h, w), merge_size in zip(grid_thw, merge_sizes):             hpos_i...

[View in documentation](modular_video_llama_3.py_docs.md)

### `merge_sizes`

Occurrences: 11

Context: ...RotaryEmbedding):     def forward(self, grid_thw, merge_sizes) -> tuple[torch.Tensor, torch.Tensor]:         po...

[View in documentation](modular_video_llama_3.py_docs.md)

### `min_pixels`

Occurrences: 18

Context: ...     Whether to convert the image to RGB.         min_pixels (`int`, *optional*, defaults to `56 * 56`):      ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `min_tokens`

Occurrences: 4

Context: ...        threshold: Optional[float] = 0.1,         min_tokens: Optional[int] = 1,     ) -> torch.BoolTensor:   ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `mm_token_type_ids`

Occurrences: 4

Context: ... = np.array(text_inputs["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])        ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...f the vision encoder to llm encoder.     """      model_input_names = ["pixel_values", "image_grid_thw", "image_merge...

[View in documentation](modular_video_llama_3.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `model_kwargs`

Occurrences: 16

Context: ...ids: Optional[torch.LongTensor] = None,         **model_kwargs,     ) -> tuple[torch.LongTensor, dict[str, Any]]...

[View in documentation](modular_video_llama_3.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...or initializing all weight matrices.     """      model_type = "video_llama_3_vision"     base_config_key = "v...

[View in documentation](modular_video_llama_3.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...uto import CONFIG_MAPPING, AutoConfig from ..auto.modeling_auto import AutoModel from ..qwen2_vl.image_processing...

[View in documentation](modular_video_llama_3.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...modeling_outputs import BaseModelOutput, ModelOutput from ...model...

[View in documentation](modular_video_llama_3.py_docs.md)

### `modeling_siglip`

Occurrences: 1

Context: ...on_siglip import SiglipVisionConfig from ..siglip.modeling_siglip import (     SiglipAttention,     SiglipEncoder, ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tputs import BaseModelOutput, ModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modular_video_llama_3.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...e of `tuple(torch.FloatTensor)` of length `config.n_layers`, with each tuple having 2 tensors of shape      ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_attention_heads`

Occurrences: 5

Context: ...hidden layers in the Transformer encoder.         num_attention_heads (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_channels`

Occurrences: 13

Context: ...tention layer in the Transformer encoder.         num_channels (`int`, *optional*, defaults to 3):             N...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_frame_tokens`

Occurrences: 2

Context: ...index])                     )                     num_frame_tokens = [x.sum() for x in frame_compression_masks]     ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...ked_videos              # Check that videos have `num_frames` divisible by `temporal_patch_size`             i...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ... self.q_proj(hidden_states).view(seq_length, self.num_heads, self.head_dim)         key_states = self.k_proj(...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...orward) layer in the Transformer encoder.         num_hidden_layers (`int`, *optional*, defaults to 12):             ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_image_features`

Occurrences: 4

Context: ...       if image_grid_thw is not None:             num_image_features = image_grid_thw.prod(dim=1) // (image_merge_size...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_image_tokens`

Occurrences: 5

Context: ...rt_image_idx, start_video_idx = 0, 0          for num_image_tokens, num_video_tokens in zip(image_mask.sum(dim=1), v...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_images`

Occurrences: 7

Context: ...    image_grid_thw (`torch.LongTensor` of shape `(num_images, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_images_features`

Occurrences: 2

Context: ...tional*):         A `torch.FloatTensor` of size `(num_images_features, hidden_size)`.         image_hidden_states of th...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_images_or_videos`

Occurrences: 5

Context: ...            cu_seqlens (`torch.Tensor` of shape `(num_images_or_videos + 1,)`):                 The cumulative sequence ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_images_sample`

Occurrences: 1

Context: ...e_nums (`torch.LongTensor` of shape `(batch_size, num_images_sample)`)             video_nums (`torch.LongTensor` of ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_key_value_groups`

Occurrences: 1

Context: ...g):         super().__init__(config)         self.num_key_value_groups = 1         self.scaling = self.head_dim**-0.5   ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_patches`

Occurrences: 3

Context: ...s (`tuple(torch.Tensor, torch.Tensor)` of shape `(num_patches, head_dim // 2)`):                 The cosine and...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_tokens`

Occurrences: 2

Context: ... grid_size             if t == 1:                 num_tokens = images.size(0) // (merge_size**2)              ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_video_features`

Occurrences: 12

Context: ...tional*):         A `torch.FloatTensor` of size `(num_video_features, hidden_size)`.         video_hidden_states of th...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_video_tokens`

Occurrences: 7

Context: ...t_video_idx = 0, 0          for num_image_tokens, num_video_tokens in zip(image_mask.sum(dim=1), video_mask.sum(dim=...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_videos`

Occurrences: 8

Context: ...    video_grid_thw (`torch.LongTensor` of shape `(num_videos, 3)`, *optional*):                 The temporal, ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `num_videos_sample`

Occurrences: 1

Context: ...o_nums (`torch.LongTensor` of shape `(batch_size, num_videos_sample)`)         """         image_token_id = self.conf...

[View in documentation](modular_video_llama_3.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...s from typing import Any, Optional, Union  import numpy as np import torch import torch.nn as nn import t...

[View in documentation](modular_video_llama_3.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...     in_channels=config.num_channels,             out_channels=self.embed_dim,             kernel_size=self.patc...

[View in documentation](modular_video_llama_3.py_docs.md)

### `out_hidden_size`

Occurrences: 4

Context: ...n_size = config.vision_config.hidden_size         out_hidden_size = config.text_config.hidden_size         self.rea...

[View in documentation](modular_video_llama_3.py_docs.md)

### `out_proj`

Occurrences: 1

Context: ...ngth, -1).contiguous()         attn_output = self.out_proj(attn_output)          return attn_output, attn_we...

[View in documentation](modular_video_llama_3.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...3ProcessorKwargs],     ) -> BatchFeature:         output_kwargs = self._merge_kwargs(             VideoLlama3Proc...

[View in documentation](modular_video_llama_3.py_docs.md)

### `padding_ids`

Occurrences: 2

Context: ...    mask = pixel_diff > threshold                 padding_ids = torch.nonzero(mask.sum(dim=1) < min_tokens)[:, ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `past_key_values`

Occurrences: 20

Context: ...: AutoConfig}     keys_to_ignore_at_inference = ["past_key_values"]      def __init__(         self,         text_c...

[View in documentation](modular_video_llama_3.py_docs.md)

### `patch_embedding`

Occurrences: 3

Context: ...self.patch_size = config.patch_size          self.patch_embedding = nn.Conv2d(             in_channels=config.num_c...

[View in documentation](modular_video_llama_3.py_docs.md)

### `patch_embeds`

Occurrences: 2

Context: ...annels, self.patch_size, self.patch_size)         patch_embeds = self.patch_embedding(hidden_states)         emb...

[View in documentation](modular_video_llama_3.py_docs.md)

### `patch_size`

Occurrences: 31

Context: ...  Number of channels in the input images.         patch_size (`int`, *optional*, defaults to 16):             ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `pixel_diff`

Occurrences: 7

Context: ...e_size) * (w // merge_size), -1)                  pixel_diff = images[1:] - images[:-1]                 pixel_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `pixel_unshuffle`

Occurrences: 2

Context: ...  return self.embeddings.patch_embedding      def pixel_unshuffle(         self,         hidden_states: torch.Tenso...

[View in documentation](modular_video_llama_3.py_docs.md)

### `pixel_values`

Occurrences: 27

Context: ...g: VideoLlama3VisionConfig     main_input_name = "pixel_values"     input_modalities = "image"     _can_record_o...

[View in documentation](modular_video_llama_3.py_docs.md)

### `pixel_values_videos`

Occurrences: 26

Context: ...    def get_video_features(         self,         pixel_values_videos: torch.FloatTensor,         video_grid_thw: torch...

[View in documentation](modular_video_llama_3.py_docs.md)

### `pos_ids`

Occurrences: 5

Context: ...es) -> tuple[torch.Tensor, torch.Tensor]:         pos_ids = []         for (t, h, w), merge_size in zip(gri...

[View in documentation](modular_video_llama_3.py_docs.md)

### `position_embeddings`

Occurrences: 14

Context: ...Tensor,         cu_seqlens: torch.Tensor,         position_embeddings: tuple[torch.Tensor, torch.Tensor],         **kwa...

[View in documentation](modular_video_llama_3.py_docs.md)

### `position_ids`

Occurrences: 9

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...en_size, eps=config.layer_norm_eps)          self.post_init()      def get_input_embeddings(self) -> VideoLla...

[View in documentation](modular_video_llama_3.py_docs.md)

### `post_layernorm`

Occurrences: 2

Context: ...r = VideoLlama3VisionEncoder(config)         self.post_layernorm = LayerNorm(config.hidden_size, eps=config.layer_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.video_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_video_llama_3.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ..._patch_size` must be 1 for VideoLLaMA3")      def preprocess(         self,         images: ImageInput,       ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `processed_grids`

Occurrences: 5

Context: ...os)         processed_videos_grouped = {}         processed_grids = {}         for shape, stacked_videos in grouped...

[View in documentation](modular_video_llama_3.py_docs.md)

### `processed_videos`

Occurrences: 2

Context: ... [[grid_t, grid_h, grid_w]] * batch_size          processed_videos = reorder_videos(processed_videos_grouped, groupe...

[View in documentation](modular_video_llama_3.py_docs.md)

### `processed_videos_grouped`

Occurrences: 3

Context: ...x = group_videos_by_shape(resized_videos)         processed_videos_grouped = {}         processed_grids = {}         for sha...

[View in documentation](modular_video_llama_3.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...tokenization_utils_base imp...

[View in documentation](modular_video_llama_3.py_docs.md)

### `q_proj`

Occurrences: 1

Context: ...idden_states.shape[0]         query_states = self.q_proj(hidden_states).view(seq_length, self.num_heads, s...

[View in documentation](modular_video_llama_3.py_docs.md)

### `query_states`

Occurrences: 7

Context: ...      seq_length = hidden_states.shape[0]         query_states = self.q_proj(hidden_states).view(seq_length, sel...

[View in documentation](modular_video_llama_3.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...            `"relu"`, `"selu"` and `"gelu_new"` `"quick_gelu"` are supported.         layer_norm_eps (`float`,...

[View in documentation](modular_video_llama_3.py_docs.md)

### `reorder_videos`

Occurrences: 4

Context: ... (     VideoInput,     group_videos_by_shape,     reorder_videos, ) from ..auto import CONFIG_MAPPING, AutoConfig ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `repeat_args`

Occurrences: 2

Context: ...    samples = torch.split(x, lengths)             repeat_args = [repeat_times] + [1] * (x.dim() - 1)           ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `repeat_interleave`

Occurrences: 3

Context: ...rid_thw, merge_sizes)          cu_seqlens = torch.repeat_interleave(grid_thw[:, 1] * grid_thw[:, 2], grid_thw[:, 0])....

[View in documentation](modular_video_llama_3.py_docs.md)

### `repeat_times`

Occurrences: 9

Context: ...       def _repeat_interleave_samples(x, lengths, repeat_times):             samples = torch.split(x, lengths)  ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...e and normalize             stacked_videos = self.rescale_and_normalize(                 stacked_videos, do_rescale, resc...

[View in documentation](modular_video_llama_3.py_docs.md)

### `rescale_factor`

Occurrences: 18

Context: ...ther to rescale the image by the specified scale `rescale_factor`.         rescale_factor (`int` or `float`, *opti...

[View in documentation](modular_video_llama_3.py_docs.md)

### `resized_height`

Occurrences: 5

Context: ..., channel_dim=ChannelDimension.FIRST)             resized_height, resized_width = height, width             if do_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `resized_videos`

Occurrences: 2

Context: ...ed_videos_grouped[shape] = stacked_videos         resized_videos = reorder_videos(resized_videos_grouped, grouped_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `resized_videos_grouped`

Occurrences: 3

Context: ...eos_index = group_videos_by_shape(videos)         resized_videos_grouped = {}         for shape, stacked_videos in grouped...

[View in documentation](modular_video_llama_3.py_docs.md)

### `resized_width`

Occurrences: 5

Context: ...annelDimension.FIRST)             resized_height, resized_width = height, width             if do_resize:        ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...       merge_sizes=image_merge_sizes,             return_dict=True,         ).last_hidden_state         image_e...

[View in documentation](modular_video_llama_3.py_docs.md)

### `return_metadata`

Occurrences: 3

Context: ...ds": False,         },         "videos_kwargs": {"return_metadata": True},     }   class VideoLlama3Processor(Qwen2...

[View in documentation](modular_video_llama_3.py_docs.md)

### `return_mm_token_type_ids`

Occurrences: 4

Context: ...gs": {             "padding": False,             "return_mm_token_type_ids": False,         },         "videos_kwargs": {"re...

[View in documentation](modular_video_llama_3.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...ace("<|placeholder|>", self.video_token)          return_tensors = output_kwargs["text_kwargs"].pop("return_tensor...

[View in documentation](modular_video_llama_3.py_docs.md)

### `rotary_pos_emb`

Occurrences: 5

Context: ...mb_full = torch.outer(seq, self.inv_freq)         rotary_pos_emb = rotary_pos_emb_full[pos_ids].flatten(1)        ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `rotary_pos_emb_full`

Occurrences: 2

Context: ...v_freq.device, dtype=self.inv_freq.dtype)         rotary_pos_emb_full = torch.outer(seq, self.inv_freq)         rotary_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `second_per_grid_t`

Occurrences: 1

Context: ...ge_grid_thw, pixel_values_videos, video_grid_thw, second_per_grid_t         # pixel_values.shape[0] is sum(seqlen_ima...

[View in documentation](modular_video_llama_3.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...g):         super().__init__(config)         self.self_attn = VideoLlama3VisionAttention(config=config)      ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...`):                 Input to the layer of shape `(seq_len, embed_dim)`.             cu_seqlens (`torch.Tens...

[View in documentation](modular_video_llama_3.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ...eddings for vision attention.         """         seq_length = hidden_states.shape[0]         query_states = s...

[View in documentation](modular_video_llama_3.py_docs.md)

### `seqlen_images`

Occurrences: 1

Context: ...per_grid_t         # pixel_values.shape[0] is sum(seqlen_images for samples)         # image_grid_thw.shape[0] is...

[View in documentation](modular_video_llama_3.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...tensors of shape         `(batch_size, num_heads, sequence_length, embed_size_per_head)`)          Contains pre-com...

[View in documentation](modular_video_llama_3.py_docs.md)

### `shortest_edge`

Occurrences: 7

Context: ...ize (`dict[str, int]`, *optional*, defaults to `{"shortest_edge": 56 * 56, "longest_edge": 28 * 28 * 1280}`):    ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `smart_resize`

Occurrences: 2

Context: ...en2VLImageProcessor, Qwen2VLImageProcessorKwargs, smart_resize from ..qwen2_vl.image_processing_qwen2_vl_fast im...

[View in documentation](modular_video_llama_3.py_docs.md)

### `split_sizes`

Occurrences: 2

Context: ...ge_embeds = self.projector(image_embeds)          split_sizes = image_grid_thw.prod(dim=1) // (image_merge_size...

[View in documentation](modular_video_llama_3.py_docs.md)

### `stacked_videos`

Occurrences: 10

Context: ...   resized_videos_grouped = {}         for shape, stacked_videos in grouped_videos.items():             height, wi...

[View in documentation](modular_video_llama_3.py_docs.md)

### `start_image_idx`

Occurrences: 4

Context: ...          image_nums, video_nums = [], []         start_image_idx, start_video_idx = 0, 0          for num_image_to...

[View in documentation](modular_video_llama_3.py_docs.md)

### `start_video_idx`

Occurrences: 4

Context: ...ums, video_nums = [], []         start_image_idx, start_video_idx = 0, 0          for num_image_tokens, num_video_t...

[View in documentation](modular_video_llama_3.py_docs.md)

### `sub_configs`

Occurrences: 3

Context: ...pt.     """      model_type = "video_llama_3"     sub_configs = {"vision_config": VideoLlama3VisionConfig, "tex...

[View in documentation](modular_video_llama_3.py_docs.md)

### `temporal_patch_size`

Occurrences: 26

Context: ...spatial patch size of the vision encoder.         temporal_patch_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](modular_video_llama_3.py_docs.md)

### `tensor_type`

Occurrences: 3

Context: ...{**text_inputs, **image_inputs, **videos_inputs}, tensor_type=return_tensors)   class VideoLlama3ImageProcessor...

[View in documentation](modular_video_llama_3.py_docs.md)

### `text_config`

Occurrences: 17

Context: ...lkhl/VideoLLaMA3-2B-Image-HF).      Args:         text_config (`Union[PreTrainedConfig, dict]`, *optional*, def...

[View in documentation](modular_video_llama_3.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ..."].pop("return_mm_token_type_ids", False)         text_inputs = self.tokenizer(text, **output_kwargs["text_kwar...

[View in documentation](modular_video_llama_3.py_docs.md)

### `text_kwargs`

Occurrences: 4

Context: ...en2VLProcessorKwargs):     _defaults = {         "text_kwargs": {             "padding": False,             "re...

[View in documentation](modular_video_llama_3.py_docs.md)

### `tie_last_hidden_states`

Occurrences: 1

Context: ...orch.cat(outputs, dim=0)      @check_model_inputs(tie_last_hidden_states=False)     @auto_docstring     def forward(      ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](modular_video_llama_3.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...          VideoLlama3ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](modular_video_llama_3.py_docs.md)

### `torch`

Occurrences: 196

Context: ...t Any, Optional, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...al, Union  import numpy as np import torch import torch.nn as nn import torch.nn.functional as F from torch....

[View in documentation](modular_video_llama_3.py_docs.md)

### `torch.nn.functional`

Occurrences: 3

Context: ...y as np import torch import torch.nn as nn import torch.nn.functional as F from torch.nn import LayerNorm  from ...cach...

[View in documentation](modular_video_llama_3.py_docs.md)

### `truncated_normal_initializer`

Occurrences: 1

Context: ... 0.02):             The standard deviation of the truncated_normal_initializer for initializing all weight matrices.     """    ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import numpy as np i...

[View in documentation](modular_video_llama_3.py_docs.md)

### `use_cache`

Occurrences: 13

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modular_video_llama_3.py_docs.md)

### `use_token_compression`

Occurrences: 4

Context: ...rInitKwargs(Qwen2VLVideoProcessorInitKwargs):     use_token_compression: Optional[bool]   class VideoLlama3VideoProcessor...

[View in documentation](modular_video_llama_3.py_docs.md)

### `v_proj`

Occurrences: 1

Context: ...heads, self.head_dim)         value_states = self.v_proj(hidden_states).view(seq_length, self.num_heads, s...

[View in documentation](modular_video_llama_3.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...get_image_size,     make_flat_list_of_images,     valid_images,     validate_preprocess_arguments, ) from ...mod...

[View in documentation](modular_video_llama_3.py_docs.md)

### `valid_kwargs`

Occurrences: 3

Context: ...lues", "image_grid_thw", "image_merge_sizes"]     valid_kwargs = VideoLlama3ImageProcessorKwargs      def __init...

[View in documentation](modular_video_llama_3.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...  make_flat_list_of_images,     valid_images,     validate_preprocess_arguments, ) from ...modeling_outputs import BaseModelOutpu...

[View in documentation](modular_video_llama_3.py_docs.md)

### `value_states`

Occurrences: 5

Context: ...eq_length, self.num_heads, self.head_dim)         value_states = self.v_proj(hidden_states).view(seq_length, sel...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_compression_mask`

Occurrences: 26

Context: ...sizes: Optional[torch.LongTensor] = None,         video_compression_mask: Optional[torch.BoolTensor] = None,         cache...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_compression_masks`

Occurrences: 4

Context: ...s["video_merge_sizes"])             ]             video_compression_masks = videos_inputs["video_compression_mask"].split(n...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_embeds`

Occurrences: 10

Context: ...masked_scatter(image_mask, image_embeds)          video_embeds = None         if pixel_values_videos is not None...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_features`

Occurrences: 1

Context: ...          input_ids, inputs_embeds=inputs_embeds, video_features=video_embeds             )             inputs_emb...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_grid_thw`

Occurrences: 39

Context: ...  pixel_values_videos: torch.FloatTensor,         video_grid_thw: torch.LongTensor,         video_merge_sizes: tor...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_hidden_states`

Occurrences: 9

Context: ...r and after projecting the last hidden state.     video_hidden_states (`torch.FloatTensor`, *optional*):         A `tor...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_idx`

Occurrences: 6

Context: ..._idx              cu_num_features = 0             video_idx = start_video_idx             while video_idx < l...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_index`

Occurrences: 6

Context: ...oken)          if videos is not None:             video_index = 0             for i in range(len(text)):       ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_mask`

Occurrences: 5

Context: ...sion_mask.to(video_embeds.device)]             _, video_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_merge_sizes`

Occurrences: 32

Context: ...        video_grid_thw: torch.LongTensor,         video_merge_sizes: torch.LongTensor,     ):         """         Enc...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_metadata`

Occurrences: 7

Context: ...ot kwargs.get("return_metadata"):                 video_metadata = videos_inputs.pop("video_metadata")            ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_nums`

Occurrences: 10

Context: ...pe `(batch_size, num_images_sample)`)             video_nums (`torch.LongTensor` of shape `(batch_size, num_vi...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_processor`

Occurrences: 2

Context: ...       The tokenizer is a required input.         video_processor ([`VideoLlama3VideoProcessor`], *optional*):     ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_token`

Occurrences: 3

Context: ...i in range(len(text)):                 while self.video_token in text[i]:                     frame_compression...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_token_id`

Occurrences: 8

Context: ...e token index to encode the image prompt.         video_token_id (`int`, *optional*, defaults to 151656):         ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `video_utils`

Occurrences: 1

Context: .....utils.generic import check_model_inputs from ...video_utils import (     VideoInput,     group_videos_by_shap...

[View in documentation](modular_video_llama_3.py_docs.md)

### `videos_inputs`

Occurrences: 8

Context: ...      **kwargs,         )          image_inputs = videos_inputs = {}         if images is not None:             i...

[View in documentation](modular_video_llama_3.py_docs.md)

### `videos_kwargs`

Occurrences: 2

Context: ...rn_mm_token_type_ids": False,         },         "videos_kwargs": {"return_metadata": True},     }   class VideoL...

[View in documentation](modular_video_llama_3.py_docs.md)

### `vision_config`

Occurrences: 18

Context: ...e = "video_llama_3_vision"     base_config_key = "vision_config"      def __init__(         self,         hidden_...

[View in documentation](modular_video_llama_3.py_docs.md)

### `vision_grid_thws`

Occurrences: 4

Context: ... if images is not None:             pixel_values, vision_grid_thws = [], []             for image in images:        ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `vision_model`

Occurrences: 4

Context: ...eTrainedModel.__init__(self, config)         self.vision_model = AutoModel.from_config(config.vision_config)    ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `visual`

Occurrences: 1

Context: ...nfig)  # just to add type hint on config      def visual(self):         raise AttributeError("Not needed f...

[View in documentation](modular_video_llama_3.py_docs.md)

### `visual_keys`

Occurrences: 2

Context: ...          return input_ids, model_kwargs          visual_keys = [             "pixel_values",             "imag...

[View in documentation](modular_video_llama_3.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...r` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modular_video_llama_3.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ... metadata.fps is None:                     logger.warning_once(                         "VideoLLaMA4 requires fr...

[View in documentation](modular_video_llama_3.py_docs.md)

### `wpos_ids`

Occurrences: 8

Context: ...       hpos_ids = hpos_ids.flatten()              wpos_ids = torch.arange(w).unsqueeze(0).expand(h, -1)     ...

[View in documentation](modular_video_llama_3.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...["input_ids"])             mm_token_type_ids = np.zeros_like(text_inputs["input_ids"])             mm_token_ty...

[View in documentation](modular_video_llama_3.py_docs.md)

