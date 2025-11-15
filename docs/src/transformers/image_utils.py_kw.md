# Keywords: image_utils.py

**File**: `src/transformers/image_utils.py`
**Keywords extracted**: 150

---

## Keyword Index

### `AnnotationFormat`

Occurrences: 7

Context: ...hannels_first"     LAST = "channels_last"   class AnnotationFormat(ExplicitEnum):     COCO_DETECTION = "coco_detecti...

[View in documentation](image_utils.py_docs.md)

### `AnnotationType`

Occurrences: 1

Context: ...PANOPTIC = AnnotationFormat.COCO_PANOPTIC.value   AnnotationType = dict[str, Union[int, str, list[dict]]]   def is...

[View in documentation](image_utils.py_docs.md)

### `AnnotionFormat`

Occurrences: 1

Context: ...tion"     COCO_PANOPTIC = "coco_panoptic"   class AnnotionFormat(ExplicitEnum):     COCO_DETECTION = AnnotationFor...

[View in documentation](image_utils.py_docs.md)

### `BytesIO`

Occurrences: 3

Context: ... from dataclasses import dataclass from io import BytesIO from typing import Optional, Union  import httpx ...

[View in documentation](image_utils.py_docs.md)

### `ChannelDimension`

Occurrences: 13

Context: ... list[np.ndarray], list["torch.Tensor"] ]   class ChannelDimension(ExplicitEnum):     FIRST = "channels_first"     L...

[View in documentation](image_utils.py_docs.md)

### `ExplicitEnum`

Occurrences: 5

