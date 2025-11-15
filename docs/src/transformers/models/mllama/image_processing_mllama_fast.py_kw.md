# Keywords: image_processing_mllama_fast.py

**File**: `src/transformers/models/mllama/image_processing_mllama_fast.py`
**Keywords extracted**: 102

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFeature,     ImageInput,     SizeDict, ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...ils_fast import (     BaseImageProcessorFast,     BatchFeature,     ImageInput,     SizeDict,     TensorType,   ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `Image`

Occurrences: 12

Context: ...ort Optional, Union  import torch from PIL import Image from torchvision.transforms.v2 import functional ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `ImageInput`

Occurrences: 10

Context: ...    BaseImageProcessorFast,     BatchFeature,     ImageInput,     SizeDict,     TensorType,     Unpack,     gr...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ...  max_image_tiles: int,         interpolation: "F.InterpolationMode" = None,         antialias: bool = True,     ) ->...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `MllamaImageProcessor`

Occurrences: 3

Context: ...es):     if not do_pad:         raise ValueError("MllamaImageProcessor doesn't support `do_pad=False` mode.")     if not...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `MllamaImageProcessorFast`

Occurrences: 2

Context: ...   return alpha_composite   @auto_docstring class MllamaImageProcessorFast(BaseImageProcessorFast):     resample = PILImageR...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `MllamaImageProcessorKwargs`

Occurrences: 4

