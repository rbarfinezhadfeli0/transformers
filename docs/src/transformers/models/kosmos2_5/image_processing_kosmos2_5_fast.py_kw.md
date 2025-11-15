# Keywords: image_processing_kosmos2_5_fast.py

**File**: `src/transformers/models/kosmos2_5/image_processing_kosmos2_5_fast.py`
**Keywords extracted**: 82

---

## Keyword Index

### `BaseImageProcessorFast`

Occurrences: 2

Context: ... from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, )...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `BatchFeature`

Occurrences: 4

Context: ...port torch  from ...image_processing_utils import BatchFeature from ...image_processing_utils_fast import (     ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `ChannelDimension`

Occurrences: 2

Context: ...     reorder_images, ) from ...image_utils import ChannelDimension, ImageInput, get_image_size from ...processing_ut...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2025 Microsoft Research and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `ImageInput`

Occurrences: 2

Context: ...s, ) from ...image_utils import ChannelDimension, ImageInput, get_image_size from ...processing_utils import U...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `Kosmos2_5ImageProcessorFast`

Occurrences: 2

Context: ...     )     return patches   @auto_docstring class Kosmos2_5ImageProcessorFast(BaseImageProcessorFast):     # To be checked agai...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `Kosmos2_5ImageProcessorKwargs`

Occurrences: 4

Context: ...docstring from .image_processing_kosmos2_5 import Kosmos2_5ImageProcessorKwargs   # Similar to transformers.models.pix2struct.ima...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...for Kosmos2_5."""  import math from typing import Optional, Union  import torch  from ...image_processing_ut...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `TensorType`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import TensorType, auto_docstring from .image_processing_kosmos2_5 ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ...t, get_image_size from ...processing_utils import Unpack from ...utils import TensorType, auto_docstring f...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...get("data_format") is not None:             raise ValueError("data_format is not an accepted input as the outp...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...d_kwargs = Kosmos2_5ImageProcessorKwargs      def __init__(self, **kwargs: Unpack[Kosmos2_5ImageProcessorKwa...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `_preprocess`

Occurrences: 1

Context: ...zed_width, resized_height, rows, columns      def _preprocess(         self,         images: list["torch.Tensor...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `adjusted_stddev`

Occurrences: 2

Context: ...nts = torch.tensor(torch.numel(image[0]))         adjusted_stddev = torch.max(std, 1.0 / torch.sqrt(num_elements)) ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ..._width),             mode="bilinear",             align_corners=False,             antialias=True,         )     ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ..._tensors else flattened_patches,                 "attention_mask": torch.stack(attention_masks, dim=0) if return_t...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `attention_masks`

Occurrences: 4

Context: ...utputs are ")          width, height, rows, cols, attention_masks = [], [], [], [], []         obj_idx_to_new_index...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `auto_docstring`

Occurrences: 3

