# Keywords: modular_llava_onevision.py

**File**: `src/transformers/models/llava_onevision/modular_llava_onevision.py`
**Keywords extracted**: 206

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...eature from ...image_processing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from ...im...

[View in documentation](modular_llava_onevision.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...mport Cache from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseIm...

[View in documentation](modular_llava_onevision.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...s,     unpad_image, )  from ...cache_utils import Cache from ...image_processing_utils import BatchFeatur...

[View in documentation](modular_llava_onevision.py_docs.md)

### `ChannelDimension`

Occurrences: 3

Context: ... (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     Size...

[View in documentation](modular_llava_onevision.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ..., ) from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_llava_onevision.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...atures(         self,         pixel_values: torch.FloatTensor,         image_sizes: torch.Tensor,         visio...

[View in documentation](modular_llava_onevision.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_llava_onevision.py_docs.md)

### `Image`

Occurrences: 2

Context: ...e:          ```python         >>> from PIL import Image         >>> import requests         >>> import to...

[View in documentation](modular_llava_onevision.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...N,     OPENAI_CLIP_STD,     ChannelDimension,     ImageInput,     PILImageResampling,     SizeDict,     get_im...

[View in documentation](modular_llava_onevision.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...st[list[int]],         interpolation: Optional["F.InterpolationMode"],         do_center_crop: bool,         crop_siz...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaImageProcessorFast`

Occurrences: 1

Context: ...sformers.models.llava.image_processing_llava_fast.LlavaImageProcessorFast.pad_to_square     def pad_to_square(         self...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaNextImageProcessorFast`

Occurrences: 2

Context: ...lava_next.image_processing_llava_next_fast import LlavaNextImageProcessorFast from transformers.models.llava_next_video.modelin...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaNextVideoForConditionalGeneration`

Occurrences: 2

Context: ...t (     LlavaNextVideoCausalLMOutputWithPast,     LlavaNextVideoForConditionalGeneration,     LlavaNextVideoModel,     LlavaNextVideoModel...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaNextVideoModel`

Occurrences: 2

Context: ...,     LlavaNextVideoForConditionalGeneration,     LlavaNextVideoModel,     LlavaNextVideoModelOutputWithPast,     Llava...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaNextVideoModelOutputWithPast`

Occurrences: 2

Context: ...nditionalGeneration,     LlavaNextVideoModel,     LlavaNextVideoModelOutputWithPast,     LlavaNextVideoPreTrainedModel,     Transform...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaNextVideoPreTrainedModel`

Occurrences: 2

Context: ...Model,     LlavaNextVideoModelOutputWithPast,     LlavaNextVideoPreTrainedModel,     TransformersKwargs,     get_anyres_image_gri...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaOnevisionCausalLMOutputWithPast`

Occurrences: 3

Context: ...vaNextVideoModelOutputWithPast):     pass   class LlavaOnevisionCausalLMOutputWithPast(LlavaNextVideoCausalLMOutputWithPast):     pass  ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaOnevisionForConditionalGeneration`

Occurrences: 4

Context: ...s_videos is not None else None,         )   class LlavaOnevisionForConditionalGeneration(LlavaNextVideoForConditionalGeneration):     @can...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaOnevisionImageProcessorFast`

Occurrences: 2

Context: ...s   logger = logging.get_logger(__name__)   class LlavaOnevisionImageProcessorFast(LlavaNextImageProcessorFast):     resample = PILI...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaOnevisionImageProcessorKwargs`

Occurrences: 2

Context: ..., ) from .image_processing_llava_onevision import LlavaOnevisionImageProcessorKwargs   logger = logging.get_logger(__name__)   class L...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaOnevisionModel`

Occurrences: 2

Context: ...(LlavaNextVideoPreTrainedModel):     pass   class LlavaOnevisionModel(LlavaNextVideoModel):     def __init__(self, conf...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaOnevisionModelOutputWithPast`

Occurrences: 3

Context: ...    tensor_type=return_tensors,         )   class LlavaOnevisionModelOutputWithPast(LlavaNextVideoModelOutputWithPast):     pass   cl...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaOnevisionPreTrainedModel`

Occurrences: 2

Context: ...extVideoCausalLMOutputWithPast):     pass   class LlavaOnevisionPreTrainedModel(LlavaNextVideoPreTrainedModel):     pass   class ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LlavaOnevisionProcessor`

Occurrences: 2

Context: ...import torch         >>> from transformers import LlavaOnevisionProcessor, LlavaOnevisionForConditionalGeneration          ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `LongTensor`

Occurrences: 20

Context: ... = None,         batch_num_images: Optional[torch.LongTensor] = None,     ):         """         Obtains image...

[View in documentation](modular_llava_onevision.py_docs.md)

### `Optional`

Occurrences: 47

Context: ...nder the License.  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modular_llava_onevision.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...sion,     ImageInput,     PILImageResampling,     SizeDict,     get_image_size, ) from ...modeling_flash_att...

[View in documentation](modular_llava_onevision.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TensorType,     auto_docstring,     can_return_tuple,     lo...

[View in documentation](modular_llava_onevision.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...tWithPast,     LlavaNextVideoPreTrainedModel,     TransformersKwargs,     get_anyres_image_grid_shape,     image_size_...

[View in documentation](modular_llava_onevision.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...shAttentionKwargs from ...processing_utils import Unpack from ...utils import (     TensorType,     auto_d...

[View in documentation](modular_llava_onevision.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...kground_color) != num_channels:             raise ValueError(                 f"background_color must have no ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...LlavaOnevisionModel(LlavaNextVideoModel):     def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...cess(images, batch_num_images, **kwargs)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](modular_llava_onevision.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...mpt = processor.apply_chat_template(conversation, add_generation_prompt=True)          >>> image_file = "http://images.co...

[View in documentation](modular_llava_onevision.py_docs.md)

### `all_feat_len`

Occurrences: 1

Context: ...        image_features (`torch.Tensor` of shape `(all_feat_len, embed_dim)`)             feature_lens (`list[int...

[View in documentation](modular_llava_onevision.py_docs.md)

### `anyres_max_`

Occurrences: 1

Context: ... max_num_patches = int(vision_aspect_ratio.strip("anyres_max_"))                 channels, curr_height, curr_wi...

[View in documentation](modular_llava_onevision.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...  },         ... ]         >>> prompt = processor.apply_chat_template(conversation, add_generation_prompt=True)        ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `apply_pooling`

Occurrences: 2

Context: ... return new_image_features, feature_lens      def apply_pooling(self, image_features):         height = width = s...

[View in documentation](modular_llava_onevision.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...ideos: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.Tensor] = None,         position_...

[View in documentation](modular_llava_onevision.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...Unpack from ...utils import (     TensorType,     auto_docstring,     can_return_tuple,     logging, ) from .image...

[View in documentation](modular_llava_onevision.py_docs.md)

### `background_color`

Occurrences: 9

Context: ...    self,         images: "torch.Tensor",         background_color: Union[int, tuple[int, int, int]] = 0,     ) -> "...

[View in documentation](modular_llava_onevision.py_docs.md)

### `base_image_feature`

Occurrences: 3

Context: ...   if image_feature.shape[0] > 1:                 base_image_feature = image_feature[0]                 image_feature ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...tokens=20, do_sample=False)         >>> processor.batch_decode(output, skip_special_tokens=True)[0]         "use...

[View in documentation](modular_llava_onevision.py_docs.md)

### `batch_frames`

Occurrences: 3

Context: ...e // self.config.vision_config.patch_size         batch_frames, seq_len, dim = image_features.shape         imag...

[View in documentation](modular_llava_onevision.py_docs.md)

### `batch_num_images`

Occurrences: 21

Context: ...el_input_names = ["pixel_values", "image_sizes", "batch_num_images"]      # Copied from transformers.models.llava.im...

[View in documentation](modular_llava_onevision.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ...    pixel_values (`torch.FloatTensor]` of shape `(batch_size, num_patches, channels, height, width)`)         ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `cache_position`

Occurrences: 10

Context: ...      return_dict: Optional[bool] = None,         cache_position: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_llava_onevision.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ..._size_to_num_patches,     unpad_image, )  from ...cache_utils import Cache from ...image_processing_utils impor...

[View in documentation](modular_llava_onevision.py_docs.md)

### `can_return_tuple`

Occurrences: 2

Context: ... import (     TensorType,     auto_docstring,     can_return_tuple,     logging, ) from .image_processing_llava_onev...

[View in documentation](modular_llava_onevision.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...                     stacked_image_patches = self.center_crop(stacked_image_patches, crop_size)                ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `crop_size`

Occurrences: 6

Context: ..._STD     size = {"height": 384, "width": 384}     crop_size = None     default_to_square = False     do_resiz...

[View in documentation](modular_llava_onevision.py_docs.md)

### `curr_height`

Occurrences: 3

Context: ...o.strip("anyres_max_"))                 channels, curr_height, curr_width = image_feature.shape                ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `curr_width`

Occurrences: 3

Context: ...es_max_"))                 channels, curr_height, curr_width = image_feature.shape                 ratio = mat...

[View in documentation](modular_llava_onevision.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...ght": 384, "width": 384}     crop_size = None     default_to_square = False     do_resize = True     do_center_crop =...

[View in documentation](modular_llava_onevision.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...llava-onevision-qwen2-7b-ov-hf", dtype="float16", device_map="cuda:0")         >>> processor = LlavaOnevisionP...

[View in documentation](modular_llava_onevision.py_docs.md)

### `disable_grouping`

Occurrences: 3

Context: ...oat, list[float]]],         do_pad: bool,         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](modular_llava_onevision.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...efault_to_square = False     do_resize = True     do_center_crop = None     do_rescale = True     do_normalize = T...

[View in documentation](modular_llava_onevision.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     do_pad = True     image_grid_pinpoints...

[View in documentation](modular_llava_onevision.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...  do_center_crop = None     do_rescale = True     do_normalize = True     do_convert_rgb = True     do_pad = Tru...

[View in documentation](modular_llava_onevision.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...do_normalize = True     do_convert_rgb = True     do_pad = True     image_grid_pinpoints = [[384, 384], [3...

[View in documentation](modular_llava_onevision.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...   do_resize = True     do_center_crop = None     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](modular_llava_onevision.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...rop_size = None     default_to_square = False     do_resize = True     do_center_crop = None     do_rescale =...

[View in documentation](modular_llava_onevision.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False)         >>> processor.batch_decode(output,...

[View in documentation](modular_llava_onevision.py_docs.md)

### `embed_dim`

Occurrences: 5

Context: ...mages, each of shape `(num_patches, image_length, embed_dim)`)                 List of image feature tensor, ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `feature_lens`

Occurrences: 7

Context: ...of shape `(all_feat_len, embed_dim)`)             feature_lens (`list[int]`)                 token length of eac...

[View in documentation](modular_llava_onevision.py_docs.md)

### `forward`

Occurrences: 3

Context: ...e[1], -1)          return video_features      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modular_llava_onevision.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...>> model = LlavaOnevisionForConditionalGeneration.from_pretrained("llava-hf/llava-onevision-qwen2-7b-ov-hf", dtype=...

[View in documentation](modular_llava_onevision.py_docs.md)

### `functional`

Occurrences: 3

Context: ...h import nn from torchvision.transforms.v2 import functional as F  from transformers.models.llava_next.image_p...

[View in documentation](modular_llava_onevision.py_docs.md)

### `get_anyres_image_grid_shape`

Occurrences: 2

Context: ...VideoPreTrainedModel,     TransformersKwargs,     get_anyres_image_grid_shape,     image_size_to_num_patches,     unpad_image, ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ..., -1, dim)         return image_features      def get_image_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_llava_onevision.py_docs.md)

### `get_image_size`

Occurrences: 3

Context: ...eInput,     PILImageResampling,     SizeDict,     get_image_size, ) from ...modeling_flash_attention_utils import ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._embeds is None:             inputs_embeds = self.get_input_embeddings()(input_ids)          # Images are processed with...

[View in documentation](modular_llava_onevision.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...aOnevisionImageProcessorKwargs   logger = logging.get_logger(__name__)   class LlavaOnevisionImageProcessorFas...

[View in documentation](modular_llava_onevision.py_docs.md)

### `get_placeholder_mask`

Occurrences: 2

Context: ...s.dtype)             special_image_mask, _ = self.get_placeholder_mask(                 input_ids, inputs_embeds=inputs_...

[View in documentation](modular_llava_onevision.py_docs.md)

### `get_video_features`

Occurrences: 2

Context: ...         )         return image_features      def get_video_features(         self,         pixel_values: torch.FloatT...

[View in documentation](modular_llava_onevision.py_docs.md)

### `grid_pinpoints`

Occurrences: 1

Context: ...               image_size=imsize,                 grid_pinpoints=self.config.image_grid_pinpoints,                ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `group_images_by_shape`

Occurrences: 2

Context: ...cessing_utils_fast import BaseImageProcessorFast, group_images_by_shape, reorder_images from ...image_utils import (     ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `grouped_image_patches`

Occurrences: 2

Context: ... processed_image_patches_grouped = {}             grouped_image_patches, grouped_image_patches_index = group_images_by_sh...

[View in documentation](modular_llava_onevision.py_docs.md)

### `grouped_image_patches_index`

Occurrences: 2

Context: ...s_grouped = {}             grouped_image_patches, grouped_image_patches_index = group_images_by_shape(                 image_pa...

[View in documentation](modular_llava_onevision.py_docs.md)

### `hidden_states`

Occurrences: 10

Context: ...          selected_image_feature = image_features.hidden_states[vision_feature_layer]         else:             h...

[View in documentation](modular_llava_onevision.py_docs.md)

### `hs_pool`

Occurrences: 4

Context: ...s[vision_feature_layer]         else:             hs_pool = [image_features.hidden_states[layer_idx] for la...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_feature`

Occurrences: 35

Context: ...    """         Reshape, unpad and then pack each image_feature into a single image_features tensor containing al...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_features`

Occurrences: 40

Context: ...sion_resampler      def pack_image_features(self, image_features, image_sizes, image_newline=None, vision_aspect_r...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_file`

Occurrences: 2

Context: ...rsation, add_generation_prompt=True)          >>> image_file = "http://images.cocodataset.org/val2017/00000003...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_grid_pinpoints`

Occurrences: 5

Context: ...e     do_convert_rgb = True     do_pad = True     image_grid_pinpoints = [[384, 384], [384, 768], [384, 1152], [384, 153...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_hidden_states`

Occurrences: 3

Context: ...       attentions=outputs.attentions,             image_hidden_states=image_features if pixel_values is not None else N...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_idx`

Occurrences: 3

Context: ...atures = []         feature_lens = []         for image_idx, image_feature in enumerate(image_features):     ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_length`

Occurrences: 2

Context: ...f length num_images, each of shape `(num_patches, image_length, embed_dim)`)                 List of image featu...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_mean`

Occurrences: 4

Context: ...t):     resample = PILImageResampling.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_newline`

Occurrences: 11

Context: ...image_features(self, image_features, image_sizes, image_newline=None, vision_aspect_ratio="anyres_max_9"):       ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_num_patches`

Occurrences: 4

Context: ....vision_aspect_ratio         )          # ! infer image_num_patches from image_sizes         if batch_num_images is N...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_patches`

Occurrences: 3

Context: ...             if need_patching[i]:                 image_patches = self._get_image_patches(                     im...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_processing_llava_fast`

Occurrences: 1

Context: ...es"]      # Copied from transformers.models.llava.image_processing_llava_fast.LlavaImageProcessorFast.pad_to_square     def pad...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_processing_llava_next_fast`

Occurrences: 1

Context: ...ctional as F  from transformers.models.llava_next.image_processing_llava_next_fast import LlavaNextImageProcessorFast from transform...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_processing_llava_onevision`

Occurrences: 1

Context: ...tring,     can_return_tuple,     logging, ) from .image_processing_llava_onevision import LlavaOnevisionImageProcessorKwargs   logge...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...mage, )  from ...cache_utils import Cache from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseImageProcessorFast, group_images_by_sh...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_size`

Occurrences: 5

Context: ...       height = width = self.config.vision_config.image_size // self.config.vision_config.patch_size          ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_size_to_num_patches`

Occurrences: 2

Context: ...rmersKwargs,     get_anyres_image_grid_shape,     image_size_to_num_patches,     unpad_image, )  from ...cache_utils import C...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_sizes`

Occurrences: 23

Context: ...t: skip     model_input_names = ["pixel_values", "image_sizes", "batch_num_images"]      # Copied from transfor...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_sizes_videos`

Occurrences: 9

Context: ...deos: Optional[torch.FloatTensor] = None,         image_sizes_videos: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...ing.BICUBIC     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 384, "wid...

[View in documentation](modular_llava_onevision.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...st, group_images_by_shape, reorder_images from ...image_utils import (     OPENAI_CLIP_MEAN,     OPENAI_CLIP_ST...

[View in documentation](modular_llava_onevision.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ..._features      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel...

[View in documentation](modular_llava_onevision.py_docs.md)

### `inputs_embeds`

Occurrences: 25

Context: ... past_key_values: Optional[Cache] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         visi...

[View in documentation](modular_llava_onevision.py_docs.md)

### `language_model`

Occurrences: 1

Context: ...deo_mask, video_features)          outputs = self.language_model(             attention_mask=attention_mask,      ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...rn LlavaOnevisionModelOutputWithPast(             last_hidden_state=outputs.last_hidden_state,             past_key_v...

[View in documentation](modular_llava_onevision.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...          hs_pool = [image_features.hidden_states[layer_idx] for layer_idx in vision_feature_layer]          ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `list`

Occurrences: 21

Context: ...tchFeature:         if isinstance(images, (tuple, list)) and isinstance(images[0], (tuple, list)):      ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `llava_next`

Occurrences: 1

Context: ... import functional as F  from transformers.models.llava_next.image_processing_llava_next_fast import LlavaNext...

[View in documentation](modular_llava_onevision.py_docs.md)

### `llava_next_video`

Occurrences: 1

Context: ...vaNextImageProcessorFast from transformers.models.llava_next_video.modeling_llava_next_video import (     LlavaNextV...

[View in documentation](modular_llava_onevision.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...p, int) else logits_to_keep         logits = self.lm_head(hidden_states[:, slice_indices, :])          loss...

[View in documentation](modular_llava_onevision.py_docs.md)

### `logits_to_keep`

Occurrences: 9

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(                 logits=logits, labels=labels, vo...

[View in documentation](modular_llava_onevision.py_docs.md)

### `masked_scatter`

Occurrences: 2

Context: ...      )             inputs_embeds = inputs_embeds.masked_scatter(special_image_mask, image_features)          # Vi...

[View in documentation](modular_llava_onevision.py_docs.md)

### `math`

Occurrences: 4

Context: ...ions and # limitations under the License.  import math from typing import Optional, Union  import torch ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `max_dim`

Occurrences: 5

Context: ...ch the number of channels"             )          max_dim = max(height, width)         paste_x_left = (max_...

[View in documentation](modular_llava_onevision.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...6)          >>> output = model.generate(**inputs, max_new_tokens=20, do_sample=False)         >>> processor.batch_...

[View in documentation](modular_llava_onevision.py_docs.md)

### `max_num_patches`

Occurrences: 2

Context: ..._feature, image_sizes[image_idx])                 max_num_patches = int(vision_aspect_ratio.strip("anyres_max_"))  ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...36], [2304, 1920], [2304, 2304]]  # fmt: skip     model_input_names = ["pixel_values", "image_sizes", "batch_num_imag...

[View in documentation](modular_llava_onevision.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...ant to forward image inputs to the model          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...ling,     SizeDict,     get_image_size, ) from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...processing_ut...

[View in documentation](modular_llava_onevision.py_docs.md)

### `modeling_llava_next_video`

Occurrences: 1

Context: ...sorFast from transformers.models.llava_next_video.modeling_llava_next_video import (     LlavaNextVideoCausalLMOutputWithPast...

[View in documentation](modular_llava_onevision.py_docs.md)

### `multi_modal_projector`

Occurrences: 2

Context: ...mage_feature[:, 1:]         image_features = self.multi_modal_projector(selected_image_feature)         image_features = ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `need_patching`

Occurrences: 5

Context: ...# only single image patching is supported         need_patching = [n == 1 for n in batch_num_images for _ in rang...

[View in documentation](modular_llava_onevision.py_docs.md)

### `new_image_features`

Occurrences: 3

Context: ... each image in image_features         """         new_image_features = []         feature_lens = []         for image_...

[View in documentation](modular_llava_onevision.py_docs.md)

### `num_channels`

Occurrences: 6

Context: ...ight == width:             return images          num_channels = images.shape[1] if len(images.shape) == 4 else ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...lues (`torch.FloatTensor]` of shape `(batch_size, num_frames, channels, height, width)`)                The te...

[View in documentation](modular_llava_onevision.py_docs.md)

### `num_images`

Occurrences: 3

Context: ...   image_features (`list[torch.Tensor]` of length num_images, each of shape `(num_patches, image_length, embed...

[View in documentation](modular_llava_onevision.py_docs.md)

### `num_patch`

Occurrences: 2

Context: ...width)             _pixel_values_list = [pix_val[:num_patch] for pix_val, num_patch in zip(pixel_values, imag...

[View in documentation](modular_llava_onevision.py_docs.md)

### `num_patch_height`

Occurrences: 2

Context: ...consistent with the image size.")                 num_patch_height, num_patch_width = get_anyres_image_grid_shape(  ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `num_patch_width`

Occurrences: 2

Context: ...e image size.")                 num_patch_height, num_patch_width = get_anyres_image_grid_shape(                   ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `num_patches`

Occurrences: 5

Context: ...ch.Tensor]` of length num_images, each of shape `(num_patches, image_length, embed_dim)`)                 List ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `num_videos`

Occurrences: 1

Context: ...ure of all patches             and are of shape `(num_videos, video_length, embed_dim)`).         """         ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `output_attentions`

Occurrences: 14

Context: ...        use_cache: Optional[bool] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_llava_onevision.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ... image_features = self.vision_tower(pixel_values, output_hidden_states=True)         # If we have one vision feature lay...

[View in documentation](modular_llava_onevision.py_docs.md)

### `pack_image_features`

Occurrences: 2

Context: ...onfig)         del self.vision_resampler      def pack_image_features(self, image_features, image_sizes, image_newline=...

[View in documentation](modular_llava_onevision.py_docs.md)

### `pad_to_square`

Occurrences: 3

Context: ...age_processing_llava_fast.LlavaImageProcessorFast.pad_to_square     def pad_to_square(         self,         imag...

[View in documentation](modular_llava_onevision.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...              )             else:                 padded_image = self.pad_to_square(                     images=...

[View in documentation](modular_llava_onevision.py_docs.md)

### `padded_images`

Occurrences: 2

Context: ...y_right = max_dim - height - paste_y_left         padded_images = F.pad(             images, padding=[paste_x_lef...

[View in documentation](modular_llava_onevision.py_docs.md)

### `past_key_values`

Occurrences: 13

Context: ...n_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,         inputs_embeds: O...

[View in documentation](modular_llava_onevision.py_docs.md)

### `paste_x_left`

Occurrences: 3

Context: ...  )          max_dim = max(height, width)         paste_x_left = (max_dim - width) // 2         paste_y_left = (...

[View in documentation](modular_llava_onevision.py_docs.md)

### `paste_x_right`

Occurrences: 2

Context: ...   paste_y_left = (max_dim - height) // 2         paste_x_right = max_dim - width - paste_x_left         paste_y_...

[View in documentation](modular_llava_onevision.py_docs.md)

### `paste_y_left`

Occurrences: 3

Context: ...    paste_x_left = (max_dim - width) // 2         paste_y_left = (max_dim - height) // 2         paste_x_right =...

[View in documentation](modular_llava_onevision.py_docs.md)

### `paste_y_right`

Occurrences: 2

Context: ..._x_right = max_dim - width - paste_x_left         paste_y_right = max_dim - height - paste_y_left         padded_...

[View in documentation](modular_llava_onevision.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...   if crop_size and crop_size.height:             patch_size = crop_size.height         elif size and size.hei...

[View in documentation](modular_llava_onevision.py_docs.md)

### `pix_val`

Occurrences: 2

Context: ... height, width)             _pixel_values_list = [pix_val[:num_patch] for pix_val, num_patch in zip(pixel_v...

[View in documentation](modular_llava_onevision.py_docs.md)

### `pixel_values`

Occurrences: 27

Context: ...04, 2304]]  # fmt: skip     model_input_names = ["pixel_values", "image_sizes", "batch_num_images"]      # Copie...

[View in documentation](modular_llava_onevision.py_docs.md)

### `pixel_values_videos`

Occurrences: 10

Context: ...sizes: Optional[torch.LongTensor] = None,         pixel_values_videos: Optional[torch.FloatTensor] = None,         imag...

[View in documentation](modular_llava_onevision.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modular_llava_onevision.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...s=outputs.video_hidden_states,         )      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modular_llava_onevision.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...return padded_images      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[LlavaO...

[View in documentation](modular_llava_onevision.py_docs.md)

### `processed_image_patches`

Occurrences: 5

Context: ...rouped[shape] = stacked_image_patches             processed_image_patches = reorder_images(processed_image_patches_grouped,...

[View in documentation](modular_llava_onevision.py_docs.md)

### `processed_image_patches_grouped`

Occurrences: 3

Context: ...images by size for batched processing             processed_image_patches_grouped = {}             grouped_image_patches, grouped_i...

[View in documentation](modular_llava_onevision.py_docs.md)

### `processed_images`

Occurrences: 8

Context: ...         **kwargs,     ) -> BatchFeature:         processed_images = []         image_sizes = []          # only sin...

[View in documentation](modular_llava_onevision.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...processing_utils import Unpack from ...utils import (     TensorTy...

[View in documentation](modular_llava_onevision.py_docs.md)

### `raw_image`

Occurrences: 2

Context: ...dataset.org/val2017/000000039769.jpg"         >>> raw_image = Image.open(requests.get(image_file, stream=True...

[View in documentation](modular_llava_onevision.py_docs.md)

### `reorder_images`

Occurrences: 2

Context: ...rt BaseImageProcessorFast, group_images_by_shape, reorder_images from ...image_utils import (     OPENAI_CLIP_MEAN...

[View in documentation](modular_llava_onevision.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> import torch         >>> from transfo...

[View in documentation](modular_llava_onevision.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...lize                 stacked_image_patches = self.rescale_and_normalize(                     stacked_image_patches, do_re...

[View in documentation](modular_llava_onevision.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...size: SizeDict,         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](modular_llava_onevision.py_docs.md)

### `return_dict`

Occurrences: 10

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_llava_onevision.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](modular_llava_onevision.py_docs.md)

### `scaled_shape`

Occurrences: 2

Context: ... height, width = image_features.shape[2:]         scaled_shape = [math.ceil(height / 2), math.ceil(width / 2)]  ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `selected_image_feature`

Occurrences: 5

Context: ...sinstance(vision_feature_layer, int):             selected_image_feature = image_features.hidden_states[vision_feature_lay...

[View in documentation](modular_llava_onevision.py_docs.md)

### `selected_video_feature`

Occurrences: 5

Context: ...sinstance(vision_feature_layer, int):             selected_video_feature = video_features.hidden_states[vision_feature_lay...

[View in documentation](modular_llava_onevision.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...ig.vision_config.patch_size         batch_frames, seq_len, dim = image_features.shape         image_feature...

[View in documentation](modular_llava_onevision.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `shortest_edge`

Occurrences: 3

Context: ...dth)         else:             size_tuple = (size.shortest_edge, size.shortest_edge)          # Determine the pat...

[View in documentation](modular_llava_onevision.py_docs.md)

### `should_patch`

Occurrences: 2

Context: ...n_config.image_size,             )             if should_patch             else 1             for imsize, should...

[View in documentation](modular_llava_onevision.py_docs.md)

### `size_tuple`

Occurrences: 3

Context: ... size and size.height and size.width:             size_tuple = (size.height, size.width)         else:        ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...False)         >>> processor.batch_decode(output, skip_special_tokens=True)[0]         "user\n\nWhat is shown in this i...

[View in documentation](modular_llava_onevision.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_llava_onevision.py_docs.md)

### `special_image_mask`

Occurrences: 2

Context: ...s_embeds.device, inputs_embeds.dtype)             special_image_mask, _ = self.get_placeholder_mask(                 i...

[View in documentation](modular_llava_onevision.py_docs.md)

### `special_video_mask`

Occurrences: 2

Context: ...mbeds.device, inputs_embeds.dtype)             _, special_video_mask = self.get_placeholder_mask(                 inpu...

[View in documentation](modular_llava_onevision.py_docs.md)

### `stacked_image_patches`

Occurrences: 8

Context: ...ble_grouping             )             for shape, stacked_image_patches in grouped_image_patches.items():                ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...batch_num_images": batch_num_images},             tensor_type=return_tensors,         )   class LlavaOnevisionM...

[View in documentation](modular_llava_onevision.py_docs.md)

### `text_config`

Occurrences: 1

Context: ...its=logits, labels=labels, vocab_size=self.config.text_config.vocab_size, **kwargs             )          retur...

[View in documentation](modular_llava_onevision.py_docs.md)

### `torch`

Occurrences: 62

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torchvision.transforms....

[View in documentation](modular_llava_onevision.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torchvision.transforms.v2 import functional as F  from transformers.models....

[View in documentation](modular_llava_onevision.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...vision.transforms.v2 import functional as F  from transformers.models.llava_next.image_processing_llava_next_fas...

[View in documentation](modular_llava_onevision.py_docs.md)

### `transformers.models.llava.image_processing_llava_fast.LlavaImageProcessorFast.pad_to_square`

Occurrences: 1

Context: ...ge_sizes", "batch_num_images"]      # Copied from transformers.models.llava.image_processing_llava_fast.LlavaImageProcessorFast.pad_to_square     def pad_to_square(         self,         imag...

[View in documentation](modular_llava_onevision.py_docs.md)

### `transformers.models.llava_next.image_processing_llava_next_fast`

Occurrences: 1

Context: ...vision.transforms.v2 import functional as F  from transformers.models.llava_next.image_processing_llava_next_fast import LlavaNextImageProcessorFast from transform...

[View in documentation](modular_llava_onevision.py_docs.md)

### `transformers.models.llava_next_video.modeling_llava_next_video`

Occurrences: 1

Context: ...next_fast import LlavaNextImageProcessorFast from transformers.models.llava_next_video.modeling_llava_next_video import (     LlavaNextVideoCausalLMOutputWithPast...

[View in documentation](modular_llava_onevision.py_docs.md)

### `typing`

Occurrences: 1

Context: ... limitations under the License.  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_llava_onevision.py_docs.md)

### `unpad_image`

Occurrences: 2

Context: ...ge_grid_shape,     image_size_to_num_patches,     unpad_image, )  from ...cache_utils import Cache from ...imag...

[View in documentation](modular_llava_onevision.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ...mages: Optional[torch.LongTensor] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modular_llava_onevision.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         vision_feature_layer = (             visi...

[View in documentation](modular_llava_onevision.py_docs.md)

### `video_features`

Occurrences: 22

Context: ...efault"` or `"full"`         Returns:             video_features (list[`torch.Tensor`]): List of video feature ten...

[View in documentation](modular_llava_onevision.py_docs.md)

### `video_hidden_states`

Occurrences: 3

Context: ...f pixel_values is not None else None,             video_hidden_states=video_features if pixel_values_videos is not None...

[View in documentation](modular_llava_onevision.py_docs.md)

### `video_length`

Occurrences: 1

Context: ...atches             and are of shape `(num_videos, video_length, embed_dim)`).         """         batch_size, fr...

[View in documentation](modular_llava_onevision.py_docs.md)

### `vision_aspect_ratio`

Occurrences: 24

Context: ... image_features, image_sizes, image_newline=None, vision_aspect_ratio="anyres_max_9"):         """         Reshape, unp...

[View in documentation](modular_llava_onevision.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ...[1:]                 height = width = self.config.vision_config.image_size // self.config.vision_config.patch_siz...

[View in documentation](modular_llava_onevision.py_docs.md)

### `vision_feature_layer`

Occurrences: 30

Context: ...ensor,         image_sizes: torch.Tensor,         vision_feature_layer: Optional[Union[int, list[int]]] = None,         ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `vision_feature_select_strategy`

Occurrences: 26

Context: ...: Optional[Union[int, list[int]]] = None,         vision_feature_select_strategy: Optional[str] = None,         vision_aspect_rati...

[View in documentation](modular_llava_onevision.py_docs.md)

### `vision_resampler`

Occurrences: 1

Context: ...        super().__init__(config)         del self.vision_resampler      def pack_image_features(self, image_features...

[View in documentation](modular_llava_onevision.py_docs.md)

### `vision_tower`

Occurrences: 2

Context: ... or 5 dimensions")          image_features = self.vision_tower(pixel_values, output_hidden_states=True)         ...

[View in documentation](modular_llava_onevision.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ... should either be in `[0, ...,             config.vocab_size]` or -100 (see `input_ids` docstring). Tokens wit...

[View in documentation](modular_llava_onevision.py_docs.md)

