# Documentation for `src/transformers/models/grounding_dino/image_processing_grounding_dino.py`

## File Metadata

- **Full Path**: `src/transformers/models/grounding_dino/image_processing_grounding_dino.py`
- **File Size**: 68,921 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2024 The HuggingFace Inc. team. All rights reserved.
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
"""Image processor class for Deformable DETR."""

import io
import pathlib
from collections import defaultdict
from collections.abc import Iterable
from typing import TYPE_CHECKING, Any, Optional, Union

import numpy as np

from ...feature_extraction_utils import BatchFeature
from ...image_processing_utils import BaseImageProcessor, get_size_dict
from ...image_transforms import (
    PaddingMode,
    center_to_corners_format,
    corners_to_center_format,
    get_size_with_aspect_ratio,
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
    ExplicitEnum,
    TensorType,
    is_scipy_available,
    is_torch_available,
    is_torch_tensor,
    is_vision_available,
    logging,
)


if is_torch_available():
    import torch
    from torch import nn


if is_vision_available():
    import PIL

if is_scipy_available():
    import scipy.special
    import scipy.stats

if TYPE_CHECKING:
    from .modeling_grounding_dino import GroundingDinoObjectDetectionOutput


logger = logging.get_logger(__name__)  # pylint: disable=invalid-name

AnnotationType = dict[str, Union[int, str, list[dict]]]


class AnnotationFormat(ExplicitEnum):
    COCO_DETECTION = "coco_detection"
    COCO_PANOPTIC = "coco_panoptic"


SUPPORTED_ANNOTATION_FORMATS = (AnnotationFormat.COCO_DETECTION, AnnotationFormat.COCO_PANOPTIC)


class GroundingDinoImageProcessorKwargs(ImagesKwargs, total=False):
    r"""
    format (`str`, *optional*, defaults to `AnnotationFormat.COCO_DETECTION`):
        Data format of the annotations. One of "coco_detection" or "coco_panoptic".
    do_convert_annotations (`bool`, *optional*, defaults to `True`):
        Controls whether to convert the annotations to the format expected by the GROUNDING_DINO model. Converts the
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
```

*Note: Showing first 200 lines of 1526 total lines. See original file for complete content.*

## High-Level Overview

This file `image_processing_grounding_dino.py` is located at `src/transformers/models/grounding_dino` in the Hugging Face Transformers repository.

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
- `from typing import TYPE_CHECKING, Any, Optional, Union`
- `import numpy`
- `from ...feature_extraction_utils import BatchFeature`
- `from ...image_processing_utils import BaseImageProcessor, get_size_dict`
- `from ...image_transforms import (`
- `from ...image_utils import (`
- `from ...processing_utils import ImagesKwargs`
- `from ...utils import (`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`AnnotationFormat`**: A class implementing specific functionality
- **`GroundingDinoImageProcessorKwargs`**: A class implementing specific functionality
- **`GroundingDinoImageProcessor`**: A class implementing specific functionality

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
- **`_scale_boxes()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.models.grounding_dino.image_processing_grounding_dino import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/models/grounding_dino/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 1,526
- **File Size**: 68,921 bytes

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
4. Verify code coverage with: `pytest --cov=image_processing_grounding_dino`

## Related Files

- See `src/transformers/models/grounding_dino/index.md` for an index of related files in this folder
- See `src/transformers/models/grounding_dino/doc.md` for folder-level documentation
- See `src/transformers/models/grounding_dino/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`image_processing_grounding_dino.py_kw.md`](./image_processing_grounding_dino.py_kw.md)
- **Original source**: `../../src/transformers/models/grounding_dino/image_processing_grounding_dino.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
