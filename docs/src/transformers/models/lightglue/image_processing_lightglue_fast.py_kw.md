# Keywords: image_processing_lightglue_fast.py

**File**: `src/transformers/models/lightglue/image_processing_lightglue_fast.py`
**Keywords extracted**: 92

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ...eature from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_transforms import group_images_by_s...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ional as F  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseIm...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `Image`

Occurrences: 7

Context: ...t   if is_vision_available():     from PIL import Image, ImageDraw   def _is_valid_image(image):     retu...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `ImageDraw`

Occurrences: 2

Context: ...is_vision_available():     from PIL import Image, ImageDraw   def _is_valid_image(image):     return is_pil_i...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ..., reorder_images from ...image_utils import (     ImageInput,     ImageType,     PILImageResampling,     SizeD...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `ImageType`

Occurrences: 2

Context: ... from ...image_utils import (     ImageInput,     ImageType,     PILImageResampling,     SizeDict,     get_im...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 1

Context: ..._resize: bool,         interpolation: Optional["F.InterpolationMode"],         do_grayscale: bool,         disable_gr...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `KeypointMatchingOutput`

Occurrences: 2

Context: ...         """         Converts the raw output of [`KeypointMatchingOutput`] into lists of keypoints, scores and descriptors...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `LightGlueImageProcessorFast`

Occurrences: 2

Context: ...e, num_output_channels=3)   @auto_docstring class LightGlueImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `LightGlueImageProcessorKwargs`

Occurrences: 4

Context: ...docstring from .image_processing_lightglue import LightGlueImageProcessorKwargs from .modeling_lightglue import LightGlueKeypoint...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `LightGlueKeypointMatchingOutput`

Occurrences: 2

Context: ...geProcessorKwargs from .modeling_lightglue import LightGlueKeypointMatchingOutput   if is_vision_available():     from PIL import I...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...limitations under the License. from typing import Optional, Union  import torch from torchvision.transforms....

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...Input,     ImageType,     PILImageResampling,     SizeDict,     get_image_type,     is_pil_image,     is_val...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...ocessing_utils import Unpack from ...utils import TensorType, auto_docstring from .image_processing_lightglue ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...to_numpy_array, ) from ...processing_utils import Unpack from ...utils import TensorType, auto_docstring f...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...n image_pair]             return images     raise ValueError(         "Input images must be a one of the follo...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...d_kwargs = LightGlueImageProcessorKwargs      def __init__(self, **kwargs: Unpack[LightGlueImageProcessorKwa...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `_get_color`

Occurrences: 2

Context: ...res"]             ):                 color = self._get_color(matching_score)                 draw.line(       ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `_is_valid_image`

Occurrences: 3

Context: ...ble():     from PIL import Image, ImageDraw   def _is_valid_image(image):     return is_pil_image(image) or (      ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `_prepare_images_structure`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _prepare_images_structure(         self,         images: ImageInput,       ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...      return flatten_pair_images(images)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ls import Unpack from ...utils import TensorType, auto_docstring from .image_processing_lightglue import LightGlue...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ...`, *optional*):                 Tensor of shape `(batch_size, 2, 2)` or list of tuples of tuples (`Tuple[int, ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `convert_to_grayscale`

Occurrences: 2

Context: ...[..., 1, :, :] == image[..., 2, :, :]     )   def convert_to_grayscale(     image: "torch.Tensor", ) -> "torch.Tensor": ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `default_to_square`

Occurrences: 1

Context: ...NEAR     size = {"height": 480, "width": 640}     default_to_square = False     do_resize = True     do_rescale = Tru...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `disable_grouping`

Occurrences: 5

Context: ...lationMode"],         do_grayscale: bool,         disable_grouping: bool,         return_tensors: Union[str, TensorT...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `do_grayscale`

Occurrences: 2

Context: ...olation: Optional["F.InterpolationMode"],         do_grayscale: bool,         disable_grouping: bool,         re...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `do_normalize`

Occurrences: 1

Context: ...o_rescale = True     rescale_factor = 1 / 255     do_normalize = None     valid_kwargs = LightGlueImageProcessor...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...efault_to_square = False     do_resize = True     do_rescale = True     rescale_factor = 1 / 255     do_normal...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ..., "width": 640}     default_to_square = False     do_resize = True     do_rescale = True     rescale_factor =...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `flatten_pair_images`

Occurrences: 2

Context: ...ageType.PIL and len(image.shape) == 3     )   def flatten_pair_images(images):     # Handle the pair validation and fla...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...            plot_image[:height0, :width0] = torch.from_numpy(image_pair[0])             plot_image[:height1, w...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport torch from torchvision.transforms.v2 import functional as F  from ...image_processing_utils import Batch...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `get_image_type`

Occurrences: 2

Context: ...geType,     PILImageResampling,     SizeDict,     get_image_type,     is_pil_image,     is_valid_image,     is_vis...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 3

Context: ...mageProcessorFast from ...image_transforms import group_images_by_shape, reorder_images from ...image_utils import (     ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `grouped_images`

Occurrences: 4

Context: ...         **kwargs,     ) -> BatchFeature:         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 4

Context: ...s,     ) -> BatchFeature:         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `image_pair`

Occurrences: 11

Context: ...n images         elif all(             isinstance(image_pair, list)             and len(image_pair) == 2      ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `image_pair_sizes`

Occurrences: 3

Context: ...   if isinstance(target_sizes, list):             image_pair_sizes = torch.tensor(target_sizes, device=outputs.match...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `image_pairs`

Occurrences: 6

Context: ...)          # Convert back to pairs format         image_pairs = [processed_images[i : i + 2] for i in range(0, ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `image_processing_lightglue`

Occurrences: 2

Context: ... ...utils import TensorType, auto_docstring from .image_processing_lightglue import LightGlueImageProcessorKwargs from .modeli...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import BaseImageProcessorFast from ...image_trans...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ..._utils_fast import BaseImageProcessorFast from ...image_transforms import group_images_by_shape, reorder_images from...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...ort group_images_by_shape, reorder_images from ...image_utils import (     ImageInput,     ImageType,     PILIm...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `is_grayscale`

Occurrences: 2

Context: ...  " - A list of pairs of 3D arrays.",     )   def is_grayscale(     image: "torch.Tensor", ):     """Checks if a...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `is_pil_image`

Occurrences: 2

Context: ...Resampling,     SizeDict,     get_image_type,     is_pil_image,     is_valid_image,     is_vision_available,    ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `is_valid_image`

Occurrences: 2

Context: ...zeDict,     get_image_type,     is_pil_image,     is_valid_image,     is_vision_available,     to_numpy_array, ) f...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...e_type,     is_pil_image,     is_valid_image,     is_vision_available,     to_numpy_array, ) from ...processing_utils i...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `keypoint_matching_output`

