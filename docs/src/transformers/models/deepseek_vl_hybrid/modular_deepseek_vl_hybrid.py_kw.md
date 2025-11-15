# Keywords: modular_deepseek_vl_hybrid.py

**File**: `src/transformers/models/deepseek_vl_hybrid/modular_deepseek_vl_hybrid.py`
**Keywords extracted**: 249

---

## Keyword Index

### `AutoConfig`

Occurrences: 10

Context: ...    logging, ) from ..auto import CONFIG_MAPPING, AutoConfig, AutoModel from ..deepseek_vl.configuration_deeps...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `AutoImageProcessor`

Occurrences: 1

Context: ...ges. Pixel values can be obtained using         [`AutoImageProcessor`]. """   class DeepseekVLHybridConfig(DeepseekVLC...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ... ) from ..auto import CONFIG_MAPPING, AutoConfig, AutoModel from ..deepseek_vl.configuration_deepseek_vl impo...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFeature,     get_size_dict,     group_i...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `BatchFeature`

Occurrences: 8

Context: ...ils_fast import (     BaseImageProcessorFast,     BatchFeature,     get_size_dict,     group_images_by_shape,   ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 2

Context: ...gnature_kwargs,     logging, ) from ..auto import CONFIG_MAPPING, AutoConfig, AutoModel from ..deepseek_vl.configu...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...initialization as init from ...cache_utils import Cache from ...image_processing_utils_fast import (     ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `ChannelDimension`

Occurrences: 14

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLConfig`

Occurrences: 2

Context: ...om ..deepseek_vl.configuration_deepseek_vl import DeepseekVLConfig from ..deepseek_vl.image_processing_deepseek_vl i...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridAligner`

Occurrences: 1

Context: ...f.conv2(features)         return features   class DeepseekVLHybridAligner(nn.Module):     def __init__(self, config: Deepse...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridBaseModelOutputWithPast`

Occurrences: 2

Context: ...token_id,             **kwargs,         )   class DeepseekVLHybridBaseModelOutputWithPast(IdeficsBaseModelOutputWithPast):     pass   class...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridCausalLMOutputWithPast`

Occurrences: 2

Context: ...IdeficsBaseModelOutputWithPast):     pass   class DeepseekVLHybridCausalLMOutputWithPast(IdeficsCausalLMOutputWithPast):     pass   class ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridConfig`

Occurrences: 5

Context: ...using         [`AutoImageProcessor`]. """   class DeepseekVLHybridConfig(DeepseekVLConfig):     r"""     This is the confi...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridForConditionalGeneration`

Occurrences: 2

Context: ...l_values is not None else None,         )   class DeepseekVLHybridForConditionalGeneration(DeepseekVLForConditionalGeneration):     @can_ret...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridImageProcessor`

Occurrences: 4

Context: ...on[float, list[float], tuple[float, ...]]   class DeepseekVLHybridImageProcessor(DeepseekVLImageProcessor):     r"""     Construct...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridImageProcessorFast`

Occurrences: 2

Context: ...re(data=data, tensor_type=return_tensors)   class DeepseekVLHybridImageProcessorFast(DeepseekVLImageProcessorFast):     high_res_image...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridImageProcessorKwargs`

Occurrences: 3

