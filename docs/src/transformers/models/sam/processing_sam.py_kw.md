# Keywords: processing_sam.py

**File**: `src/transformers/models/sam/processing_sam.py`
**Keywords extracted**: 64

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ...essorMixin from ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils impor...

[View in documentation](processing_sam.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_sam.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...n  import numpy as np  from ...image_utils import ImageInput from ...processing_utils import ImagesKwargs, Pro...

[View in documentation](processing_sam.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin from ...tokeniz...

[View in documentation](processing_sam.py_docs.md)

### `NestedList`

Occurrences: 5

Context: ...able   if is_torch_available():     import torch  NestedList = list[Union[Optional[float | int], "NestedList"]...

[View in documentation](processing_sam.py_docs.md)

### `Optional`

Occurrences: 9

Context: ..."""  from copy import deepcopy from typing import Optional, Union  import numpy as np  from ...image_utils i...

[View in documentation](processing_sam.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ... ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils import is_torch_availabl...

[View in documentation](processing_sam.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...put from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin from ...tokenization_utils_base i...

[View in documentation](processing_sam.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...sing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin from ...tokenization_utils_base import BatchEncod...

[View in documentation](processing_sam.py_docs.md)

### `SamImageProcessor`

Occurrences: 5

Context: ...amProcessor`] offers all the functionalities of [`SamImageProcessor`]. See the docstring of     [`~SamImageProcessor....

[View in documentation](processing_sam.py_docs.md)

### `SamImagesKwargs`

Occurrences: 2

Context: ...ion[Optional[float | int], "NestedList"]]   class SamImagesKwargs(ImagesKwargs, total=False):     segmentation_maps...

[View in documentation](processing_sam.py_docs.md)

### `SamProcessor`

Occurrences: 3

Context: ...  "point_pad_value": -10,         }     }   class SamProcessor(ProcessorMixin):     r"""     Constructs a SAM pr...

[View in documentation](processing_sam.py_docs.md)

### `SamProcessorKwargs`

Occurrences: 2

Context: ...r, int]     mask_pad_size: dict[str, int]   class SamProcessorKwargs(ProcessingKwargs, total=False):     images_kwargs...

[View in documentation](processing_sam.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...ils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils import is_torch_available   if is_t...

[View in documentation](processing_sam.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...nce(input_points[0], list):                 raise ValueError("Input points must be a list of list of floating ...

[View in documentation](processing_sam.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...`]. See the docstring of     [`~SamImageProcessor.__call__`] for more information.      Args:         image_...

[View in documentation](processing_sam.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e processor is a required input.     """      def __init__(self, image_processor):         super().__init__(...

[View in documentation](processing_sam.py_docs.md)

### `_check_and_preprocess_points`

Occurrences: 2

Context: ...   input_points, input_labels, input_boxes = self._check_and_preprocess_points(             input_points=input_points,          ...

[View in documentation](processing_sam.py_docs.md)

### `_normalize_and_convert`

Occurrences: 2

Context: ...       )          encoding_image_processor = self._normalize_and_convert(             encoding_image_processor,           ...

[View in documentation](processing_sam.py_docs.md)

### `_normalize_coordinates`

Occurrences: 5

Context: ...        input_points = [                     self._normalize_coordinates(self.target_size, point, original_sizes[0]) for p...

[View in documentation](processing_sam.py_docs.md)

### `_pad_points_and_labels`

Occurrences: 2

Context: ...                input_points, input_labels = self._pad_points_and_labels(                         input_points, input_labe...

[View in documentation](processing_sam.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](processing_sam.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ..."" Processor class for SAM. """  from copy import deepcopy from typing import Optional, Union  import numpy ...

[View in documentation](processing_sam.py_docs.md)

### `encoding_image_processor`

Occurrences: 10

Context: ...es_kwargs"].pop("point_pad_value", None)          encoding_image_processor = self.image_processor(             images,      ...

[View in documentation](processing_sam.py_docs.md)

### `expected_nb_points`

Occurrences: 3

Context: ...umber of points in the batch.         """         expected_nb_points = max(point.shape[0] for point in input_points)  ...

[View in documentation](processing_sam.py_docs.md)

### `from_numpy`

Occurrences: 3

Context: ...sors == "pt":                 input_boxes = torch.from_numpy(input_boxes)                 # boxes batch size o...

[View in documentation](processing_sam.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...call__`] for more information.      Args:         image_processor (`SamImageProcessor`):             An instance of...

[View in documentation](processing_sam.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_sam.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_sam.py_docs.md)

### `images_kwargs`

Occurrences: 8

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     images_kwargs: SamImagesKwargs     _defaults = {         "image...

[View in documentation](processing_sam.py_docs.md)

### `input_boxes`

Occurrences: 38

Context: ...dList]     input_labels: Optional[NestedList]     input_boxes: Optional[NestedList]     point_pad_value: Option...

[View in documentation](processing_sam.py_docs.md)

### `input_labels`

Occurrences: 39

Context: ...Input]     input_points: Optional[NestedList]     input_labels: Optional[NestedList]     input_boxes: Optional[N...

[View in documentation](processing_sam.py_docs.md)

### `input_point`

Occurrences: 2

Context: ...ng points.")             input_points = [np.array(input_point) for input_point in input_points]         else:  ...

[View in documentation](processing_sam.py_docs.md)

### `input_points`

Occurrences: 46

Context: ...:     segmentation_maps: Optional[ImageInput]     input_points: Optional[NestedList]     input_labels: Optional[...

[View in documentation](processing_sam.py_docs.md)

### `is_bounding_box`

Occurrences: 5

Context: ...dinates(self.target_size, box, original_sizes[0], is_bounding_box=True)                     for box in input_boxes ...

[View in documentation](processing_sam.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import is_torch_available   if is_torch_available():     import torch  Nest...

[View in documentation](processing_sam.py_docs.md)

### `longest_edge`

Occurrences: 2

Context: ...    self.target_size = self.image_processor.size["longest_edge"]      def __call__(         self,         images...

[View in documentation](processing_sam.py_docs.md)

### `mask_pad_size`

Occurrences: 1

Context: ...: Optional[int]     mask_size: dict[str, int]     mask_pad_size: dict[str, int]   class SamProcessorKwargs(Proces...

[View in documentation](processing_sam.py_docs.md)

### `mask_size`

Occurrences: 1

Context: ...estedList]     point_pad_value: Optional[int]     mask_size: dict[str, int]     mask_pad_size: dict[str, int]...

[View in documentation](processing_sam.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ... input_labels, input_boxes      @property     def model_input_names(self):         image_processor_input_names = self...

[View in documentation](processing_sam.py_docs.md)

### `new_h`

Occurrences: 2

Context: ... """         old_h, old_w = original_size         new_h, new_w = self.image_processor._get_preprocess_sha...

[View in documentation](processing_sam.py_docs.md)

### `new_w`

Occurrences: 2

Context: ...      old_h, old_w = original_size         new_h, new_w = self.image_processor._get_preprocess_shape(orig...

[View in documentation](processing_sam.py_docs.md)

### `numpy`

Occurrences: 11

Context: ...epcopy from typing import Optional, Union  import numpy as np  from ...image_utils import ImageInput from...

[View in documentation](processing_sam.py_docs.md)

### `old_h`

Occurrences: 2

Context: ... image size in (H, W) format.         """         old_h, old_w = original_size         new_h, new_w = sel...

[View in documentation](processing_sam.py_docs.md)

### `old_w`

Occurrences: 2

Context: ...size in (H, W) format.         """         old_h, old_w = original_size         new_h, new_w = self.image...

[View in documentation](processing_sam.py_docs.md)

### `original_size`

Occurrences: 7

Context: ...f._normalize_coordinates(self.target_size, point, original_size)                     for point, original_size in ...

[View in documentation](processing_sam.py_docs.md)

### `original_sizes`

Occurrences: 14

Context: ...used in the forward but used nevertheless         original_sizes = encoding_image_processor["original_sizes"]     ...

[View in documentation](processing_sam.py_docs.md)

### `output_kwargs`

Occurrences: 7

Context: ...e model if they are provided.         """         output_kwargs = self._merge_kwargs(             SamProcessorKwa...

[View in documentation](processing_sam.py_docs.md)

### `point_pad_value`

Occurrences: 11

Context: ...edList]     input_boxes: Optional[NestedList]     point_pad_value: Optional[int]     mask_size: dict[str, int]     ...

[View in documentation](processing_sam.py_docs.md)

### `post_process_masks`

Occurrences: 2

Context: ...riginal_sizes", "reshaped_input_sizes"])      def post_process_masks(self, *args, **kwargs):         return self.image...

[View in documentation](processing_sam.py_docs.md)

### `processed_input_points`

Occurrences: 3

Context: ...point.shape[0] for point in input_points)         processed_input_points = []         for i, point in enumerate(input_poin...

[View in documentation](processing_sam.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...np  from ...image_utils import ImageInput from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorM...

[View in documentation](processing_sam.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 1

Context: ...image_processor_input_names + ["original_sizes", "reshaped_input_sizes"])      def post_process_masks(self, *args, **kwa...

[View in documentation](processing_sam.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...             input_boxes=input_boxes,             return_tensors=output_kwargs["images_kwargs"].get("return_tensor...

[View in documentation](processing_sam.py_docs.md)

### `segmentation_maps`

Occurrences: 1

Context: ...s SamImagesKwargs(ImagesKwargs, total=False):     segmentation_maps: Optional[ImageInput]     input_points: Optional[...

[View in documentation](processing_sam.py_docs.md)

### `target_size`

Occurrences: 7

Context: ...   super().__init__(image_processor)         self.target_size = self.image_processor.size["longest_edge"]      ...

[View in documentation](processing_sam.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...sKwargs, ProcessingKwargs, ProcessorMixin from ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInpu...

[View in documentation](processing_sam.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...args(             SamProcessorKwargs,             tokenizer_init_kwargs={},             **kwargs,         )         input...

[View in documentation](processing_sam.py_docs.md)

### `torch`

Occurrences: 5

Context: ...h_available   if is_torch_available():     import torch  NestedList = list[Union[Optional[float | int], "...

[View in documentation](processing_sam.py_docs.md)

### `typing`

Occurrences: 1

Context: ...lass for SAM. """  from copy import deepcopy from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_sam.py_docs.md)

