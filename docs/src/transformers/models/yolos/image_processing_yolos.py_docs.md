# Documentation for `src/transformers/models/yolos/image_processing_yolos.py`

## File Metadata

- **Full Path**: `src/transformers/models/yolos/image_processing_yolos.py`
- **File Size**: 63,821 bytes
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
"""Image processor class for YOLOS."""

import pathlib
from collections.abc import Iterable
from typing import Any, Optional, Union

import numpy as np

from ...feature_extraction_utils import BatchFeature
from ...image_processing_utils import BaseImageProcessor, get_size_dict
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
from ...processing_utils import ImagesKwargs
from ...utils import (
    TensorType,
    is_scipy_available,
    is_torch_available,
    is_torch_tensor,
    is_vision_available,
    logging,
)
from ...utils.import_utils import requires


if is_torch_available():
    import torch
    from torch import nn


if is_vision_available():
    import PIL


if is_scipy_available():
    import scipy.special
    import scipy.stats

logger = logging.get_logger(__name__)

SUPPORTED_ANNOTATION_FORMATS = (AnnotationFormat.COCO_DETECTION, AnnotationFormat.COCO_PANOPTIC)


class YolosImageProcessorKwargs(ImagesKwargs, total=False):
    r"""
    format (`str`, *optional*, defaults to `AnnotationFormat.COCO_DETECTION`):
        Data format of the annotations. One of "coco_detection" or "coco_panoptic".
    do_convert_annotations (`bool`, *optional*, defaults to `True`):
        Controls whether to convert the annotations to the format expected by the YOLOS model. Converts the
        bounding boxes to the format `(center_x, center_y, width, height)` and in the range `[0, 1]`.
        Can be overridden by the `do_convert_annotations` parameter in the `preprocess` method.
    return_segmentation_masks (`bool`, *optional*, defaults to `False`):
        Whether to return segmentation masks.
    annotations (`AnnotationType` or `list[AnnotationType]`, *optional*):
        Annotations to transform according to the padding that is applied to the images.
    masks_path (`str` or `pathlib.Path`, *optional*):
        Path to the directory containing the segmentation masks.
    """

    format: Union[str, AnnotationFormat]
    do_convert_annotations: bool
    return_segmentation_masks: bool
    annotations: Optional[Union[AnnotationType, list[AnnotationType]]]
    masks_path: Optional[Union[str, pathlib.Path]]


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


def get_size_with_aspect_ratio(
    image_size: tuple[int, int], size: int, max_size: Optional[int] = None, mod_size: int = 16
) -> tuple[int, int]:
    """
    Computes the output image size given the input image size and the desired output size with multiple of divisible_size.

    Args:
        image_size (`tuple[int, int]`):
            The input image size.
        size (`int`):
            The desired output size.
        max_size (`int`, *optional*):
            The maximum allowed output size.
        mod_size (`int`, *optional*):
            The size to make multiple of mod_size.
    """
    height, width = image_size
    raw_size = None
    if max_size is not None:
        min_original_size = float(min((height, width)))
        max_original_size = float(max((height, width)))
        if max_original_size / min_original_size * size > max_size:
            raw_size = max_size * min_original_size / max_original_size
            size = int(round(raw_size))

    if width < height:
        ow = size
        if max_size is not None and raw_size is not None:
            oh = int(raw_size * height / width)
        else:
            oh = int(size * height / width)
    elif (height <= width and height == size) or (width <= height and width == size):
        oh, ow = height, width
    else:
        oh = size
        if max_size is not None and raw_size is not None:
            ow = int(raw_size * width / height)
        else:
            ow = int(size * width / height)

    if mod_size is not None:
        ow_mod = np.mod(ow, mod_size)
        oh_mod = np.mod(oh, mod_size)
        ow = ow - ow_mod
        oh = oh - oh_mod

    return (oh, ow)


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
```

*Note: Showing first 200 lines of 1438 total lines. See original file for complete content.*

## High-Level Overview

This file `image_processing_yolos.py` is located at `src/transformers/models/yolos` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import pathlib`
- `from collections.abc import Iterable`
- `from typing import Any, Optional, Union`
- `import numpy`
- `from ...feature_extraction_utils import BatchFeature`
- `from ...image_processing_utils import BaseImageProcessor, get_size_dict`
- `from ...image_transforms import (`
- `from ...image_utils import (`
- `from ...processing_utils import ImagesKwargs`
- `from ...utils import (`
- `from ...utils.import_utils import requires`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`YolosImageProcessorKwargs`**: A class implementing specific functionality
- **`YolosImageProcessor`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`get_max_height_width()`**: Function providing specific functionality
- **`get_size_with_aspect_ratio()`**: Function providing specific functionality
- **`get_image_size_for_max_height_width()`**: Function providing specific functionality
- **`get_resize_output_image_size()`**: Function providing specific functionality
- **`safe_squeeze()`**: Function providing specific functionality
- **`normalize_annotation()`**: Function providing specific functionality
- **`max_across_indices()`**: Function providing specific functionality
- **`make_pixel_mask()`**: Function providing specific functionality
- **`convert_coco_poly_to_mask()`**: Function providing specific functionality
- **`prepare_coco_detection_annotation()`**: Function providing specific functionality
- **`masks_to_boxes()`**: Function providing specific functionality
- **`prepare_coco_panoptic_annotation()`**: Function providing specific functionality
- **`get_segmentation_image()`**: Function providing specific functionality
- **`get_mask_area()`**: Function providing specific functionality
- **`score_labels_from_class_probabilities()`**: Function providing specific functionality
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
from src.transformers.models.yolos.image_processing_yolos import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/yolos/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 1,438
- **File Size**: 63,821 bytes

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
4. Verify code coverage with: `pytest --cov=image_processing_yolos`

## Related Files

- See `src/transformers/models/yolos/index.md` for an index of related files in this folder
- See `src/transformers/models/yolos/doc.md` for folder-level documentation
- See `src/transformers/models/yolos/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`image_processing_yolos.py_kw.md`](./image_processing_yolos.py_kw.md)
- **Original source**: `../../src/transformers/models/yolos/image_processing_yolos.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
