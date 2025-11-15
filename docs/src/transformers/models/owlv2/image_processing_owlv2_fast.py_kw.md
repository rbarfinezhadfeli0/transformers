# Keywords: image_processing_owlv2_fast.py

**File**: `src/transformers/models/owlv2/image_processing_owlv2_fast.py`
**Keywords extracted**: 99

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import cen...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...cessing_utils_fast import BaseImageProcessorFast, BatchFeature from ...image_transforms import center_to_corners...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...e_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, ChannelDimension, PILImageResampling, SizeDict from ...utils impor...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ...ize: SizeDict,         interpolation: Optional["F.InterpolationMode"],         do_pad: bool,         do_rescale: bool...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `OPENAI_CLIP_MEAN`

Occurrences: 2

Context: ..._shape, reorder_images from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, ChannelDimension, PILImageResam...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `Owlv2ImageProcessorFast`

Occurrences: 2

Context: ...wlv2ObjectDetectionOutput   @auto_docstring class Owlv2ImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `Owlv2ObjectDetectionOutput`

Occurrences: 3

Context: ...if TYPE_CHECKING:     from .modeling_owlv2 import Owlv2ObjectDetectionOutput   @auto_docstring class Owlv2ImageProcessorFast(B...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `SizeDict`

Occurrences: 3

Context: ...I_CLIP_STD, ChannelDimension, PILImageResampling, SizeDict from ...utils import TensorType, auto_docstring f...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ... the License.  import warnings from typing import TYPE_CHECKING, Optional, Union  import torch from torchvision.t...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...PILImageResampling, SizeDict from ...utils import TensorType, auto_docstring from .image_processing_owlv2 impo...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...en(target_sizes) != batch_size:             raise ValueError("Make sure that you pass in as many target sizes ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `_pad_images`

Occurrences: 2

Context: ..."boxes": boxes})          return results      def _pad_images(self, images: "torch.Tensor", constant_value: flo...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...h), antialias=False)          return out      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `_scale_boxes`

Occurrences: 3

Context: ...uto_docstring from .image_processing_owlv2 import _scale_boxes, box_iou   if TYPE_CHECKING:     from .modeling_o...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `anti_aliasing`

Occurrences: 3

Context: ...: "torch.Tensor",         size: SizeDict,         anti_aliasing: bool = True,         anti_aliasing_sigma=None,  ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `anti_aliasing_sigma`

Occurrences: 11

Context: ...Dict,         anti_aliasing: bool = True,         anti_aliasing_sigma=None,         **kwargs,     ) -> "torch.Tensor": ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...mpling, SizeDict from ...utils import TensorType, auto_docstring from .image_processing_owlv2 import _scale_boxes,...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `batch_boxes`

Occurrences: 6

Context: ...ight_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batc...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `batch_class_logits`

Occurrences: 3

Context: ...pe (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_logits, dim=-1)         batch_s...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `batch_labels`

Occurrences: 2

Context: ... torch.sigmoid(batch_class_logits.values)         batch_labels = batch_class_logits.indices          # Convert t...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `batch_logits`

Occurrences: 4

Context: ...ht_x, bottom_right_y) format.         """         batch_logits, batch_boxes = outputs.logits, outputs.pred_boxes...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `batch_scores`

Occurrences: 2

Context: ..._logits = torch.max(batch_logits, dim=-1)         batch_scores = torch.sigmoid(batch_class_logits.values)       ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2)` or list of tuples (`tuple[int, int]`) contai...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `bottom_right_x`

Occurrences: 2

Context: ...ounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:          ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `bottom_right_y`

Occurrences: 2

Context: ... (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format.          Args:             outputs ([`Ow...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `box_iou`

Occurrences: 2

Context: ...from .image_processing_owlv2 import _scale_boxes, box_iou   if TYPE_CHECKING:     from .modeling_owlv2 impo...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `box_scores`

Occurrences: 2

Context: ...s              mask = alphas[idx] > 0             box_scores = alphas[idx][mask]             boxes = target_bo...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `center_to_corners_format`

Occurrences: 3

Context: ...ast, BatchFeature from ...image_transforms import center_to_corners_format, group_images_by_shape, reorder_images from ...im...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `constant_value`

Occurrences: 6

Context: ...    def _pad_images(self, images: "torch.Tensor", constant_value: float = 0.0) -> "torch.Tensor":         """     ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `crop_size`