Context: ...pixel_values          return model_inputs   class DeepseekVLHybridImageProcessorKwargs(ImagesKwargs, total=False):     r"""     min_size...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridLayerNorm`

Occurrences: 2

Context: ...(IdeficsCausalLMOutputWithPast):     pass   class DeepseekVLHybridLayerNorm(SamLayerNorm):     pass   class DeepseekVLSamVisi...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridModel`

Occurrences: 6

Context: ...iguration class to store the configuration of a [`DeepseekVLHybridModel`]. It is used to instantiate a     DeepseekVLHybr...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridPreTrainedModel`

Occurrences: 2

Context: ...proj(encodings)          return encodings   class DeepseekVLHybridPreTrainedModel(DeepseekVLPreTrainedModel):     @torch.no_grad() ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridProcessor`

Occurrences: 2

Context: ...args(DeepseekVLProcessorKwargs):     pass   class DeepseekVLHybridProcessor(DeepseekVLProcessor):     def __call__(         s...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLHybridProcessorKwargs`

Occurrences: 3

Context: ...    tensor_type=return_tensors,         )   class DeepseekVLHybridProcessorKwargs(DeepseekVLProcessorKwargs):     pass   class Deep...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLImageProcessor`

Occurrences: 2

Context: .....deepseek_vl.image_processing_deepseek_vl import DeepseekVLImageProcessor from ..deepseek_vl.image_processing_deepseek_vl_f...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLImageProcessorFast`

Occurrences: 2

Context: ...pseek_vl.image_processing_deepseek_vl_fast import DeepseekVLImageProcessorFast from ..deepseek_vl.modeling_deepseek_vl import ( ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLProcessor`

Occurrences: 2

Context: ... from ..deepseek_vl.processing_deepseek_vl import DeepseekVLProcessor, DeepseekVLProcessorKwargs from ..idefics.modelin...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLSamVisionNeck`

Occurrences: 2

Context: ...VLHybridLayerNorm(SamLayerNorm):     pass   class DeepseekVLSamVisionNeck(SamVisionNeck):     def __init__(self, config):  ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `DeepseekVLSamVisionProj`

Occurrences: 2

Context: ...config):         super().__init__(config)   class DeepseekVLSamVisionProj(nn.Module):     def __init__(self, config, output...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `FloatTensor`

Occurrences: 7

Context: ...TOM_ARGS = r"""     high_res_pixel_values (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size,...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Deepseek AI and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `IdeficsBaseModelOutputWithPast`

Occurrences: 2

Context: ...ssorKwargs from ..idefics.modeling_idefics import IdeficsBaseModelOutputWithPast, IdeficsCausalLMOutputWithPast from ..sam.modelin...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict,     infer_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...cess_arguments, ) from ...processing_utils import ImagesKwargs, Unpack from ...tokenization_utils_base import ( ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ...min_size: int,         interpolation: Optional["F.InterpolationMode"],         high_res_interpolation: Optional["F.In...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `LlamaConfig`

Occurrences: 1

Context: ...nion[AutoConfig, dict]`, *optional*, defaults to `LlamaConfig`):             The config object or dictionary of...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `LlamaTokenizerFast`

Occurrences: 2

Context: ...ards the `text`         and `kwargs` arguments to LlamaTokenizerFast's [`~LlamaTokenizerFast.__call__`] if `text` is n...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...es to be prepared. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both cha...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `Optional`

Occurrences: 64

Context: ...imitations under the License.  from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...pack from ...tokenization_utils_base import (     PreTokenizedInput,     TextInput, ) from ...utils import (     Tens...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...ecture.      Configuration objects inherit from [`PreTrainedConfig`] and can be used to control the model outputs. R...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...ed. Each image can be a PIL image, NumPy array or PyTorch                 tensor. Both channels-first and c...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `SamLayerNorm`

Occurrences: 2

Context: ...alLMOutputWithPast from ..sam.modeling_sam import SamLayerNorm, SamVisionNeck   logger = logging.get_logger(__na...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `SamVisionConfig`

Occurrences: 2

Context: ...ion[AutoConfig, dict]`,  *optional*, defaults to `SamVisionConfig`):             The config object or dictionary of...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `SamVisionNeck`

Occurrences: 2

Context: ...Past from ..sam.modeling_sam import SamLayerNorm, SamVisionNeck   logger = logging.get_logger(__name__)   DEEPSEE...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `SiglipVisionConfig`

Occurrences: 1

Context: ...ion[AutoConfig, dict]`,  *optional*, defaults to `SiglipVisionConfig`):             The config object or dictionary of...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `SizeDict`

Occurrences: 7

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict,     infer_channel_dimension_format,     is_scale...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `TensorType`

Occurrences: 7

Context: ...nput,     TextInput, ) from ...utils import (     TensorType,     TransformersKwargs,     auto_docstring,     ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...on_utils_base import (     PreTokenizedInput,     TextInput, ) from ...utils import (     TensorType,     Tra...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...put, ) from ...utils import (     TensorType,     TransformersKwargs,     auto_docstring,     can_return_tuple,     fi...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ... ^ (inputs_embeds is not None):             raise ValueError(                 "You cannot specify both input_i...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...ekVLHybridProcessor(DeepseekVLProcessor):     def __call__(         self,         text: Union[TextInput, Pre...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `__init__`

Occurrences: 14

Context: ...g, "high_res_vision_config": AutoConfig}      def __init__(         self,         text_config: Optional[Auto...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `_further_process_kwargs`

Occurrences: 1

Context: ...color = tuple(high_res_background_color)      def _further_process_kwargs(         self,         size: Optional[SizeDict] =...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...kVLPreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...t"] = data_format          return kwargs      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...t_size),             mode="bilinear",             align_corners=False,         )         features = self.conv1(fe...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `all_high_res_images`

Occurrences: 3

Context: ...ormat(images[0])          all_images = []         all_high_res_images = []         for image in images:             # h...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `all_images`

Occurrences: 3

Context: ...nfer_channel_dimension_format(images[0])          all_images = []         all_high_res_images = []         for...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...lues: Optional[torch.FloatTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ort (     TensorType,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signatu...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `background_color`

Occurrences: 17

Context: ...e,         do_pad: Optional[bool] = None,         background_color: Optional[tuple[int, int, int]] = None,     ):   ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ..._res_pixel_values (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size), *optional...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...F  from ... import initialization as init from ...cache_utils import Cache from ...image_processing_utils_fast ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...,     TransformersKwargs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     logging...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `configuration_deepseek_vl`

Occurrences: 1

Context: ...MAPPING, AutoConfig, AutoModel from ..deepseek_vl.configuration_deepseek_vl import DeepseekVLConfig from ..deepseek_vl.image_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...reorder_images, ) from ...image_transforms import convert_to_rgb, to_channel_dimension_format from ...image_utils ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `custom_args`

Occurrences: 2

Context: ...embeds      @can_return_tuple     @auto_docstring(custom_args=DEEPSEEK_VL_COMMON_CUSTOM_ARGS)     def forward( ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `data_format`

Occurrences: 9

Context: ... Optional[Union[str, TensorType]] = None,         data_format: Union[str, ChannelDimension] = ChannelDimension....

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `deepseek_vl`

Occurrences: 5

Context: ...port CONFIG_MAPPING, AutoConfig, AutoModel from ..deepseek_vl.configuration_deepseek_vl import DeepseekVLConfig...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `deepseek_vl_hybrid`

Occurrences: 1

Context: ...tion = model.config     ```"""      model_type = "deepseek_vl_hybrid"     sub_configs = {"text_config": AutoConfig, "v...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `default_to_square`

Occurrences: 6

Context: ...     high_res_size = get_size_dict(high_res_size, default_to_square=True)          self.high_res_size = high_res_size...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `disable_grouping`

Occurrences: 7

Context: ...std: Optional[Union[float, list[float]]],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...td` parameter in the `preprocess` method.         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `do_normalize`

Occurrences: 23

Context: ...or` parameter in the `preprocess` method.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `do_pad`

Occurrences: 16

Context: ...     Whether to convert the image to RGB.         do_pad (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `do_rescale`

Occurrences: 23

Context: ...le` parameter in the `preprocess` method.         do_rescale (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `do_resize`

Occurrences: 24

Context: ...use if resizing the image. Only has an effect if `do_resize` is set to `True`. Can be         overridden by t...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...tention_mask = image_attention_mask.unsqueeze(-1).expand_as(inputs_embeds).to(inputs_embeds.device)          ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `fan_out`

Occurrences: 1

Context: ...        init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu")             if module.bias...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...t_size_dict(high_res_size)          images = self.fetch_images(images)         images = make_flat_list_of_images...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 2

Context: ...gs,     auto_docstring,     can_return_tuple,     filter_out_non_signature_kwargs,     logging, ) from ..auto import CONFIG_MAPPING...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `forward`

Occurrences: 4

Context: ...tride=2, padding=1, bias=False         )      def forward(self, features: torch.Tensor) -> torch.Tensor:   ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...]          self.high_res_vision_model = AutoModel.from_config(config.high_res_vision_config)         self.high_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `functional`

Occurrences: 2

Context: ...ch.nn as nn from torchvision.transforms.v2 import functional as F  from ... import initialization as init from...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `get_high_res_image_features`

Occurrences: 2

Context: ...output = output[0]         return output      def get_high_res_image_features(self, pixel_values):         output = self.high_r...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...output.shape[-1])          return output      def get_image_features(self, pixel_values, high_res_pixel_values):      ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          if pixel_values is not None...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt SamLayerNorm, SamVisionNeck   logger = logging.get_logger(__name__)   DEEPSEEK_VL_COMMON_CUSTOM_ARGS = r"""...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `get_low_res_image_features`

Occurrences: 2

Context: ...os(1))          super().__init__(config)      def get_low_res_image_features(self, pixel_values):         output = self.vision...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `get_size_dict`