Context: ...string from .image_processing_mllama import (     MllamaImageProcessorKwargs,     get_all_supported_aspect_ratios,     get_ima...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `Optional`

Occurrences: 7

Context: ...limitations under the License. from typing import Optional, Union  import torch from PIL import Image from t...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `SizeDict`

Occurrences: 4

Context: ...cessorFast,     BatchFeature,     ImageInput,     SizeDict,     TensorType,     Unpack,     group_images_by_...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...  BatchFeature,     ImageInput,     SizeDict,     TensorType,     Unpack,     group_images_by_shape,     reord...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...f not (size.height and size.width):         raise ValueError(f"Argument `size` must be a dictionary with keys ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...alid_kwargs = MllamaImageProcessorKwargs      def __init__(self, **kwargs: Unpack[MllamaImageProcessorKwargs...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `_prepare_images_structure`

Occurrences: 1

Context: ...urn super().preprocess(images, **kwargs)      def _prepare_images_structure(self, images: ImageInput, expected_ndims: int = 3...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...age, (num_tiles_height, num_tiles_width)      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `_validate_mllama_preprocess_arguments`

Occurrences: 1

Context: ...ave the same height and width, got {size}")   def _validate_mllama_preprocess_arguments(do_resize, size, do_pad, max_image_tiles):     if...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `_validate_size`

Occurrences: 2

Context: ..._to_canvas,     get_optimal_tiled_canvas, )   def _validate_size(size: SizeDict) -> None:     if not (size.height ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `all_num_tiles`

Occurrences: 4

Context: ...channels, tile_height, tile_width).             - all_num_tiles (`List[List[int]]`):                 A list of li...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `alpha_composite`

Occurrences: 6

Context: ...ground     # for transparent images. The call to `alpha_composite` handles this case     if image.mode == "RGB":   ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `aspect_ratio`

Occurrences: 9

Context: ...ch.Tensor",         size: dict[str, int],         aspect_ratio: tuple[int, int],     ) -> "torch.Tensor":       ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `aspect_ratio_grouped`

Occurrences: 3

Context: ...      )         split_images_grouped = {}         aspect_ratio_grouped = {}         for shape, stacked_images in grouped...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `aspect_ratio_ids`

Occurrences: 3

Context: ...and_tiles(split_images, max_image_tiles)          aspect_ratio_ids = convert_aspect_ratios_to_ids(aspect_ratios, max...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `aspect_ratio_mask`

Occurrences: 7

Context: ...ges = max(len(row) for row in aspect_ratios)      aspect_ratio_mask = torch.zeros((batch_size, max_num_images, max_im...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `aspect_ratios`

Occurrences: 13

Context: ...validate_size(size)   def build_aspect_ratio_mask(aspect_ratios: list[tuple[int, int]], max_image_tiles: int) -> ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `aspect_ratios_ids`

Occurrences: 3

Context: ...all_supported_aspect_ratios(max_image_tiles)      aspect_ratios_ids = torch.zeros((batch_size, max_num_images), dtype...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ake_nested_list_of_images, ) from ...utils import auto_docstring from .image_processing_mllama import (     Mllama...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `batch_images`

Occurrences: 6

Context: ...spect_ratio_mask   def pad_batches_and_tiles(     batch_images: list[list["torch.Tensor"]],     max_image_tiles:...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `batch_size`

Occurrences: 10

Context: ...      `torch.Tensor`: A 3D torch.Tensor of shape (batch_size, max_num_images, max_image_tiles).             Th...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `build_aspect_ratio_mask`

Occurrences: 2

Context: ...ax_image_tiles}.")     _validate_size(size)   def build_aspect_ratio_mask(aspect_ratios: list[tuple[int, int]], max_image_t...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `canvas_height`

Occurrences: 4

Context: ...ape[-2:]         tile_size = size.height          canvas_height, canvas_width = get_optimal_tiled_canvas(        ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `canvas_width`

Occurrences: 4

Context: ...  tile_size = size.height          canvas_height, canvas_width = get_optimal_tiled_canvas(             image_hei...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `convert_aspect_ratios_to_ids`

Occurrences: 2

Context: ...)      return stacked_images, all_num_tiles   def convert_aspect_ratios_to_ids(aspect_ratios: list[list[tuple[int, int]]], max_i...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `convert_to_rgb`

Occurrences: 4

Context: ...formers.models.idefics2.image_processing_idefics2.convert_to_rgb def convert_to_rgb(image: ImageInput) -> ImageInp...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `disable_grouping`

Occurrences: 3

Context: ...ensors: Optional[Union[str, TensorType]],         disable_grouping: Optional[bool],         **kwargs,     ) -> Batch...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...    do_rescale = True     do_normalize = True     do_convert_rgb = True     do_pad = True     max_image_tiles = 4 ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...4}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb = True     do_pad = Tru...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `do_pad`

Occurrences: 4

Context: ...date_mllama_preprocess_arguments(do_resize, size, do_pad, max_image_tiles):     if not do_pad:         rai...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...ght": 224, "width": 224}     do_resize = True     do_rescale = True     do_normalize = True     do_convert_rgb...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `do_resize`

Occurrences: 4

Context: ...ze}")   def _validate_mllama_preprocess_arguments(do_resize, size, do_pad, max_image_tiles):     if not do_pa...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `encoded_inputs`

Occurrences: 3

Context: ...ratios, max_image_tiles=max_image_tiles)          encoded_inputs = BatchFeature(             data={               ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `expected_ndims`

Occurrences: 3

Context: ...repare_images_structure(self, images: ImageInput, expected_ndims: int = 3) -> ImageInput:         """         Prep...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `fetch_images`

Occurrences: 1

Context: ...for processing.         """         images = self.fetch_images(images)         return make_nested_list_of_images...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `functional`

Occurrences: 1

Context: ...mport Image from torchvision.transforms.v2 import functional as F  from ...image_processing_utils_fast import ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `get_all_supported_aspect_ratios`

Occurrences: 2

Context: ...lama import (     MllamaImageProcessorKwargs,     get_all_supported_aspect_ratios,     get_image_size_fit_to_canvas,     get_optima...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `get_image_size_fit_to_canvas`

Occurrences: 2

Context: ...rKwargs,     get_all_supported_aspect_ratios,     get_image_size_fit_to_canvas,     get_optimal_tiled_canvas, )   def _validate_...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `get_optimal_tiled_canvas`

Occurrences: 2

Context: ...ect_ratios,     get_image_size_fit_to_canvas,     get_optimal_tiled_canvas, )   def _validate_size(size: SizeDict) -> None: ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 2

Context: ...ut,     SizeDict,     TensorType,     Unpack,     group_images_by_shape,     reorder_images, ) from ...image_transforms i...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ...Group images by size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(   ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 3

Context: ...size for batched resizing         grouped_images, grouped_images_index = group_images_by_shape(             images, is_n...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `image_height`

Occurrences: 7

Context: ...h.Tensor`: The padded image.         """          image_height, image_width = image.shape[-2:]         num_tiles...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `image_mean`

Occurrences: 3

Context: ...):     resample = PILImageResampling.BILINEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `image_processing_mllama`

Occurrences: 1

Context: ...ages, ) from ...utils import auto_docstring from .image_processing_mllama import (     MllamaImageProcessorKwargs,     get_...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...ion.transforms.v2 import functional as F  from ...image_processing_utils_fast import (     BaseImageProcessorFast,     BatchFea...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `image_rgba`

Occurrences: 3

Context: ...if image.mode == "RGB":         return image      image_rgba = image.convert("RGBA")     background = Image.ne...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `image_std`

Occurrences: 3

Context: ...INEAR     image_mean = IMAGENET_STANDARD_MEAN     image_std = IMAGENET_STANDARD_STD     size = {"height": 224...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_transforms import split_to_tiles from ...image_utils import ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ......image_transforms import split_to_tiles from ...image_utils import (     IMAGENET_STANDARD_MEAN,     IMAGENET...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `image_width`

Occurrences: 7

Context: ... padded image.         """          image_height, image_width = image.shape[-2:]         num_tiles_height, num_...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `is_nested`

Occurrences: 3

Context: ...ndex = group_images_by_shape(             images, is_nested=True, disable_grouping=disable_grouping         )...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `make_nested_list_of_images`

Occurrences: 2

Context: ...MAGENET_STANDARD_STD,     PILImageResampling,     make_nested_list_of_images, ) from ...utils import auto_docstring from .imag...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `max_image_tiles`

Occurrences: 30

Context: ...ama_preprocess_arguments(do_resize, size, do_pad, max_image_tiles):     if not do_pad:         raise ValueError("Ml...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `max_num_images`

Occurrences: 10

Context: ....Tensor`: A 3D torch.Tensor of shape (batch_size, max_num_images, max_image_tiles).             The mask contains ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `new_height`

Occurrences: 2

Context: ..._tiles_width = canvas_width // tile_size          new_height, new_width = get_image_size_fit_to_canvas(       ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `new_width`

Occurrences: 2

Context: ... = canvas_width // tile_size          new_height, new_width = get_image_size_fit_to_canvas(             image...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `num_sample_tiles`

Occurrences: 3

Context: ...for i, images in enumerate(batch_images):         num_sample_tiles = []         for j, image in enumerate(images):  ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `num_tiles`

Occurrences: 7

Context: ...les.             The shape of each tile array is (num_tiles, channels, tile_height, tile_width).         max_...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `num_tiles_h`

Occurrences: 4

Context: ...rate(aspect_ratios):         for j, (num_tiles_w, num_tiles_h) in enumerate(sample_aspect_ratios):             ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `num_tiles_height`

Occurrences: 6

Context: ...ge_height, image_width = image.shape[-2:]         num_tiles_height, num_tiles_width = aspect_ratio         padded_he...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `num_tiles_w`

Occurrences: 4

Context: ...tios in enumerate(aspect_ratios):         for j, (num_tiles_w, num_tiles_h) in enumerate(sample_aspect_ratios):...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `num_tiles_width`

Occurrences: 6

Context: ...idth = image.shape[-2:]         num_tiles_height, num_tiles_width = aspect_ratio         padded_height = num_tiles_...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `pad_batches_and_tiles`

Occurrences: 2

Context: ..._tiles_h] = 1      return aspect_ratio_mask   def pad_batches_and_tiles(     batch_images: list[list["torch.Tensor"]],   ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `pad_size`

Occurrences: 2

Context: ...dded_width = num_tiles_width * size.width         pad_size = (0, 0, padded_width - image_width, padded_heigh...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `padded_height`

Occurrences: 2

Context: ...es_height, num_tiles_width = aspect_ratio         padded_height = num_tiles_height * size.height         padded_w...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `padded_width`

Occurrences: 2

Context: ...d_height = num_tiles_height * size.height         padded_width = num_tiles_width * size.width         pad_size =...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `pixel_values`

Occurrences: 1

Context: ...BatchFeature(             data={                 "pixel_values": split_images,                 "aspect_ratio_ids...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Mllama...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `reorder_images`

Occurrences: 3

Context: ...rType,     Unpack,     group_images_by_shape,     reorder_images, ) from ...image_transforms import split_to_tiles...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `rescale_and_normalize`

Occurrences: 1

Context: ...ale and normalize             split_images = self.rescale_and_normalize(                 split_images, do_rescale, rescal...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `rescale_factor`

Occurrences: 2

Context: ...polationMode"],         do_rescale: bool,         rescale_factor: float,         do_normalize: bool,         image...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `resize`

Occurrences: 5

Context: ... image (`torch.Tensor`):                 Image to resize.             size (`Dict[str, int]`):            ...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...,         max_image_tiles: Optional[int],         return_tensors: Optional[Union[str, TensorType]],         disabl...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `sample_aspect_ratios`

Occurrences: 4

Context: ...t ratio mask for the rest of the tiles     for i, sample_aspect_ratios in enumerate(aspect_ratios):         for j, (num_...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `split_images`

Occurrences: 8

Context: ...ect ratio for all images in the batch             split_images = split_to_tiles(stacked_images, num_tiles_height...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `split_images_grouped`

Occurrences: 3

Context: ...sable_grouping=disable_grouping         )         split_images_grouped = {}         aspect_ratio_grouped = {}         fo...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `split_to_tiles`

Occurrences: 2

Context: ...reorder_images, ) from ...image_transforms import split_to_tiles from ...image_utils import (     IMAGENET_STANDAR...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `stacked_images`

Occurrences: 11

Context: ...t[List[int]]]`: A tuple containing:             - stacked_images (`torch.Tensor`):                 A numpy array o...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `supported_aspect_ratios`

Occurrences: 2

Context: ...ages = max(len(row) for row in aspect_ratios)     supported_aspect_ratios = get_all_supported_aspect_ratios(max_image_tiles...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...k": aspect_ratio_mask,             },             tensor_type=return_tensors,         )         encoded_inputs[...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `tile_height`

Occurrences: 5

Context: ..._size, max_num_images, max_image_tiles, channels, tile_height, tile_width).      Args:         batch_images (`L...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `tile_size`

Occurrences: 7

Context: ...ge_height, image_width = image.shape[-2:]         tile_size = size.height          canvas_height, canvas_widt...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `tile_width`

Occurrences: 5

Context: ...m_images, max_image_tiles, channels, tile_height, tile_width).      Args:         batch_images (`List[List[tor...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `torch`

Occurrences: 25

Context: ...cense. from typing import Optional, Union  import torch from PIL import Image from torchvision.transforms...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `torchvision.transforms.v2`

Occurrences: 1

Context: ...l, Union  import torch from PIL import Image from torchvision.transforms.v2 import functional as F  from ...image_processing_...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `transformers.models.idefics2.image_processing_idefics2.convert_to_rgb`

Occurrences: 1

Context: ... + 1     return aspect_ratios_ids   # Copied from transformers.models.idefics2.image_processing_idefics2.convert_to_rgb def convert_to_rgb(image: ImageInput) -> ImageInp...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  import torch from PIL imp...

[View in documentation](image_processing_mllama_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...rue     do_pad = True     max_image_tiles = 4     valid_kwargs = MllamaImageProcessorKwargs      def __init__(se...

[View in documentation](image_processing_mllama_fast.py_docs.md)

