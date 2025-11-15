# Documentation for `src/transformers/models/conditional_detr/image_processing_conditional_detr.py`

## File Metadata

- **Full Path**: `src/transformers/models/conditional_detr/image_processing_conditional_detr.py`
- **File Size**: 80,160 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2022 The HuggingFace Inc. team. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""Image processor class for Conditional DETR."""

import io
import pathlib
from collections import defaultdict
from collections.abc import Iterable
from typing import Any, Optional, Union

import numpy as np

from transformers.image_transforms import get_size_with_aspect_ratio

from ...feature_extraction_utils import BatchFeature
from ...image_processing_utils import BaseImageProcessor, ImagesKwargs, get_size_dict
from ...image_transforms import (
    PaddingMode,
    center_to_corners_format,
    corners_to_center_format,
    id_to_rgb,
    pad,
    rescale,
    resize,
    rgb_to_id,
    to_channel_dimension_format,
)
from ...image_utils import (
    IMAGENET_DEFAULT_MEAN,
    IMAGENET_DEFAULT_STD,
    AnnotationFormat,
    AnnotationType,
    ChannelDimension,
    ImageInput,
    PILImageResampling,
    get_image_size,
    infer_channel_dimension_format,
    is_scaled_image,
    make_flat_list_of_images,
    to_numpy_array,
    valid_images,
    validate_annotations,
    validate_kwargs,
    validate_preprocess_arguments,
)
from ...utils import TensorType, is_scipy_available, is_torch_available, is_torch_tensor, is_vision_available, logging
from ...utils.import_utils import requires


if is_torch_available():
    import torch
    from torch import nn


if is_vision_available():
    import PIL


if is_scipy_available():
    import scipy.special
    import scipy.stats


logger = logging.get_logger(__name__)  # pylint: disable=invalid-name


SUPPORTED_ANNOTATION_FORMATS = (AnnotationFormat.COCO_DETECTION, AnnotationFormat.COCO_PANOPTIC)


# Copied from transformers.models.detr.image_processing_detr.get_resize_output_image_size
def get_resize_output_image_size(
    input_image: np.ndarray,
    size: Union[int, tuple[int, int], list[int]],
    max_size: Optional[int] = None,
    input_data_format: Optional[Union[str, ChannelDimension]] = None,
) -> tuple[int, int]:
    """
    Computes the output image size given the input image size and the desired output size. If the desired output size
    is a tuple or list, the output image size is returned as is. If the desired output size is an integer, the output
    image size is computed by keeping the aspect ratio of the input image size.

    Args:
        input_image (`np.ndarray`):
            The image to resize.
        size (`int` or `tuple[int, int]` or `list[int]`):
            The desired output size.
        max_size (`int`, *optional*):
            The maximum allowed output size.
        input_data_format (`ChannelDimension` or `str`, *optional*):
            The channel dimension format of the input image. If not provided, it will be inferred from the input image.
    """
    image_size = get_image_size(input_image, input_data_format)
    if isinstance(size, (list, tuple)):
        return size

    return get_size_with_aspect_ratio(image_size, size, max_size)


# Copied from transformers.models.detr.image_processing_detr.get_image_size_for_max_height_width
def get_image_size_for_max_height_width(
    input_image: np.ndarray,
    max_height: int,
    max_width: int,
    input_data_format: Optional[Union[str, ChannelDimension]] = None,
) -> tuple[int, int]:
    """
    Computes the output image size given the input image and the maximum allowed height and width. Keep aspect ratio.
    Important, even if image_height < max_height and image_width < max_width, the image will be resized
    to at least one of the edges be equal to max_height or max_width.

    For example:
        - input_size: (100, 200), max_height: 50, max_width: 50 -> output_size: (25, 50)
        - input_size: (100, 200), max_height: 200, max_width: 500 -> output_size: (200, 400)

    Args:
        input_image (`np.ndarray`):
            The image to resize.
        max_height (`int`):
            The maximum allowed height.
        max_width (`int`):
            The maximum allowed width.
        input_data_format (`ChannelDimension` or `str`, *optional*):
            The channel dimension format of the input image. If not provided, it will be inferred from the input image.
    """
    image_size = get_image_size(input_image, input_data_format)
    height, width = image_size
    height_scale = max_height / height
    width_scale = max_width / width
    min_scale = min(height_scale, width_scale)
    new_height = int(height * min_scale)
    new_width = int(width * min_scale)
    return new_height, new_width


# Copied from transformers.models.detr.image_processing_detr.safe_squeeze
def safe_squeeze(arr: np.ndarray, axis: Optional[int] = None) -> np.ndarray:
    """
    Squeezes an array, but only if the axis specified has dim 1.
    """
    if axis is None:
        return arr.squeeze()

    try:
        return arr.squeeze(axis=axis)
    except ValueError:
        return arr


# Copied from transformers.models.detr.image_processing_detr.normalize_annotation
def normalize_annotation(annotation: dict, image_size: tuple[int, int]) -> dict:
    image_height, image_width = image_size
    norm_annotation = {}
    for key, value in annotation.items():
        if key == "boxes":
            boxes = value
            boxes = corners_to_center_format(boxes)
            boxes /= np.asarray([image_width, image_height, image_width, image_height], dtype=np.float32)
            norm_annotation[key] = boxes
        else:
            norm_annotation[key] = value
    return norm_annotation


# Copied from transformers.models.detr.image_processing_detr.max_across_indices
def max_across_indices(values: Iterable[Any]) -> list[Any]:
    """
    Return the maximum value across all indices of an iterable of values.
    """
    return [max(values_i) for values_i in zip(*values)]


# Copied from transformers.models.detr.image_processing_detr.get_max_height_width
def get_max_height_width(
    images: list[np.ndarray], input_data_format: Optional[Union[str, ChannelDimension]] = None
) -> list[int]:
    """
    Get the maximum height and width across all images in a batch.
    """
    if input_data_format is None:
        input_data_format = infer_channel_dimension_format(images[0])

    if input_data_format == ChannelDimension.FIRST:
        _, max_height, max_width = max_across_indices([img.shape for img in images])
    elif input_data_format == ChannelDimension.LAST:
        max_height, max_width, _ = max_across_indices([img.shape for img in images])
    else:
        raise ValueError(f"Invalid channel dimension format: {input_data_format}")
    return (max_height, max_width)
```

*Note: Showing first 200 lines of 1711 total lines. See original file for complete content.*

## High-Level Overview

This file `image_processing_conditional_detr.py` is located at `src/transformers/models/conditional_detr` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import io`
- `import pathlib`
- `from collections import defaultdict`
- `from collections.abc import Iterable`
- `from typing import Any, Optional, Union`
- `import numpy`
- `from transformers.image_transforms import get_size_with_aspect_ratio`
- `from ...feature_extraction_utils import BatchFeature`
- `from ...image_processing_utils import BaseImageProcessor, ImagesKwargs, get_size_dict`
- `from ...image_transforms import (`
- `from ...image_utils import (`
- `from ...utils import TensorType, is_scipy_available, is_torch_available, is_torch_tensor, is_vision_available, logging`
- `from ...utils.import_utils import requires`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`ConditionalDetrImageProcessorKwargs`**: A class implementing specific functionality
- **`ConditionalDetrImageProcessor`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`get_resize_output_image_size()`**: Function providing specific functionality
- **`get_image_size_for_max_height_width()`**: Function providing specific functionality
- **`safe_squeeze()`**: Function providing specific functionality
- **`normalize_annotation()`**: Function providing specific functionality
- **`max_across_indices()`**: Function providing specific functionality
- **`get_max_height_width()`**: Function providing specific functionality
- **`make_pixel_mask()`**: Function providing specific functionality
- **`convert_coco_poly_to_mask()`**: Function providing specific functionality
- **`prepare_coco_detection_annotation()`**: Function providing specific functionality
- **`masks_to_boxes()`**: Function providing specific functionality
- **`prepare_coco_panoptic_annotation()`**: Function providing specific functionality
- **`get_segmentation_image()`**: Function providing specific functionality
- **`get_mask_area()`**: Function providing specific functionality
- **`score_labels_from_class_probabilities()`**: Function providing specific functionality
- **`post_process_panoptic_sample()`**: Function providing specific functionality
- **`resize_annotation()`**: Function providing specific functionality
- **`binary_mask_to_rle()`**: Function providing specific functionality
- **`convert_segmentation_to_rle()`**: Function providing specific functionality
- **`remove_low_and_no_objects()`**: Function providing specific functionality
- **`check_segment_validity()`**: Function providing specific functionality
- **`compute_segments()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.conditional_detr.image_processing_conditional_detr import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/conditional_detr/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 1,711
- **File Size**: 80,160 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Potential sensitive data handling

*Note: These are potential concerns that should be reviewed in context.*

## Alternatives & Variants

This Python implementation could potentially be rewritten using:
- Different algorithmic approaches for better performance
- Alternative libraries or frameworks
- Different design patterns (OOP, functional, etc.)
- Type hints and modern Python features for better maintainability

## Testing & Usage Notes

To test this module:

1. Write unit tests covering all functions and classes
2. Use pytest or unittest framework
3. Run tests with: `pytest tests/` (if test files exist)
4. Verify code coverage with: `pytest --cov=image_processing_conditional_detr`

## Related Files

- See `src/transformers/models/conditional_detr/index.md` for an index of related files in this folder
- See `src/transformers/models/conditional_detr/doc.md` for folder-level documentation
- See `src/transformers/models/conditional_detr/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`image_processing_conditional_detr.py_kw.md`](./image_processing_conditional_detr.py_kw.md)
- **Original source**: `../../src/transformers/models/conditional_detr/image_processing_conditional_detr.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