Occurrences: 6

Context: ...    BaseImageProcessorFast,     BatchFeature,     get_size_dict,     group_images_by_shape,     reorder_images, )...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `global_attn_index`

Occurrences: 2

Context: ...e // config.vision_config.patch_size         self.global_attn_index = config.high_res_vision_config.global_attn_index...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `global_attn_indexes`

Occurrences: 1

Context: ...global_attn_index = config.high_res_vision_config.global_attn_indexes[0]          self.high_res_vision_model = AutoMode...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `global_hidden_state`

Occurrences: 6

Context: ...     hidden_states = output.hidden_states         global_hidden_state = hidden_states[self.global_attn_index + 1]  # +1...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `group_images_by_shape`

Occurrences: 4

Context: ...sorFast,     BatchFeature,     get_size_dict,     group_images_by_shape,     reorder_images, ) from ...image_transforms i...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `grouped_high_res_images`

Occurrences: 2

Context: ...esize returns images with different sizes         grouped_high_res_images, grouped_high_res_images_index = group_images_by_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `grouped_high_res_images_index`

Occurrences: 3

Context: ... different sizes         grouped_high_res_images, grouped_high_res_images_index = group_images_by_shape(             high_res_res...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `grouped_images_index`

Occurrences: 2

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `grouped_resized_images`

Occurrences: 2

Context: ..._grouped, grouped_high_res_images_index)          grouped_resized_images, grouped_resized_images_index = group_images_by_s...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `grouped_resized_images_index`