Context: ...ttpx import numpy as np  from .utils import (     ExplicitEnum,     is_numpy_array,     is_torch_available,     ...

[View in documentation](image_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](image_utils.py_docs.md)

### `ImageFeatureExtractionMixin`

Occurrences: 1

Context: ... be specified if `do_resize` is `True`.")   class ImageFeatureExtractionMixin:     """     Mixin that contain utilities for pre...

[View in documentation](image_utils.py_docs.md)

### `ImageInput`

Occurrences: 13

Context: ...t torch   logger = logging.get_logger(__name__)   ImageInput = Union[     "PIL.Image.Image", np.ndarray, "torc...

[View in documentation](image_utils.py_docs.md)

### `ImageOps`

Occurrences: 2

Context: ..._available():     import PIL.Image     import PIL.ImageOps      PILImageResampling = PIL.Image.Resampling   ...

[View in documentation](image_utils.py_docs.md)

### `ImageProcessor`

Occurrences: 1

Context: ...hecks validity of typically used arguments in an `ImageProcessor` `preprocess` method.     Raises `ValueError` if ...

[View in documentation](image_utils.py_docs.md)

### `ImageType`

Occurrences: 4

Context: ...le() and isinstance(img, PIL.Image.Image)   class ImageType(ExplicitEnum):     PIL = "pillow"     TORCH = "to...

[View in documentation](image_utils.py_docs.md)

### `InterpolationMode`

Occurrences: 8

Context: ...ble():         from torchvision.transforms import InterpolationMode          pil_torch_interpolation_mapping = {     ...

[View in documentation](image_utils.py_docs.md)

### `Iterable`

Occurrences: 3

Context: ...port base64 import os from collections.abc import Iterable from dataclasses import dataclass from io import ...

[View in documentation](image_utils.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...          return getattr(self, key)         raise KeyError(f"Key {key} not found in SizeDict.") ...

[View in documentation](image_utils.py_docs.md)

### `NumPy`

Occurrences: 4

Context: ...nsor`):                 The image to convert to a NumPy array.             rescale (`bool`, *optional*): ...

[View in documentation](image_utils.py_docs.md)

### `Optional`

Occurrences: 25

Context: ...taclass from io import BytesIO from typing import Optional, Union  import httpx import numpy as np  from .ut...

[View in documentation](image_utils.py_docs.md)

### `PIL.Image`

Occurrences: 46

Context: ...LIP_STD, )   if is_vision_available():     import PIL.Image     import PIL.ImageOps      PILImageResampling =...

[View in documentation](image_utils.py_docs.md)

### `PIL.ImageOps`

Occurrences: 2

Context: ...sion_available():     import PIL.Image     import PIL.ImageOps      PILImageResampling = PIL.Image.Resampling   ...

[View in documentation](image_utils.py_docs.md)

### `SizeDict`

Occurrences: 2

Context: ...nused_key_str}.")   @dataclass(frozen=True) class SizeDict:     """     Hashable dictionary to store image s...

[View in documentation](image_utils.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...isinstance(image, PIL.Image.Image):         raise TypeError(             "Incorrect format used for image. Sh...

[View in documentation](image_utils.py_docs.md)

### `ValueError`

Occurrences: 23

Context: ...(image):         return ImageType.NUMPY     raise ValueError(f"Unrecognized image type {type(image)}")   def i...

[View in documentation](image_utils.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...None     max_width: Optional[int] = None      def __getitem__(self, key):         if hasattr(self, key):       ...

[View in documentation](image_utils.py_docs.md)

### `_ensure_format_supported`

Occurrences: 11

Context: ...es for preparing image features.     """      def _ensure_format_supported(self, image):         if not isinstance(image, (P...

[View in documentation](image_utils.py_docs.md)

### `annotation_format`

Occurrences: 4

Context: ...llcolor         )   def validate_annotations(     annotation_format: AnnotationFormat,     supported_annotation_forma...

[View in documentation](image_utils.py_docs.md)

### `base64`

Occurrences: 5

Context: ...ions and # limitations under the License.  import base64 import os from collections.abc import Iterable fr...

[View in documentation](image_utils.py_docs.md)

### `bottom_pad`

Occurrences: 2

Context: ...d = (new_shape[-2] - image_shape[0]) // 2         bottom_pad = top_pad + image_shape[0]         left_pad = (ne...

[View in documentation](image_utils.py_docs.md)

### `captured_kwargs`

Occurrences: 2

Context: ... validate_kwargs(valid_processor_keys: list[str], captured_kwargs: list[str]):     unused_keys = set(captured_kwarg...

[View in documentation](image_utils.py_docs.md)

### `center_crop`

Occurrences: 1

Context: ...rn image.resize(size, resample=resample)      def center_crop(self, image, size):         """         Crops `im...

[View in documentation](image_utils.py_docs.md)

### `channel_dim`

Occurrences: 7

Context: ...format}")   def get_image_size(image: np.ndarray, channel_dim: Optional[ChannelDimension] = None) -> tuple[int,...

[View in documentation](image_utils.py_docs.md)

### `channel_first`

Occurrences: 5

Context: ...    def to_numpy_array(self, image, rescale=None, channel_first=True):         """         Converts `image` to a ...

[View in documentation](image_utils.py_docs.md)

### `channels_first`

Occurrences: 1

Context: ...lass ChannelDimension(ExplicitEnum):     FIRST = "channels_first"     LAST = "channels_last"   class AnnotationFor...

[View in documentation](image_utils.py_docs.md)

### `channels_last`

Occurrences: 1

Context: ...itEnum):     FIRST = "channels_first"     LAST = "channels_last"   class AnnotationFormat(ExplicitEnum):     COCO...

[View in documentation](image_utils.py_docs.md)

### `coco_detection`

Occurrences: 1

Context: ...tationFormat(ExplicitEnum):     COCO_DETECTION = "coco_detection"     COCO_PANOPTIC = "coco_panoptic"   class Anno...

[View in documentation](image_utils.py_docs.md)

### `coco_panoptic`

Occurrences: 1

Context: ...DETECTION = "coco_detection"     COCO_PANOPTIC = "coco_panoptic"   class AnnotionFormat(ExplicitEnum):     COCO_D...

[View in documentation](image_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... under the License.  import base64 import os from collections.abc import Iterable from dataclasses import dataclass...

[View in documentation](image_utils.py_docs.md)

### `concatenate_list`

Occurrences: 1

Context: ...(is_valid_image(image) for image in images)   def concatenate_list(input_list):     if isinstance(input_list[0], lis...

[View in documentation](image_utils.py_docs.md)

### `convert_rgb`

Occurrences: 1

Context: ...ge.fromarray(image)         return image      def convert_rgb(self, image):         """         Converts `PIL.I...

[View in documentation](image_utils.py_docs.md)

### `crop_size`

Occurrences: 3

Context: ...e,     do_center_crop: Optional[bool] = None,     crop_size: Optional[dict[str, int]] = None,     do_resize: ...

[View in documentation](image_utils.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Iterable from dataclasses import dataclass from io import BytesIO from typing import Optiona...

[View in documentation](image_utils.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...port os from collections.abc import Iterable from dataclasses import dataclass from io import BytesIO from typi...

[View in documentation](image_utils.py_docs.md)

### `default_to_square`

Occurrences: 6

Context: ...     def resize(self, image, size, resample=None, default_to_square=True, max_size=None):         """         Resizes...

[View in documentation](image_utils.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ... Optional[Union[dict[str, int], int]] = None,     do_center_crop: Optional[bool] = None,     crop_size: Optional[d...

[View in documentation](image_utils.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...,     rescale_factor: Optional[float] = None,     do_normalize: Optional[bool] = None,     image_mean: Optional[...

[View in documentation](image_utils.py_docs.md)

### `do_pad`

Occurrences: 4

Context: ...: Optional[Union[float, list[float]]] = None,     do_pad: Optional[bool] = None,     pad_size: Optional[Un...

[View in documentation](image_utils.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...timeout)   def validate_preprocess_arguments(     do_rescale: Optional[bool] = None,     rescale_factor: Optio...

[View in documentation](image_utils.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...  crop_size: Optional[dict[str, int]] = None,     do_resize: Optional[bool] = None,     size: Optional[dict[s...

[View in documentation](image_utils.py_docs.md)

### `exif_transpose`

Occurrences: 1

Context: ... a PIL image."         )     image = PIL.ImageOps.exif_transpose(image)     image = image.convert("RGB")     retur...

[View in documentation](image_utils.py_docs.md)

### `expand_dims`

Occurrences: 3

Context: ...transpose(2, 0, 1)          return image      def expand_dims(self, image):         """         Expands 2-dimen...

[View in documentation](image_utils.py_docs.md)

### `expected_ndims`

Occurrences: 18

Context: ...max(image) <= 1   def make_list_of_images(images, expected_ndims: int = 3) -> list[ImageInput]:     """     Ensure...

[View in documentation](image_utils.py_docs.md)

### `file_name`

Occurrences: 2

Context: ...   and "segments_info" in annotation         and "file_name" in annotation         and isinstance(annotation[...

[View in documentation](image_utils.py_docs.md)

### `first_dim`

Occurrences: 5

Context: ...lse num_channels      if image.ndim == 3:         first_dim, last_dim = 0, 2     elif image.ndim == 4:       ...

[View in documentation](image_utils.py_docs.md)

### `flip_channel_order`

Occurrences: 1

Context: ...ght)         ]          return new_image      def flip_channel_order(self, image):         """         Flips the chann...

[View in documentation](image_utils.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: ...ge.open(BytesIO(httpx.get(image, timeout=timeout, follow_redirects=True).content))         elif os.path.isfile(image...

[View in documentation](image_utils.py_docs.md)

### `from`

Occurrences: 11

Context: ...tions under the License.  import base64 import os from collections.abc import Iterable from dataclasses ...

[View in documentation](image_utils.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...an, np.ndarray):                     mean = torch.from_numpy(mean)                 else:                     m...

[View in documentation](image_utils.py_docs.md)

### `get_channel_dimension_axis`

Occurrences: 1

Context: ..."Unable to infer channel dimension format")   def get_channel_dimension_axis(     image: np.ndarray, input_data_format: Option...

[View in documentation](image_utils.py_docs.md)

### `get_image_size`

Occurrences: 1

Context: ...upported data format: {input_data_format}")   def get_image_size(image: np.ndarray, channel_dim: Optional[ChannelD...

[View in documentation](image_utils.py_docs.md)

### `get_image_size_for_max_height_width`

Occurrences: 1

Context: ...(f"Unsupported data format: {channel_dim}")   def get_image_size_for_max_height_width(     image_size: tuple[int, int],     max_height:...

[View in documentation](image_utils.py_docs.md)

### `get_image_type`

Occurrences: 1

Context: ...ow"     TORCH = "torch"     NUMPY = "numpy"   def get_image_type(image):     if is_pil_image(image):         retur...

[View in documentation](image_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   ImageInput = Union[     "PIL.Image.Im...

[View in documentation](image_utils.py_docs.md)

### `height_scale`

Occurrences: 2

Context: ...width.     """     height, width = image_size     height_scale = max_height / height     width_scale = max_width...

[View in documentation](image_utils.py_docs.md)

### `http_huggingface_co`

Occurrences: 1

Context: ...impossible to use a local file             # like http_huggingface_co.png             image = PIL.Image.open(BytesIO(ht...

[View in documentation](image_utils.py_docs.md)

### `httpx`

Occurrences: 2

Context: ...ytesIO from typing import Optional, Union  import httpx import numpy as np  from .utils import (     Expl...

[View in documentation](image_utils.py_docs.md)

### `image_group`

Occurrences: 2

Context: ...[[load_image(image, timeout=timeout) for image in image_group] for image_group in images]         else:        ...

[View in documentation](image_utils.py_docs.md)

### `image_height`

Occurrences: 1

Context: ... width. Keep aspect ratio.     Important, even if image_height < max_height and image_width < max_width, the ima...

[View in documentation](image_utils.py_docs.md)

### `image_id`

Occurrences: 4

Context: ...        isinstance(annotation, dict)         and "image_id" in annotation         and "annotations" in annot...

[View in documentation](image_utils.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...one,     do_normalize: Optional[bool] = None,     image_mean: Optional[Union[float, list[float]]] = None,     ...

[View in documentation](image_utils.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...://huggingface.co/docs/transformers/main/internal/image_processing_utils#transformers.image_transforms.rescale.input_data_...

[View in documentation](image_utils.py_docs.md)

### `image_shape`

Occurrences: 14

Context: ...      image = self.expand_dims(image)             image_shape = image.shape[1:] if image.shape[0] in [1, 3] els...

[View in documentation](image_utils.py_docs.md)

### `image_size`

Occurrences: 3

Context: ...")   def get_image_size_for_max_height_width(     image_size: tuple[int, int],     max_height: int,     max_wi...

[View in documentation](image_utils.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...: Optional[Union[float, list[float]]] = None,     image_std: Optional[Union[float, list[float]]] = None,     ...

[View in documentation](image_utils.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...main/internal/image_processing_utils#transformers.image_transforms.rescale.input_data_format) parameter to assign th...

[View in documentation](image_utils.py_docs.md)

### `image_width`

Occurrences: 1

Context: ... Important, even if image_height < max_height and image_width < max_width, the image will be resized     to at ...

[View in documentation](image_utils.py_docs.md)

### `images_i`

Occurrences: 10

Context: ...images, (list, tuple))         and all(isinstance(images_i, (list, tuple)) for images_i in images)         a...

[View in documentation](image_utils.py_docs.md)

### `img_list`

Occurrences: 4

Context: ...mages_i in images)     ):         return [img for img_list in images for img in img_list]      if isinstance...

[View in documentation](image_utils.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 3

Context: ...turn np.array(img)     return to_numpy(img)   def infer_channel_dimension_format(     image: np.ndarray, num_channels: Optional[Un...

[View in documentation](image_utils.py_docs.md)

### `input_data_format`

Occurrences: 9

Context: ...suming channels are the first dimension. Use the [input_data_format](https://huggingface.co/docs/transformers/main/in...

[View in documentation](image_utils.py_docs.md)

### `input_list`

Occurrences: 7

Context: ...mage) for image in images)   def concatenate_list(input_list):     if isinstance(input_list[0], list):        ...

[View in documentation](image_utils.py_docs.md)

### `input_size`

Occurrences: 2

Context: ..._height or max_width.      For example:         - input_size: (100, 200), max_height: 50, max_width: 50 -> out...

[View in documentation](image_utils.py_docs.md)

### `is_batched`

Occurrences: 2

Context: ...imgs):         return False     return True   def is_batched(img):     if isinstance(img, (list, tuple)):     ...

[View in documentation](image_utils.py_docs.md)

### `is_numpy_array`

Occurrences: 3

Context: ...as np  from .utils import (     ExplicitEnum,     is_numpy_array,     is_torch_available,     is_torch_tensor,    ...

[View in documentation](image_utils.py_docs.md)

### `is_pil_image`

Occurrences: 8

Context: ...pe = dict[str, Union[int, str, list[dict]]]   def is_pil_image(img):     return is_vision_available() and isinst...

[View in documentation](image_utils.py_docs.md)

### `is_scaled_image`

Occurrences: 1

Context: ...urn is_valid_image(img[0])     return False   def is_scaled_image(image: np.ndarray) -> bool:     """     Checks to...

[View in documentation](image_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...mport (     ExplicitEnum,     is_numpy_array,     is_torch_available,     is_torch_tensor,     is_torchvision_availabl...

[View in documentation](image_utils.py_docs.md)

### `is_torch_tensor`

Occurrences: 12

Context: ...,     is_numpy_array,     is_torch_available,     is_torch_tensor,     is_torchvision_available,     is_vision_avai...

[View in documentation](image_utils.py_docs.md)

### `is_torchvision_available`

Occurrences: 2

Context: ...     is_torch_available,     is_torch_tensor,     is_torchvision_available,     is_vision_available,     logging,     requir...

[View in documentation](image_utils.py_docs.md)

### `is_valid_annotation_coco_detection`

Occurrences: 2

Context: ...min_scale)     return new_height, new_width   def is_valid_annotation_coco_detection(annotation: dict[str, Union[list, tuple]]) -> boo...

[View in documentation](image_utils.py_docs.md)

### `is_valid_annotation_coco_panoptic`

Occurrences: 2

Context: ...    ):         return True     return False   def is_valid_annotation_coco_panoptic(annotation: dict[str, Union[list, tuple]]) -> boo...

[View in documentation](image_utils.py_docs.md)

### `is_valid_image`

Occurrences: 8

Context: ...r(f"Unrecognized image type {type(image)}")   def is_valid_image(img):     return is_pil_image(img) or is_numpy_ar...

[View in documentation](image_utils.py_docs.md)

### `is_valid_list_of_images`

Occurrences: 5

Context: ...is_numpy_array(img) or is_torch_tensor(img)   def is_valid_list_of_images(images: list):     return images and all(is_valid...

[View in documentation](image_utils.py_docs.md)

### `is_vision_available`

Occurrences: 4

Context: ...s_torch_tensor,     is_torchvision_available,     is_vision_available,     logging,     requires_backends,     to_numpy...

[View in documentation](image_utils.py_docs.md)

### `last_dim`

Occurrences: 5

Context: ...nnels      if image.ndim == 3:         first_dim, last_dim = 0, 2     elif image.ndim == 4:         first_di...

[View in documentation](image_utils.py_docs.md)

### `left_pad`

Occurrences: 5

Context: ...    bottom_pad = top_pad + image_shape[0]         left_pad = (new_shape[-1] - image_shape[1]) // 2         r...

[View in documentation](image_utils.py_docs.md)

### `load_image`

Occurrences: 5

Context: ..._coco_panoptic(ann) for ann in annotations)   def load_image(image: Union[str, "PIL.Image.Image"], timeout: Op...

[View in documentation](image_utils.py_docs.md)

### `load_images`

Occurrences: 1

Context: ...age = image.convert("RGB")     return image   def load_images(     images: Union[list, tuple, str, "PIL.Image.I...

[View in documentation](image_utils.py_docs.md)

### `longest_edge`

Occurrences: 1

Context: ...l[int] = None     width: Optional[int] = None     longest_edge: Optional[int] = None     shortest_edge: Optional...

[View in documentation](image_utils.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 1

Context: ...orch.Tensor, but got {type(images)}."     )   def make_flat_list_of_images(     images: Union[list[ImageInput], ImageInput],...

[View in documentation](image_utils.py_docs.md)

### `make_list_of_images`

Occurrences: 1

Context: ...n np.min(image) >= 0 and np.max(image) <= 1   def make_list_of_images(images, expected_ndims: int = 3) -> list[ImageInp...

[View in documentation](image_utils.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 1

Context: ... make a flat list of images from {images}")   def make_nested_list_of_images(     images: Union[list[ImageInput], ImageInput],...

[View in documentation](image_utils.py_docs.md)

### `max_height`

Occurrences: 8

Context: ...eight_width(     image_size: tuple[int, int],     max_height: int,     max_width: int, ) -> tuple[int, int]:  ...

[View in documentation](image_utils.py_docs.md)

### `max_size`

Occurrences: 12

Context: ...age, size, resample=None, default_to_square=True, max_size=None):         """         Resizes `image`. Enfor...

[View in documentation](image_utils.py_docs.md)

### `max_width`

Occurrences: 8

Context: ...e_size: tuple[int, int],     max_height: int,     max_width: int, ) -> tuple[int, int]:     """     Computes ...

[View in documentation](image_utils.py_docs.md)

### `min_scale`

Occurrences: 3

Context: ... / height     width_scale = max_width / width     min_scale = min(height_scale, width_scale)     new_height =...

[View in documentation](image_utils.py_docs.md)

### `n_channels`

Occurrences: 6

Context: ...mage` or `np.ndarray` or `torch.Tensor` of shape (n_channels, height, width) or (height, width, n_channels)): ...

[View in documentation](image_utils.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...   min_scale = min(height_scale, width_scale)     new_height = int(height * min_scale)     new_width = int(wid...

[View in documentation](image_utils.py_docs.md)

### `new_image`

Occurrences: 9

Context: ...ich crop the image.          Returns:             new_image: A center cropped `PIL.Image.Image` or `np.ndarra...

[View in documentation](image_utils.py_docs.md)

### `new_long`

Occurrences: 6

Context: ...         return image                  new_short, new_long = requested_new_short, int(requested_new_short * ...

[View in documentation](image_utils.py_docs.md)

### `new_shape`

Occurrences: 5

Context: ... pad if the image is too small. Oh joy...         new_shape = image.shape[:-2] + (max(size[0], image_shape[0]...

[View in documentation](image_utils.py_docs.md)

### `new_short`

Occurrences: 5

Context: ...                    return image                  new_short, new_long = requested_new_short, int(requested_ne...

[View in documentation](image_utils.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...ale)     new_height = int(height * min_scale)     new_width = int(width * min_scale)     return new_height, n...

[View in documentation](image_utils.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...orch_tensor(image):             new_image = image.new_zeros(new_shape)          top_pad = (new_shape[-2] - im...

[View in documentation](image_utils.py_docs.md)

### `normalize`

Occurrences: 2

Context: ...dims(image, axis=0)         return image      def normalize(self, image, mean, std, rescale=False):         "...

[View in documentation](image_utils.py_docs.md)

### `num_channels`

Occurrences: 13

Context: ..._channel_dimension_format(     image: np.ndarray, num_channels: Optional[Union[int, tuple[int, ...]]] = None ) -...

[View in documentation](image_utils.py_docs.md)

### `numpy`

Occurrences: 8

Context: ...yping import Optional, Union  import httpx import numpy as np  from .utils import (     ExplicitEnum,    ...

[View in documentation](image_utils.py_docs.md)

### `output_size`

Occurrences: 2

Context: ...ize: (100, 200), max_height: 50, max_width: 50 -> output_size: (25, 50)         - input_size: (100, 200), max_h...

[View in documentation](image_utils.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...]] = None,     do_pad: Optional[bool] = None,     pad_size: Optional[Union[dict[str, int], int]] = None,    ...

[View in documentation](image_utils.py_docs.md)

### `pil_torch_interpolation_mapping`

Occurrences: 2

Context: ...sion.transforms import InterpolationMode          pil_torch_interpolation_mapping = {             PILImageResampling.NEAREST: Inter...

[View in documentation](image_utils.py_docs.md)

### `requested_new_short`

Occurrences: 5

Context: ...th <= height else (height, width)                 requested_new_short = size if isinstance(size, int) else size[0]     ...

[View in documentation](image_utils.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ilable,     is_vision_available,     logging,     requires_backends,     to_numpy, ) from .utils.constants import (  ...

[View in documentation](image_utils.py_docs.md)

### `rescale`

Occurrences: 22

Context: ...ge_processing_utils#transformers.image_transforms.rescale.input_data_format) parameter to assign the channe...

[View in documentation](image_utils.py_docs.md)

### `rescale_factor`

Occurrences: 3

Context: ...ments(     do_rescale: Optional[bool] = None,     rescale_factor: Optional[float] = None,     do_normalize: Option...

[View in documentation](image_utils.py_docs.md)

### `resize`

Occurrences: 5

Context: ...ize (`tuple[int, int]`):             The image to resize.         max_height (`int`):             The maxi...

[View in documentation](image_utils.py_docs.md)

### `right_pad`

Occurrences: 2

Context: ...d = (new_shape[-1] - image_shape[1]) // 2         right_pad = left_pad + image_shape[1]         new_image[......

[View in documentation](image_utils.py_docs.md)

### `rotate`

Occurrences: 3

Context: ...image)          return image[::-1, :, :]      def rotate(self, image, angle, resample=None, expand=0, cent...

[View in documentation](image_utils.py_docs.md)

### `segments_info`

Occurrences: 5

Context: ...        and "image_id" in annotation         and "segments_info" in annotation         and "file_name" in annotat...

[View in documentation](image_utils.py_docs.md)

### `shortest_edge`

Occurrences: 1

Context: ...= None     longest_edge: Optional[int] = None     shortest_edge: Optional[int] = None     max_height: Optional[in...

[View in documentation](image_utils.py_docs.md)

### `size_divisibility`

Occurrences: 1

Context: ...d` sometimes needs `size_divisor`,     sometimes `size_divisibility`, and sometimes `size`. New models and processors...

[View in documentation](image_utils.py_docs.md)

### `size_divisor`

Occurrences: 3

Context: ...ies are model-specific. `do_pad` sometimes needs `size_divisor`,     sometimes `size_divisibility`, and sometime...

[View in documentation](image_utils.py_docs.md)

### `supported_annotation_formats`

Occurrences: 3

Context: ...ons(     annotation_format: AnnotationFormat,     supported_annotation_formats: tuple[AnnotationFormat, ...],     annotations: l...

[View in documentation](image_utils.py_docs.md)

### `to_numpy`

Occurrences: 2

Context: ...vailable,     logging,     requires_backends,     to_numpy, ) from .utils.constants import (  # noqa: F401  ...

[View in documentation](image_utils.py_docs.md)

### `to_numpy_array`

Occurrences: 4

Context: ...f images, or a list of batches of images.")   def to_numpy_array(img) -> np.ndarray:     if not is_valid_image(img...

[View in documentation](image_utils.py_docs.md)

### `to_pil_image`

Occurrences: 3

Context: ...     "`torch.Tensor` are."             )      def to_pil_image(self, image, rescale=None):         """         C...

[View in documentation](image_utils.py_docs.md)

### `top_pad`

Occurrences: 5

Context: ...  new_image = image.new_zeros(new_shape)          top_pad = (new_shape[-2] - image_shape[0]) // 2         b...

[View in documentation](image_utils.py_docs.md)

### `torch`

Occurrences: 29

Context: ...apping = {}   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   ImageIn...

[View in documentation](image_utils.py_docs.md)

### `torchvision.transforms`

Occurrences: 3

Context: ...      if is_torchvision_available():         from torchvision.transforms import InterpolationMode          pil_torch_inter...

[View in documentation](image_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sses import dataclass from io import BytesIO from typing import Optional, Union  import httpx import numpy...

[View in documentation](image_utils.py_docs.md)

### `unused_key_str`

Occurrences: 2

Context: ...alid_processor_keys))     if unused_keys:         unused_key_str = ", ".join(unused_keys)         # TODO raise a w...

[View in documentation](image_utils.py_docs.md)

### `unused_keys`

Occurrences: 3

Context: ...keys: list[str], captured_kwargs: list[str]):     unused_keys = set(captured_kwargs).difference(set(valid_proce...

[View in documentation](image_utils.py_docs.md)

### `valid_coco_detection_annotations`

Occurrences: 2

Context: ...    ):         return True     return False   def valid_coco_detection_annotations(annotations: Iterable[dict[str, Union[list, tuple...

[View in documentation](image_utils.py_docs.md)

### `valid_coco_panoptic_annotations`

Occurrences: 2

Context: ...coco_detection(ann) for ann in annotations)   def valid_coco_panoptic_annotations(annotations: Iterable[dict[str, Union[list, tuple...

[View in documentation](image_utils.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...        return torch.cat(input_list, dim=0)   def valid_images(imgs):     # If we have an list of images, make s...

[View in documentation](image_utils.py_docs.md)

### `valid_processor_keys`

Occurrences: 2

Context: ...COCO format."             )   def validate_kwargs(valid_processor_keys: list[str], captured_kwargs: list[str]):     unus...

[View in documentation](image_utils.py_docs.md)

### `validate_annotations`

Occurrences: 1

Context: ...te=translate, fillcolor=fillcolor         )   def validate_annotations(     annotation_format: AnnotationFormat,     sup...

[View in documentation](image_utils.py_docs.md)

### `validate_kwargs`

Occurrences: 1

Context: ...otations in the COCO format."             )   def validate_kwargs(valid_processor_keys: list[str], captured_kwargs:...

[View in documentation](image_utils.py_docs.md)

### `validate_preprocess_arguments`

Occurrences: 1

Context: ... return load_image(images, timeout=timeout)   def validate_preprocess_arguments(     do_rescale: Optional[bool] = None,     resca...

[View in documentation](image_utils.py_docs.md)

### `width_scale`

Occurrences: 2

Context: ...e_size     height_scale = max_height / height     width_scale = max_width / width     min_scale = min(height_sc...

[View in documentation](image_utils.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...ce(image, np.ndarray):             new_image = np.zeros_like(image, shape=new_shape)         elif is_torch_ten...

[View in documentation](image_utils.py_docs.md)

