# Keywords: image_processing_kosmos2_5.py

**File**: `src/transformers/models/kosmos2_5/image_processing_kosmos2_5.py`
**Keywords extracted**: 81

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...umpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import (  ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import (     convert_to_...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `ChannelDimension`

Occurrences: 19

Context: ...ension_format, ) from ...image_utils import (     ChannelDimension,     ImageInput,     get_image_size,     infer_ch...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2024 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `ImageInput`

Occurrences: 4

Context: ......image_utils import (     ChannelDimension,     ImageInput,     get_image_size,     infer_channel_dimension_...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...  valid_images, ) from ...processing_utils import ImagesKwargs from ...utils import TensorType, is_torch_availab...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `Kosmos2_5ImageProcessor`

Occurrences: 2

Context: ...ally return width and height after resizing class Kosmos2_5ImageProcessor(BaseImageProcessor):     r"""     Constructs a Ko...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `Kosmos2_5ImageProcessorKwargs`

Occurrences: 2

Context: ...e__) DEFAULT_FONT_PATH = "ybelkada/fonts"   class Kosmos2_5ImageProcessorKwargs(ImagesKwargs, total=False):     r"""     patch_si...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `Optional`

Occurrences: 11

Context: ...for Kosmos2_5."""  import math from typing import Optional, Union  import numpy as np  from ...image_process...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `TensorType`

Occurrences: 5

Context: ...ng_utils import ImagesKwargs from ...utils import TensorType, is_torch_available, logging from ...utils.import...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...get("data_format") is not None:             raise ValueError("data_format is not an accepted input as the outp...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...d_kwargs = Kosmos2_5ImageProcessorKwargs      def __init__(         self,         do_convert_rgb: bool = Tru...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `adjusted_stddev`

Occurrences: 2

Context: ...p.mean(image)         std = np.std(image)         adjusted_stddev = max(std, 1.0 / math.sqrt(np.prod(image.shape)))...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ..._width),             mode="bilinear",             align_corners=False,             antialias=True,         ).sque...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ned_patches": flattened_patches,                 "attention_mask": attention_masks,                 "width": width...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `attention_masks`

Occurrences: 3

Context: ...    flattened_patches, width, height, rows, cols, attention_masks = [], [], [], [], [], []         for image in ima...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `channels_first`

Occurrences: 2

Context: ... output image. Can be one of:                 - `"channels_first"` or `ChannelDimension.FIRST`: image in (num_chan...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `channels_last`

Occurrences: 2

Context: ...nnels, height, width) format.                 - `"channels_last"` or `ChannelDimension.LAST`: image in (height, w...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `col_ids`

Occurrences: 5

Context: ...  .reshape([rows * columns, 1])         )         col_ids = (             torch.arange(columns, device=patc...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `convert_to_rgb`

Occurrences: 2

Context: ...atchFeature from ...image_transforms import (     convert_to_rgb,     normalize,     to_channel_dimension_format, ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `data_format`

Occurrences: 8

Context: ...         self,         image: np.ndarray,         data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `do_convert_rgb`

Occurrences: 12

Context: ...s a Kosmos2_5 image processor.      Args:         do_convert_rgb (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `do_normalize`

Occurrences: 13

Context: ...     Whether to convert the image to RGB.         do_normalize (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `encoded_outputs`

Occurrences: 2

Context: ...s.sum(axis=-1) != 0).astype(np.float32))          encoded_outputs = BatchFeature(             data={               ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `extract_flattened_patches`

Occurrences: 3

Context: ...b         self.max_patches = max_patches      def extract_flattened_patches(         self,         image: np.ndarray,        ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `flattened_patches`

Occurrences: 5

Context: ...s/2309.11419).     """      model_input_names = ["flattened_patches"]     valid_kwargs = Kosmos2_5ImageProcessorKwarg...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...n.FIRST, input_data_format)         image = torch.from_numpy(image)          patch_height, patch_width = patch...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ...mport (     ChannelDimension,     ImageInput,     get_image_size,     infer_channel_dimension_format,     make_fla...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__) DEFAULT_FONT_PATH = "ybelkada/fonts"   ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `image_channels`

Occurrences: 4

Context: ...# [1, rows, columns, patch_height * patch_width * image_channels]         patches = torch_extract_patches(image, p...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `image_height`

Occurrences: 3

Context: ...patch_size["height"], patch_size["width"]         image_height, image_width = get_image_size(image, ChannelDimen...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ... """         Normalize an image. image = (image - image_mean) / image_std.          Args:             image (`...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...ormalize an image. image = (image - image_mean) / image_std.          Args:             image (`np.ndarray`):...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `image_tensor`

Occurrences: 10

Context: ...t.torch_extract_patches def torch_extract_patches(image_tensor, patch_height, patch_width):     """     Utility ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import (     convert_to_rgb,     normalize,     t...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...alize,     to_channel_dimension_format, ) from ...image_utils import (     ChannelDimension,     ImageInput,   ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `image_width`

Occurrences: 3

Context: ...ight"], patch_size["width"]         image_height, image_width = get_image_size(image, ChannelDimension.FIRST)  ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...orType, is_torch_available, logging from ...utils.import_utils import requires_backends   if is_torch_available(...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `infer_channel_dimension_format`

Occurrences: 2

Context: ...imension,     ImageInput,     get_image_size,     infer_channel_dimension_format,     make_flat_list_of_images,     to_numpy_array...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `input_data_format`

Occurrences: 14

Context: ...x_patches: int,         patch_size: dict,         input_data_format: Optional[Union[str, ChannelDimension]] = None,  ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ort ImagesKwargs from ...utils import TensorType, is_torch_available, logging from ...utils.import_utils import requir...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `is_vqa`

Occurrences: 1

Context: ...g_pix2struct.Pix2StructImageProcessor, but delete is_vqa and additionally return width and height after re...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ...age_size,     infer_channel_dimension_format,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ......

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `math`

Occurrences: 5

Context: ...""Image processor class for Kosmos2_5."""  import math from typing import Optional, Union  import numpy ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `max_patches`

Occurrences: 24

Context: ...s2_5 paper and code, the patch size is 16x16.     max_patches (`int`, *optional*, defaults to 4096):         Th...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...//huggingface.co/papers/2309.11419).     """      model_input_names = ["flattened_patches"]     valid_kwargs = Kosmos...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `n_columns`

Occurrences: 2

Context: ...  patches, resized_width, resized_height, n_rows, n_columns = self.extract_flattened_patches(                ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `n_rows`

Occurrences: 2

Context: ...          patches, resized_width, resized_height, n_rows, n_columns = self.extract_flattened_patches(     ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `normalize`

Occurrences: 8

Context: ...image_transforms import (     convert_to_rgb,     normalize,     to_channel_dimension_format, ) from ...image...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...rns a tensor of shape     (1, `rows`, `columns`, `num_channels`x `patch_height` x `patch_width`).      Args:    ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `num_feasible_cols`

Occurrences: 2

Context: ..._height / patch_height), max_patches), 1)         num_feasible_cols = max(min(math.floor(scale * image_width / patch_...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `num_feasible_rows`

Occurrences: 2

Context: ...ge_height) * (patch_width / image_width))         num_feasible_rows = max(min(math.floor(scale * image_height / patch...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...t math from typing import Optional, Union  import numpy as np  from ...image_processing_utils import Base...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `patch_height`

Occurrences: 17

Context: ...t_patches def torch_extract_patches(image_tensor, patch_height, patch_width):     """     Utility function to ex...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `patch_size`

Occurrences: 21

Context: ...orKwargs(ImagesKwargs, total=False):     r"""     patch_size (`Dict[str, int]`, *optional*, defaults to `{"hei...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `patch_width`

Occurrences: 17

Context: ...torch_extract_patches(image_tensor, patch_height, patch_width):     """     Utility function to extract patches...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `patches_shape`

Occurrences: 4

Context: ...atches(image, patch_height, patch_width)          patches_shape = patches.shape         rows = patches_shape[1]  ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...verridden by the `do_normalize` parameter in the `preprocess`             method. According to Kosmos2_5 paper...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...,     to_numpy_array,     valid_images, ) from ...processing_utils import ImagesKwargs from ...utils import TensorTy...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `requires_backends`

Occurrences: 3

Context: ...ilable, logging from ...utils.import_utils import requires_backends   if is_torch_available():     import torch  logg...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `resized_height`

Occurrences: 5

Context: ...ge_width / patch_width), max_patches), 1)         resized_height = max(num_feasible_rows * patch_height, 1)       ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `resized_width`

Occurrences: 5

Context: ... max(num_feasible_rows * patch_height, 1)         resized_width = max(num_feasible_cols * patch_width, 1)        ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...ch_size: Optional[dict[str, int]] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `row_ids`

Occurrences: 5

Context: ...s, depth])          # [rows * columns, 1]         row_ids = (             torch.arange(rows, device=patches...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...         "cols": cols,             },             tensor_type=return_tensors,         )          return encoded...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `to_channel_dimension_format`

Occurrences: 2

Context: ...s import (     convert_to_rgb,     normalize,     to_channel_dimension_format, ) from ...image_utils import (     ChannelDimens...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `to_numpy_array`

Occurrences: 3

Context: ...mension_format,     make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...processing_utils imp...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `torch`

Occurrences: 17

Context: ...es_backends   if is_torch_available():     import torch  logger = logging.get_logger(__name__) DEFAULT_FO...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `torch_extract_patches`

Occurrences: 4

Context: ...ers.models.pix2struct.image_processing_pix2struct.torch_extract_patches def torch_extract_patches(image_tensor, patch_hei...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `transformers.models.pix2struct.image_processing_pix2struct.Pix2StructImageProcessor.normalize`

Occurrences: 1

Context: ... resized_height, rows, columns      # Copied from transformers.models.pix2struct.image_processing_pix2struct.Pix2StructImageProcessor.normalize     def normalize(         self,         image: n...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `transformers.models.pix2struct.image_processing_pix2struct.torch_extract_patches`

Occurrences: 1

Context: ...ct[str, int]     max_patches: int   # Copied from transformers.models.pix2struct.image_processing_pix2struct.torch_extract_patches def torch_extract_patches(image_tensor, patch_hei...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ocessor class for Kosmos2_5."""  import math from typing import Optional, Union  import numpy as np  from ...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ...make_flat_list_of_images,     to_numpy_array,     valid_images, ) from ...processing_utils import ImagesKwargs f...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ...    model_input_names = ["flattened_patches"]     valid_kwargs = Kosmos2_5ImageProcessorKwargs      def __init__...

[View in documentation](image_processing_kosmos2_5.py_docs.md)