Occurrences: 2

Context: ...es_images_index)          grouped_resized_images, grouped_resized_images_index = group_images_by_shape(             resized_imag...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...t__()          in_channels = config.vision_config.hidden_size         high_res_in_channels = config.high_res_vi...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `hidden_states`

Occurrences: 9

Context: ....high_res_vision_proj(last_hidden_state)          hidden_states = output.hidden_states         global_hidden_stat...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_background_color`

Occurrences: 7

Context: ... if high_res_image_mean is None:             self.high_res_background_color = (127, 127, 127)         else:             self....

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_image`

Occurrences: 14

Context: ...s = []         for image in images:             # high_res_image: resize (high) -> rescale -> normalize (high)    ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_image_mean`

Occurrences: 30

Context: ...sample` parameter in the `preprocess` method.     high_res_image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_image_std`

Occurrences: 26

Context: ...e_mean` parameter in the `preprocess` method.     high_res_image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_in_channels`

Occurrences: 2

Context: ...annels = config.vision_config.hidden_size         high_res_in_channels = config.high_res_vision_config.output_channels *...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_interpolation`

Occurrences: 3

Context: ...= kwargs.pop("high_res_resample")         kwargs["high_res_interpolation"] = (             pil_torch_interpolation_mapping...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_padded_images`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         high_res_padded_images = {}         high_res_processed_images_grouped = ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_pixel_values`

Occurrences: 19

Context: ...me__)   DEEPSEEK_VL_COMMON_CUSTOM_ARGS = r"""     high_res_pixel_values (`torch.FloatTensor` of shape `(batch_size, num_c...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_processed_images`

Occurrences: 5

Context: ..._grouped[shape] = stacked_high_res_images         high_res_processed_images = reorder_images(high_res_processed_images_groupe...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_processed_images_grouped`

Occurrences: 3

Context: ...    )         high_res_padded_images = {}         high_res_processed_images_grouped = {}         for shape, stacked_high_res_images i...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_resample`

Occurrences: 21

Context: ...parameter in the `preprocess`         method.     high_res_resample (`PILImageResampling`, *optional*, defaults to `R...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_resized_images`

Occurrences: 2

Context: ..._grouped[shape] = stacked_high_res_images         high_res_resized_images = reorder_images(high_res_resized_images_grouped,...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_resized_images_grouped`

Occurrences: 3

Context: ...mages, disable_grouping=disable_grouping)         high_res_resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_size`

Occurrences: 30

Context: ...      falls below this value after resizing.      high_res_size (`dict`, *optional*, defaults to `{"height": 1024...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_size_dict`

Occurrences: 2

Context: ..._size is not None else self.high_res_size         high_res_size_dict = get_size_dict(high_res_size)          images = ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_alpha`

Occurrences: 3

Context: ...eekVLHybridModel):             init.zeros_(module.high_res_vision_alpha)   class DeepseekVLHybridModel(DeepseekVLModel): ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_config`

Occurrences: 19

Context: ...ect or dictionary of the vision backbone.         high_res_vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_encodings`