Context: ...ls import Unpack from ...utils import TensorType, auto_docstring from .image_processing_kosmos2_5 import Kosmos2_5...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...a batch of images. Returns a tensor of shape     (batch_size, `rows`, `columns`, `num_channels` x `patch_heigh...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `col_ids`

Occurrences: 5

Context: ...  .reshape([rows * columns, 1])         )         col_ids = (             torch.arange(columns, device=patc...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `current_index`

Occurrences: 3

Context: ... []         obj_idx_to_new_index_map = {}         current_index = -1          # Group images by size for batched ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `data_format`

Occurrences: 2

Context: ... # Q: should we have this?         if kwargs.get("data_format") is not None:             raise ValueError("data...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `disable_grouping`

Occurrences: 3

Context: ... int,         patch_size: dict[str, int],         disable_grouping: Optional[bool],         return_tensors: Optional...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `do_convert_rgb`

Occurrences: 1

Context: ...ecking can be removed     do_normalize = True     do_convert_rgb = True     patch_size = {"height": 16, "width": 1...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...one values left after checking can be removed     do_normalize = True     do_convert_rgb = True     patch_size =...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `encoded_outputs`

Occurrences: 2

Context: ...for orig_idx in orig_idx_to_new_idx_map]          encoded_outputs = BatchFeature(             data={               ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `extract_flattened_patches`

Occurrences: 2

Context: ..., 0, 1)          return normalized_image      def extract_flattened_patches(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `flattened_patches`

Occurrences: 4

Context: ...in enumerate(processed_images)         }          flattened_patches = processed_images         width = [width[orig_id...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `get_image_size`

Occurrences: 2

Context: ....image_utils import ChannelDimension, ImageInput, get_image_size from ...processing_utils import Unpack from ...ut...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `group_images_by_shape`

Occurrences: 2

Context: ...ils_fast import (     BaseImageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `grouped_images`

Occurrences: 2

Context: ...     processed_image_patches_grouped = {}         grouped_images, grouped_images_index = group_images_by_shape(ima...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `grouped_images_index`

Occurrences: 2

Context: ...mage_patches_grouped = {}         grouped_images, grouped_images_index = group_images_by_shape(images, disable_grouping=...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `image_channels`

Occurrences: 4

Context: ...size, rows, columns, patch_height * patch_width * image_channels]         patches = torch_extract_patches(image, p...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `image_height`

Occurrences: 3

Context: ...patch_size["height"], patch_size["width"]         image_height, image_width = get_image_size(image, ChannelDimen...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `image_mean`

Occurrences: 2

Context: ...3979019         return super().preprocess(images, image_mean=0.0, image_std=0.0, **kwargs)      def normalize(...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ing import Optional, Union  import torch  from ...image_processing_utils import BatchFeature from ...image_processing_util...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 1

Context: ...mage_processing_utils import BatchFeature from ...image_processing_utils_fast import (     BaseImageProcessorFast,     group_im...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `image_std`

Occurrences: 2

Context: ...return super().preprocess(images, image_mean=0.0, image_std=0.0, **kwargs)      def normalize(         self, ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `image_tensor`

Occurrences: 9

Context: ...tch of images directly. def torch_extract_patches(image_tensor, patch_height, patch_width):     """     Utility ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...up_images_by_shape,     reorder_images, ) from ...image_utils import ChannelDimension, ImageInput, get_image_si...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `image_width`

Occurrences: 3

Context: ...ight"], patch_size["width"]         image_height, image_width = get_image_size(image, ChannelDimension.FIRST)  ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `math`

Occurrences: 4

Context: ...t Image processor class for Kosmos2_5."""  import math from typing import Optional, Union  import torch ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `max_patches`

Occurrences: 13

Context: ...     patch_size = {"height": 16, "width": 16}     max_patches = 4096     rescale_factor = None     valid_kwargs...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `n_channels`

Occurrences: 3

Context: ...nts))          # change `image` from [batch_size, n_channels, width, height] to [n_channels, batch_size, width...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `n_columns`

Occurrences: 2

Context: ...  patches, resized_width, resized_height, n_rows, n_columns = self.extract_flattened_patches(                ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `n_of_stacked_images`

Occurrences: 5

Context: ... patch_size=patch_size,             )             n_of_stacked_images = stacked_images.size()[0]             width.exte...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `n_rows`

Occurrences: 2

Context: ...          patches, resized_width, resized_height, n_rows, n_columns = self.extract_flattened_patches(     ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `normalize`

Occurrences: 4

Context: ...image_mean=0.0, image_std=0.0, **kwargs)      def normalize(         self,         image: "torch.Tensor",    ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `normalized_image`

Occurrences: 2

Context: ...o [batch_size, n_channels, width, height]         normalized_image = torch.transpose(image, 0, 1)          return no...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...sor of shape     (batch_size, `rows`, `columns`, `num_channels` x `patch_height` x `patch_width`).      Args:   ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `num_elements`

Occurrences: 3

Context: ...        std = torch.std(image, dim=dim)         # num_elements in a single image         num_elements = torch.te...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `num_feasible_cols`

Occurrences: 2

Context: ..._height / patch_height), max_patches), 1)         num_feasible_cols = max(min(math.floor(scale * image_width / patch_...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `num_feasible_rows`

Occurrences: 2

Context: ...ge_height) * (patch_width / image_width))         num_feasible_rows = max(min(math.floor(scale * image_height / patch...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `obj_idx_to_new_index_map`

Occurrences: 3

Context: ...ols, attention_masks = [], [], [], [], []         obj_idx_to_new_index_map = {}         current_index = -1          # Group ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `orig_idx`

Occurrences: 10

Context: ...)         orig_idx_to_new_idx_map = {             orig_idx: obj_idx_to_new_index_map[id(image)] for orig_idx...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `orig_idx_to_new_idx_map`

Occurrences: 9

Context: ...ge_patches_grouped, grouped_images_index)         orig_idx_to_new_idx_map = {             orig_idx: obj_idx_to_new_index_ma...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `patch_height`

Occurrences: 17

Context: ...directly. def torch_extract_patches(image_tensor, patch_height, patch_width):     """     Utility function to ex...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...do_normalize = True     do_convert_rgb = True     patch_size = {"height": 16, "width": 16}     max_patches = 4...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `patch_width`

Occurrences: 17

Context: ...torch_extract_patches(image_tensor, patch_height, patch_width):     """     Utility function to extract patches...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `patches_shape`

Occurrences: 5

Context: ...atches(image, patch_height, patch_width)          patches_shape = patches.shape         batch_size = patches_shap...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `preprocess`

Occurrences: 3

Context: ...).__init__(**kwargs)      @auto_docstring     def preprocess(self, images: ImageInput, **kwargs: Unpack[Kosmos...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `processed_image_patches_grouped`

Occurrences: 4

Context: ...Group images by size for batched resizing         processed_image_patches_grouped = {}         grouped_images, grouped_images_index...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `processed_images`

Occurrences: 3

Context: ..._to_new_index_map[id(x)] = current_index          processed_images = reorder_images(processed_image_patches_grouped,...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...nnelDimension, ImageInput, get_image_size from ...processing_utils import Unpack from ...utils import TensorType, au...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `reorder_images`

Occurrences: 2

Context: ...mageProcessorFast,     group_images_by_shape,     reorder_images, ) from ...image_utils import ChannelDimension, I...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `rescale_factor`

Occurrences: 1

Context: ...ght": 16, "width": 16}     max_patches = 4096     rescale_factor = None     valid_kwargs = Kosmos2_5ImageProcessor...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `resized_height`

Occurrences: 5

Context: ...ge_width / patch_width), max_patches), 1)         resized_height = max(num_feasible_rows * patch_height, 1)       ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `resized_width`

Occurrences: 5

Context: ... max(num_feasible_rows * patch_height, 1)         resized_width = max(num_feasible_cols * patch_width, 1)        ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...        disable_grouping: Optional[bool],         return_tensors: Optional[Union[str, TensorType]],         **kwar...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `row_ids`

Occurrences: 5

Context: ...s, depth])          # [rows * columns, 1]         row_ids = (             torch.arange(rows, device=patches...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `stacked_images`

Occurrences: 5

Context: ...ble_grouping=disable_grouping)         for shape, stacked_images in grouped_images.items():             # TODO: if...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...         "cols": cols,             },             tensor_type=return_tensors,         )          return encoded...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `torch`

Occurrences: 30

Context: ...t math from typing import Optional, Union  import torch  from ...image_processing_utils import BatchFeatu...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `torch_extract_patches`

Occurrences: 3

Context: ...ers.models.pix2struct.image_processing_pix2struct.torch_extract_patches but dealing with a batch of images directly. def ...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ocessor class for Kosmos2_5."""  import math from typing import Optional, Union  import torch  from ...ima...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

### `valid_kwargs`

Occurrences: 1

Context: ... max_patches = 4096     rescale_factor = None     valid_kwargs = Kosmos2_5ImageProcessorKwargs      def __init__...

[View in documentation](image_processing_kosmos2_5_fast.py_docs.md)