Occurrences: 1

Context: ...0, "width": 960}     default_to_square = True     crop_size = None     do_resize = True     do_center_crop = ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ..._STD     size = {"height": 960, "width": 960}     default_to_square = True     crop_size = None     do_resize = True ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `disable_grouping`

Occurrences: 12

Context: ...lf,         images: list["torch.Tensor"],         disable_grouping: Optional[bool],         constant_value: float = ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `do_center_crop`

Occurrences: 1

Context: ...rue     crop_size = None     do_resize = True     do_center_crop = None     do_rescale = True     do_normalize = T...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = None     model_input_names = ["pixel_values"]  ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...  do_center_crop = None     do_rescale = True     do_normalize = True     do_convert_rgb = None     model_input_...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `do_pad`

Occurrences: 3

Context: ...["pixel_values"]     rescale_factor = 1 / 255     do_pad = True      def post_process_object_detection(   ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...   do_resize = True     do_center_crop = None     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...default_to_square = True     crop_size = None     do_resize = True     do_center_crop = None     do_rescale =...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `gaussian_blur`

Occurrences: 1

Context: ...ng_sigma).int() + 1                  filtered = F.gaussian_blur(                     image, (kernel_sizes[0], ker...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 5

Context: ...image_transforms import center_to_corners_format, group_images_by_shape, reorder_images from ...image_utils import OPENAI...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `grouped_images`

Occurrences: 8

Context: ...wlv2 pads an image to square.         """         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 8

Context: ...ge to square.         """         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `image_guided_detection`

Occurrences: 2

Context: ... Converts the output of [`Owlv2ForObjectDetection.image_guided_detection`] into the format expected by the COCO         ap...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `image_mean`

Occurrences: 4

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_ST...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import BaseImageProcessorFast, BatchFeature from ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `image_std`

Occurrences: 4

Context: ...ng.BILINEAR     image_mean = OPENAI_CLIP_MEAN     image_std = OPENAI_CLIP_STD     size = {"height": 960, "wid...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...port BaseImageProcessorFast, BatchFeature from ...image_transforms import center_to_corners_format, group_images_by_...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...at, group_images_by_shape, reorder_images from ...image_utils import OPENAI_CLIP_MEAN, OPENAI_CLIP_STD, Channel...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `input`

Occurrences: 1

Context: ...age.shape          # select height and width from input tensor         factors = torch.tensor(input_shape...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `input_data_format`

Occurrences: 1

Context: ... interpolation=interpolation,                     input_data_format=ChannelDimension.FIRST,                 )        ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `input_shape`

Occurrences: 2

Context: ...output_shape = (size.height, size.width)          input_shape = image.shape          # select height and width ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `kernel_sizes`

Occurrences: 3

Context: ...iltered = image             else:                 kernel_sizes = 2 * torch.ceil(3 * anti_aliasing_sigma).int() +...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `max_score`

Occurrences: 3

Context: ...ifferent query, or will not be shown.             max_score = torch.max(query_scores) + 1e-6             quer...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...do_normalize = True     do_convert_rgb = None     model_input_names = ["pixel_values"]     rescale_factor = 1 / 255  ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `nms_threshold`

Occurrences: 4

Context: ...ge_guided_detection(self, outputs, threshold=0.0, nms_threshold=0.3, target_sizes=None):         """         Conv...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `num_classes`

Occurrences: 1

Context: ...# batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch.max(batch_log...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `num_queries`

Occurrences: 1

Context: ...s")          # batch_logits of shape (batch_size, num_queries, num_classes)         batch_class_logits = torch....

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...a = torch.atleast_1d(anti_aliasing_sigma) * torch.ones_like(factors)                 if torch.any(anti_aliasi...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ...               automatically.         """         output_shape = (size.height, size.width)          input_shape ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `pad_bottom`

Occurrences: 2

Context: ...pe[-2:]         size = max(height, width)         pad_bottom = size - height         pad_right = size - width ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `pad_right`

Occurrences: 2

Context: ...width)         pad_bottom = size - height         pad_right = size - width          padding = (0, 0, pad_righ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `padded_image`

Occurrences: 2

Context: ...  padding = (0, 0, pad_right, pad_bottom)         padded_image = F.pad(images, padding, fill=constant_value)    ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...  do_convert_rgb = None     model_input_names = ["pixel_values"]     rescale_factor = 1 / 255     do_pad = True ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `post_process_image_guided_detection`

Occurrences: 1

Context: ..."boxes": boxes})          return results      def post_process_image_guided_detection(self, outputs, threshold=0.0, nms_threshold=0.3, ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...scale_factor = 1 / 255     do_pad = True      def post_process_object_detection(         self,         outputs: "Owlv2ObjectDetec...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `pred_boxes`

Occurrences: 1

Context: ...tch_logits, batch_boxes = outputs.logits, outputs.pred_boxes         batch_size = len(batch_logits)          i...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `processed_images`

Occurrences: 11

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 9

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `query_alphas`

Occurrences: 4

Context: ...core = torch.max(query_scores) + 1e-6             query_alphas = (query_scores - (max_score * 0.1)) / (max_score...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `query_scores`

Occurrences: 6

Context: ...for boxes matching the current query:             query_scores = scores[idx]             if not query_scores.non...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `relative`

Occurrences: 2

Context: ...rners_format(batch_boxes)          # Convert from relative [0, 1] to absolute [0, height] coordinates       ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `reorder_images`

Occurrences: 5

Context: ... center_to_corners_format, group_images_by_shape, reorder_images from ...image_utils import OPENAI_CLIP_MEAN, OPEN...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 2

Context: ... implementation             stacked_images = self.rescale_and_normalize(                 stacked_images, do_rescale, resc...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `rescale_factor`

Occurrences: 4

Context: ...None     model_input_names = ["pixel_values"]     rescale_factor = 1 / 255     do_pad = True      def post_process...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `resize`

Occurrences: 6

Context: ..._index)          return processed_images      def resize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...zed_images_grouped[shape] = resized_stack         resized_images = reorder_images(resized_images_grouped, grouped_...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `resized_images_grouped`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         resized_images_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `resized_stack`

Occurrences: 2

Context: ...tems():             if do_resize:                 resized_stack = self.resize(                     image=stacked_...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `stacked_images`

Occurrences: 14

Context: ... processed_images_grouped = {}         for shape, stacked_images in grouped_images.items():             stacked_im...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `target_boxes`

Occurrences: 10

Context: ...hot object detection.         """         logits, target_boxes = outputs.logits, outputs.target_pred_boxes      ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `target_pred_boxes`

Occurrences: 1

Context: ...   logits, target_boxes = outputs.logits, outputs.target_pred_boxes          if target_sizes is not None and len(logi...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `target_sizes`

Occurrences: 15

Context: ...nOutput",         threshold: float = 0.1,         target_sizes: Optional[Union[TensorType, list[tuple]]] = None,...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...hFeature(data={"pixel_values": processed_images}, tensor_type=return_tensors)   __all__ = ["Owlv2ImageProcessor...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `top_left_x`

Occurrences: 2

Context: ...orObjectDetection`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `top_left_y`

Occurrences: 2

Context: ...ction`] into final bounding boxes in (top_left_x, top_left_y,         bottom_right_x, bottom_right_y) format. ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `torch`

Occurrences: 27

Context: ...ing import TYPE_CHECKING, Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...TYPE_CHECKING, Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...itations under the License.  import warnings from typing import TYPE_CHECKING, Optional, Union  import tor...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...ions and # limitations under the License.  import warnings from typing import TYPE_CHECKING, Optional, Union...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...cores         results = []         alphas = torch.zeros_like(scores)          for idx in range(target_boxes.sh...

[View in documentation](image_processing_owlv2_fast.py_docs.md)