Occurrences: 6

Context: ...,         vision_encodings: torch.Tensor,         high_res_vision_encodings: torch.Tensor,     ) -> torch.Tensor:         vis...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_model`

Occurrences: 2

Context: ...ision_config.global_attn_indexes[0]          self.high_res_vision_model = AutoModel.from_config(config.high_res_vision_co...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_neck`

Occurrences: 2

Context: ...onfig(config.high_res_vision_config)         self.high_res_vision_neck = DeepseekVLSamVisionNeck(config.high_res_vision_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `high_res_vision_proj`

Occurrences: 5

Context: ...near(in_channels, out_channels // 2)         self.high_res_vision_proj = nn.Linear(high_res_in_channels, out_channels //...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_attention_mask`

Occurrences: 7

Context: ...            if input_ids is None:                 image_attention_mask = inputs_embeds == self.get_input_embeddings()(  ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_embeds`

Occurrences: 3

Context: ...puts_embeds).to(inputs_embeds.device)             image_embeds = self.get_image_features(pixel_values, high_res_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...(pixel_values, high_res_pixel_values)             image_features = image_embeds.reshape(-1, inputs_embeds.shape[-1...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_hidden_states`

Occurrences: 3

Context: ...     attentions=lm_output.attentions,             image_hidden_states=image_embeds if pixel_values is not None else Non...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_mean`

Occurrences: 26

Context: ...ze` parameter in the `preprocess` method.         image_mean (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_processing_deepseek_vl`

Occurrences: 1

Context: ...eek_vl import DeepseekVLConfig from ..deepseek_vl.image_processing_deepseek_vl import DeepseekVLImageProcessor from ..deepseek_v...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_processing_deepseek_vl_fast`

Occurrences: 1

Context: ...mport DeepseekVLImageProcessor from ..deepseek_vl.image_processing_deepseek_vl_fast import DeepseekVLImageProcessorFast from ..deepse...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ... as init from ...cache_utils import Cache from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFea...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ... if images is not None:             inputs = self.image_processor(images, **output_kwargs["images_kwargs"])        ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...FloatTensor` of shape `(batch_size, num_channels, image_size, image_size), *optional*):         The tensors co...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_std`

Occurrences: 24

Context: ...an` parameter in the `preprocess` method.         image_std (`float` or `list[float]`, *optional*, defaults t...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_token`

Occurrences: 2

Context: ...prompt_strings = []         one_img_tokens = self.image_token * self.num_image_tokens         for prompt in tex...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_token_id`

Occurrences: 6

Context: ...y of the high resolution vision backbone.         image_token_id (`int`, *optional*, defaults to 100015):         ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_transforms import convert_to_rgb, to_channel_dimension_forma...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...nvert_to_rgb, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `images_embeds`

Occurrences: 2

Context: ...res_image_features(high_res_pixel_values)         images_embeds = self.aligner(vision_encodings, high_res_vision_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...s = self.image_processor(images, **output_kwargs["images_kwargs"])             data["pixel_values"] = inputs["pix...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...ybridConfig):         super().__init__()          in_channels = config.vision_config.hidden_size         high_r...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...eInput,     PILImageResampling,     SizeDict,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_image...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...essorKwargs, tokenizer_init_kwargs=self.tokenizer.init_kwargs, **kwargs         )         if text is None and i...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sforms.v2 import functional as F  from ... import initialization as init from ...cache_utils import Cache from ......

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...ule.weight, mean=0.0, std=self.config.text_config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `input_channel_dim`

Occurrences: 2

Context: ...= to_channel_dimension_format(image, data_format, input_channel_dim=input_data_format)             high_res_image = t...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `input_data_format`

Occurrences: 22

Context: ...annelDimension] = ChannelDimension.FIRST,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...STOM_ARGS)     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `inputs_embeds`

Occurrences: 22

Context: ...ition: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         use_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `is_scaled_image`

Occurrences: 2

Context: ...SizeDict,     infer_channel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     pil_torch_inte...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv2d):             init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...nfig.output_channels, config.output_channels * 2, kernel_size=3, stride=2, padding=1, bias=False         )     ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...n_mask, image_features)          lm_output = self.language_model(             inputs_embeds=inputs_embeds,        ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...,             return_dict=True,         )         last_hidden_state = output.last_hidden_state         last_hidden_st...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `lm_output`

Occurrences: 5

Context: ...er(image_attention_mask, image_features)          lm_output = self.language_model(             inputs_embeds=...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `logits_to_keep`

Occurrences: 10

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `low_res_image`

Occurrences: 1

Context: ...igh) -> rescale -> normalize (high)             # low_res_image:  resize (high) -> rescale -> resize (low) -> nor...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `low_res_resample`

Occurrences: 4

Context: ...        else high_res_resample         )          low_res_resample = kwargs.pop("resample")         kwargs["interpol...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...hannel_dimension_format,     is_scaled_image,     make_flat_list_of_images,     pil_torch_interpolation_mapping,     to_nump...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `masked_scatter`

Occurrences: 1

Context: ....dtype)             inputs_embeds = inputs_embeds.masked_scatter(image_attention_mask, image_features)          lm...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `min_size`