Occurrences: 3

Context: ...t_matching(         self,         images,         keypoint_matching_output: list[dict[str, torch.Tensor]],     ) -> list["Im...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `keypoints_pair`

Occurrences: 3

Context: ...to(torch.int32)          results = []         for keypoints_pair, matches, scores in zip(keypoints, outputs.matche...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `logical_and`

Occurrences: 1

Context: ...with low scores             valid_matches = torch.logical_and(scores > threshold, matches > -1)              ma...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `matching_score`

Occurrences: 2

Context: ...ypoint0_x, keypoint0_y, keypoint1_x, keypoint1_y, matching_score in zip(                 keypoints0_x, keypoints0_...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `matching_scores`

Occurrences: 5

Context: ...scores in zip(keypoints, outputs.matches, outputs.matching_scores):             # Filter out matches with low score...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `modeling_lightglue`

Occurrences: 1

Context: ...htglue import LightGlueImageProcessorKwargs from .modeling_lightglue import LightGlueKeypointMatchingOutput   if is_vi...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `modular_lightglue`

Occurrences: 2

Context: ... generated from src/transformers/models/lightglue/modular_lightglue.py. #               Do NOT edit this file manuall...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `num_output_channels`

Occurrences: 1

Context: ...return image     return F.rgb_to_grayscale(image, num_output_channels=3)   @auto_docstring class LightGlueImageProcesso...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `pair_output`

Occurrences: 4

Context: ...2)]          results = []         for image_pair, pair_output in zip(image_pairs, keypoint_matching_output):   ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...stacked_pairs          return BatchFeature(data={"pixel_values": image_pairs})      def post_process_keypoint_ma...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `plot_image`

Occurrences: 4

Context: ...ht1, width1 = image_pair[1].shape[:2]             plot_image = torch.zeros((max(height0, height1), width0 + wi...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `plot_image_pil`

Occurrences: 3

Context: ...:] = torch.from_numpy(image_pair[1])              plot_image_pil = Image.fromarray(plot_image.numpy())            ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `post_process_keypoint_matching`

Occurrences: 1

Context: ...ture(data={"pixel_values": image_pairs})      def post_process_keypoint_matching(         self,         outputs: LightGlueKeypoint...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[LightG...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `processed_images`

Occurrences: 3

Context: ...d_images_grouped[shape] = stacked_images          processed_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `processed_images_grouped`

Occurrences: 6

Context: ...mages, disable_grouping=disable_grouping)         processed_images_grouped = {}          for shape, stacked_images in groupe...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...s_vision_available,     to_numpy_array, ) from ...processing_utils import Unpack from ...utils import TensorType, au...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ......image_transforms import group_images_by_shape, reorder_images from ...image_utils import (     ImageInput,     ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...se     do_resize = True     do_rescale = True     rescale_factor = 1 / 255     do_normalize = None     valid_kwarg...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `resized_images`

Occurrences: 2

Context: ...ed_images_grouped[shape] = stacked_images         resized_images = reorder_images(processed_images_grouped, groupe...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...le: bool,         disable_grouping: bool,         return_tensors: Union[str, TensorType],         **kwargs,     ) ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `rgb_to_grayscale`

Occurrences: 1

Context: ...ayscale(image):         return image     return F.rgb_to_grayscale(image, num_output_channels=3)   @auto_docstring c...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `stacked_images`

Occurrences: 10

Context: ...processed_images_grouped = {}          for shape, stacked_images in grouped_images.items():             if do_resi...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `stacked_pairs`

Occurrences: 3

Context: ...gle tensor to match slow processor format         stacked_pairs = [torch.stack(pair, dim=0) for pair in image_pai...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `target_size`

Occurrences: 2

Context: ...ch dimension of the mask")         if not all(len(target_size) == 2 for target_size in target_sizes):          ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `target_sizes`

Occurrences: 11

Context: ...outputs: LightGlueKeypointMatchingOutput,         target_sizes: Union[TensorType, list[tuple]],         threshol...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `to_numpy_array`

Occurrences: 2

Context: ...     is_valid_image,     is_vision_available,     to_numpy_array, ) from ...processing_utils import Unpack from .....

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `torch`

Occurrences: 24

Context: ...cense. from typing import Optional, Union  import torch from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  import torch from torchvi...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...cale_factor = 1 / 255     do_normalize = None     valid_kwargs = LightGlueImageProcessorKwargs      def __init__...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `valid_matches`

Occurrences: 4

Context: ... # Filter out matches with low scores             valid_matches = torch.logical_and(scores > threshold, matches >...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `validate_and_format_image_pairs`

Occurrences: 2

Context: ..."         from .image_processing_lightglue import validate_and_format_image_pairs          images = validate_and_format_image_pairs...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

### `visualize_keypoint_matching`

Occurrences: 1

Context: ... }             )          return results      def visualize_keypoint_matching(         self,         images,         keypoint_m...

[View in documentation](image_processing_lightglue_fast.py_docs.md)