Occurrences: 11

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     min_size (`int`, *optional*, defaults to 14):         The ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `model_input_names`

Occurrences: 3

Context: ...r to pad the image to square or not.     """      model_input_names = ["pixel_values", "high_res_pixel_values"]     v...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ts_to_keep=None,         **kwargs,     ):         model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `model_type`

Occurrences: 4

Context: ... >>> configuration = model.config     ```"""      model_type = "deepseek_vl_hybrid"     sub_configs = {"text_c...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `modeling_deepseek_vl`

Occurrences: 1

Context: ...t DeepseekVLImageProcessorFast from ..deepseek_vl.modeling_deepseek_vl import (     DeepseekVLForConditionalGeneration, ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `modeling_idefics`

Occurrences: 1

Context: ...ocessor, DeepseekVLProcessorKwargs from ..idefics.modeling_idefics import IdeficsBaseModelOutputWithPast, IdeficsCau...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `modeling_sam`

Occurrences: 1

Context: ...ithPast, IdeficsCausalLMOutputWithPast from ..sam.modeling_sam import SamLayerNorm, SamVisionNeck   logger = log...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ainedModel(DeepseekVLPreTrainedModel):     @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...alues (`torch.FloatTensor` of shape `(batch_size, num_channels, image_size, image_size), *optional*):         Th...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `num_image_tokens`

Occurrences: 1

Context: ...         one_img_tokens = self.image_token * self.num_image_tokens         for prompt in text:             prompt = ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `one_img_tokens`

Occurrences: 2

Context: ...of strings")          prompt_strings = []         one_img_tokens = self.image_token * self.num_image_tokens       ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `out_channels`

Occurrences: 5

Context: ...igh_res_vision_config.output_channels * 4         out_channels = config.text_config.hidden_size          self.vi...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `output_channels`

Occurrences: 5

Context: ...       self.conv1 = nn.Conv2d(             config.output_channels, config.output_channels * 2, kernel_size=3, strid...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `output_hidden_states`

Occurrences: 1

Context: ...           pixel_values=pixel_values,             output_hidden_states=True,             return_dict=True,         )    ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `output_kwargs`

Occurrences: 3

Context: ... when `images` is not `None`.         """         output_kwargs = self._merge_kwargs(             DeepseekVLHybri...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `output_size`

Occurrences: 8

Context: ...onProj(nn.Module):     def __init__(self, config, output_size: int = 24):         super().__init__()         se...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `pad_to_square`

Occurrences: 4

Context: ...x size`                     high_res_image = self.pad_to_square(                         image=high_res_image,   ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `past_key_values`

Occurrences: 13

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ....vision_config.image_size // config.vision_config.patch_size         self.global_attn_index = config.high_res_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `pil_torch_interpolation_mapping`

Occurrences: 3

Context: ...s_scaled_image,     make_flat_list_of_images,     pil_torch_interpolation_mapping,     to_numpy_array,     valid_images,     valida...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `pixel_values`

Occurrences: 27

Context: ...config)      def get_low_res_image_features(self, pixel_values):         output = self.vision_model(pixel_values...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.image_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `preprocess`

Occurrences: 21

Context: ...erridden by the `high_res_size` parameter in the `preprocess`         method.     high_res_resample (`PILImage...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `processed_images`

Occurrences: 5

Context: ...ed_images_grouped[shape] = stacked_images         processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `processed_images_grouped`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `processing_deepseek_vl`

Occurrences: 1

Context: ...  DeepseekVLPreTrainedModel, ) from ..deepseek_vl.processing_deepseek_vl import DeepseekVLProcessor, DeepseekVLProcessorKw...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ges,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs, Unpack from ...tokenization_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `prompt_strings`

Occurrences: 3

Context: ...provide a string, or a list of strings")          prompt_strings = []         one_img_tokens = self.image_token * ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `reorder_images`

Occurrences: 5

Context: ...    get_size_dict,     group_images_by_shape,     reorder_images, ) from ...image_transforms import convert_to_rgb...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `rescale_and_normalize`

Occurrences: 2

Context: ...malize             stacked_high_res_images = self.rescale_and_normalize(                 stacked_high_res_images,        ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `rescale_factor`

Occurrences: 20

Context: ...ther to rescale the image by the specified scale `rescale_factor`. Can be overridden by the             `do_rescal...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...else high_res_processed_images         )          resized_images_grouped = {}         for shape, stacked_high_res_padded_i...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...ld be attended to by the model (when             `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `return_dict`

Occurrences: 1

Context: ...           output_hidden_states=True,             return_dict=True,         )         last_hidden_state = outpu...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...tional[Union[float, list[float]]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `sam_vision_model`

Occurrences: 1

Context: ...ype"] = high_res_vision_config.get("model_type", "sam_vision_model")             high_res_vision_config = CONFIG_MAP...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...h_size, hidden_size, height, width -> batch_size, seq_len, hidden_size         output = output.permute(0, 2...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `size_dict`

Occurrences: 2

Context: ...= size if size is not None else self.size         size_dict = get_size_dict(size)         high_res_size = hig...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `stacked_high_res_images`

Occurrences: 9

Context: ...tems():             if do_resize:                 stacked_high_res_images = self.resize(                     image=stacked_...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `stacked_high_res_padded_images`

Occurrences: 2

Context: ...   resized_images_grouped = {}         for shape, stacked_high_res_padded_images in high_res_padded_images.items():             if...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...es_resized_images_grouped = {}         for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `sub_configs`

Occurrences: 1

Context: ...```"""      model_type = "deepseek_vl_hybrid"     sub_configs = {"text_config": AutoConfig, "vision_config": Au...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `tensor_type`

Occurrences: 2

Context: ...es_images}         return BatchFeature(data=data, tensor_type=return_tensors)   class DeepseekVLHybridImageProc...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `text_config`

Occurrences: 8

Context: ...Config`] for more information.      Args:         text_config (`Union[AutoConfig, dict]`, *optional*, defaults ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `text_kwargs`

Occurrences: 1

Context: ...= self.tokenizer(prompt_strings, **output_kwargs["text_kwargs"])          # process images if pixel_values are ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 3

Context: ...) from ...image_transforms import convert_to_rgb, to_channel_dimension_format from ...image_utils import (     OPENAI_CLIP_MEAN...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ..._images,     pil_torch_interpolation_mapping,     to_numpy_array,     valid_images,     validate_preprocess_argume...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...cessing_utils import ImagesKwargs, Unpack from ...tokenization_utils_base import (     PreTokenizedInput,     TextInput, ) ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...rgs(             DeepseekVLHybridProcessorKwargs, tokenizer_init_kwargs=self.tokenizer.init_kwargs, **kwargs         )   ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `torch`

Occurrences: 40

Context: ...ense.  from typing import Optional, Union  import torch import torch.nn as nn from torchvision.transforms...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torchvision.transforms.v2 import funct...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...l, Union  import torch import torch.nn as nn from torchvision.transforms.v2 import functional as F  from ... import initializ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...bulary.      Example:      ```python     >>> from transformers import DeepseekVLHybridConfig, DeepseekVLHybridMo...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from typing import Optional, Union  import torch import torch...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         use_cache: Optional[bool] = None,         logits_to_keep: U...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...ch_interpolation_mapping,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...pro...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...s = ["pixel_values", "high_res_pixel_values"]     valid_kwargs = DeepseekVLHybridImageProcessorKwargs      def _...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 2

Context: ...apping,     to_numpy_array,     valid_images,     validate_preprocess_arguments, ) from ...processing_utils import ImagesKwargs, ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `vision_config`

Occurrences: 8

Context: ...bject or dictionary of the text backbone.         vision_config (`Union[AutoConfig, dict]`,  *optional*, defaults...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `vision_encodings`

Occurrences: 6

Context: ...channels)      def forward(         self,         vision_encodings: torch.Tensor,         high_res_vision_encodings:...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ...atures(self, pixel_values):         output = self.vision_model(pixel_values)         output = output[0]         ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `vision_proj`

Occurrences: 2

Context: ...ls = config.text_config.hidden_size          self.vision_proj = nn.Linear(in_channels, out_channels // 2)      ...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...nd is_scaled_image(images[0]):             logger.warning_once(                 "It looks like you are trying to...

[View in documentation](modular_deepseek_vl_hybrid.py_docs.md)

