# Keywords: processing_samhq.py

**File**: `src/transformers/models/sam_hq/processing_samhq.py`
**Keywords extracted**: 70

---

## Keyword Index

### `BatchEncoding`

Occurrences: 2

Context: ...in, Unpack from ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils impor...

[View in documentation](processing_samhq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_samhq.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...n  import numpy as np  from ...image_utils import ImageInput from ...processing_utils import ImagesKwargs, Pro...

[View in documentation](processing_samhq.py_docs.md)

### `ImagesKwargs`

Occurrences: 2

Context: ...import ImageInput from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin, Unpack from .....

[View in documentation](processing_samhq.py_docs.md)

### `NestedList`

Occurrences: 5

Context: ...able   if is_torch_available():     import torch  NestedList = list[Union[Optional[float | int], "NestedList"]...

[View in documentation](processing_samhq.py_docs.md)

### `Optional`

Occurrences: 10

Context: ..."""  from copy import deepcopy from typing import Optional, Union  import numpy as np  from ...image_utils i...

[View in documentation](processing_samhq.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ... ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils import is_torch_availabl...

[View in documentation](processing_samhq.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...put from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_samhq.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...sing_utils import ImagesKwargs, ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Ba...

[View in documentation](processing_samhq.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rs: The type of tensors to return (e.g., "pt" for PyTorch tensors)         Returns:             The convert...

[View in documentation](processing_samhq.py_docs.md)

### `SamHQImagesKwargs`

Occurrences: 2

Context: ...ion[Optional[float | int], "NestedList"]]   class SamHQImagesKwargs(ImagesKwargs, total=False):     segmentation_maps...

[View in documentation](processing_samhq.py_docs.md)

### `SamHQProcessor`

Occurrences: 3

Context: ... "point_pad_value": None,         }     }   class SamHQProcessor(ProcessorMixin):     r"""     Constructs a SAM HQ...

[View in documentation](processing_samhq.py_docs.md)

### `SamHQProcessorKwargs`

Occurrences: 3

Context: ...r, int]     mask_pad_size: dict[str, int]   class SamHQProcessorKwargs(ProcessingKwargs, total=False):     images_kwargs...

[View in documentation](processing_samhq.py_docs.md)

### `SamImageProcessor`

Occurrences: 5

Context: ...HQProcessor`] offers all the functionalities of [`SamImageProcessor`]. See the docstring of     [`~SamImageProcessor....

[View in documentation](processing_samhq.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...ils_base import BatchEncoding, PreTokenizedInput, TextInput from ...utils import is_torch_available   if is_t...

[View in documentation](processing_samhq.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...sattr(self, "image_processor"):             raise ValueError("image_processor was not properly initialized")  ...

[View in documentation](processing_samhq.py_docs.md)

### `__call__`

Occurrences: 3

Context: ...`]. See the docstring of     [`~SamImageProcessor.__call__`] for more information.      Args:         image_...

[View in documentation](processing_samhq.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e processor is a required input.     """      def __init__(self, image_processor):         super().__init__(...

[View in documentation](processing_samhq.py_docs.md)

### `_check_and_preprocess_points`

Occurrences: 2

Context: ...   input_points, input_labels, input_boxes = self._check_and_preprocess_points(             input_points=input_points,          ...

[View in documentation](processing_samhq.py_docs.md)

### `_normalize_and_convert`

Occurrences: 2

Context: ...       )          encoding_image_processor = self._normalize_and_convert(             encoding_image_processor,           ...

[View in documentation](processing_samhq.py_docs.md)

### `_normalize_batch_coordinates`

Occurrences: 3

Context: ...ints is not None:             input_points = self._normalize_batch_coordinates(input_points, original_sizes)              if not...

[View in documentation](processing_samhq.py_docs.md)

### `_normalize_coordinates`

Occurrences: 3

Context: ...       return input_points, input_labels      def _normalize_coordinates(         self, target_size: int, coords: np.ndarr...

[View in documentation](processing_samhq.py_docs.md)

### `_pad_points_and_labels`

Occurrences: 2

Context: ...                input_points, input_labels = self._pad_points_and_labels(                         input_points, input_labe...

[View in documentation](processing_samhq.py_docs.md)

### `_preprocess_input`

Occurrences: 4

Context: ...ds.reshape(-1, 4)          return coords      def _preprocess_input(self, inputs, error_message, expected_nesting=1, ...

[View in documentation](processing_samhq.py_docs.md)

### `_to_tensor`

Occurrences: 4

Context: ...   encoding_image_processor["input_boxes"] = self._to_tensor(input_boxes, 3, return_tensors)         if input_...

[View in documentation](processing_samhq.py_docs.md)

### `copy`

Occurrences: 2

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](processing_samhq.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ... Processor class for SAMHQ. """  from copy import deepcopy from typing import Optional, Union  import numpy ...

[View in documentation](processing_samhq.py_docs.md)

### `encoding_image_processor`

Occurrences: 10

Context: ...images_kwargs"].pop("input_boxes", None)          encoding_image_processor = self.image_processor(             images,      ...

[View in documentation](processing_samhq.py_docs.md)

### `error_message`

Occurrences: 3

Context: ...n coords      def _preprocess_input(self, inputs, error_message, expected_nesting=1, dtype=None):         """    ...

[View in documentation](processing_samhq.py_docs.md)

### `expected_nb_points`

Occurrences: 3

Context: ...umber of points in the batch.         """         expected_nb_points = max(point.shape[0] for point in input_points)  ...

[View in documentation](processing_samhq.py_docs.md)

### `expected_nesting`

Occurrences: 4

Context: ...ef _preprocess_input(self, inputs, error_message, expected_nesting=1, dtype=None):         """         Preprocess in...

[View in documentation](processing_samhq.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ...return_tensors == "pt":             array = torch.from_numpy(array)             return array.unsqueeze(1) if a...

[View in documentation](processing_samhq.py_docs.md)

### `image_processor`

Occurrences: 13

Context: ...call__`] for more information.      Args:         image_processor (`SamImageProcessor`):             An instance of...

[View in documentation](processing_samhq.py_docs.md)

### `image_processor_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         image_processor_input_names = self.image_processor.model_input_names         ...

[View in documentation](processing_samhq.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...image_utils import ImageInput from ...processing_utils import...

[View in documentation](processing_samhq.py_docs.md)

### `images_kwargs`

Occurrences: 8

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     images_kwargs: SamHQImagesKwargs     _defaults = {         "ima...

[View in documentation](processing_samhq.py_docs.md)

### `input_boxes`

Occurrences: 21

Context: ...dList]     input_labels: Optional[NestedList]     input_boxes: Optional[NestedList]     point_pad_value: Option...

[View in documentation](processing_samhq.py_docs.md)

### `input_labels`

Occurrences: 26

Context: ...Input]     input_points: Optional[NestedList]     input_labels: Optional[NestedList]     input_boxes: Optional[N...

[View in documentation](processing_samhq.py_docs.md)

### `input_points`

Occurrences: 30

Context: ...:     segmentation_maps: Optional[ImageInput]     input_points: Optional[NestedList]     input_labels: Optional[...

[View in documentation](processing_samhq.py_docs.md)

### `is_bounding_box`

Occurrences: 10

Context: ...ze_batch_coordinates(input_boxes, original_sizes, is_bounding_box=True)             input_boxes = np.array(input_bo...

[View in documentation](processing_samhq.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import is_torch_available   if is_torch_available():     import torch  Nest...

[View in documentation](processing_samhq.py_docs.md)

### `longest_edge`

Occurrences: 2

Context: ...    self.target_size = self.image_processor.size["longest_edge"]      def __call__(         self,         images...

[View in documentation](processing_samhq.py_docs.md)

### `mask_pad_size`

Occurrences: 1

Context: ...: Optional[int]     mask_size: dict[str, int]     mask_pad_size: dict[str, int]   class SamHQProcessorKwargs(Proc...

[View in documentation](processing_samhq.py_docs.md)

### `mask_size`

Occurrences: 1

Context: ...estedList]     point_pad_value: Optional[int]     mask_size: dict[str, int]     mask_pad_size: dict[str, int]...

[View in documentation](processing_samhq.py_docs.md)

### `min_dim`

Occurrences: 3

Context: ...*args, **kwargs)      def _to_tensor(self, array, min_dim, return_tensors):         """         Convert num...

[View in documentation](processing_samhq.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ... input_labels, input_boxes      @property     def model_input_names(self):         image_processor_input_names = self...

[View in documentation](processing_samhq.py_docs.md)

### `new_h`

Occurrences: 2

Context: ... """         old_h, old_w = original_size         new_h, new_w = self.image_processor._get_preprocess_sha...

[View in documentation](processing_samhq.py_docs.md)

### `new_w`

Occurrences: 2

Context: ...      old_h, old_w = original_size         new_h, new_w = self.image_processor._get_preprocess_shape(orig...

[View in documentation](processing_samhq.py_docs.md)

### `numpy`

Occurrences: 13

Context: ...epcopy from typing import Optional, Union  import numpy as np  from ...image_utils import ImageInput from...

[View in documentation](processing_samhq.py_docs.md)

### `old_h`

Occurrences: 2

Context: ...l image size in (H,W) format.         """         old_h, old_w = original_size         new_h, new_w = sel...

[View in documentation](processing_samhq.py_docs.md)

### `old_w`

Occurrences: 2

Context: ... size in (H,W) format.         """         old_h, old_w = original_size         new_h, new_w = self.image...

[View in documentation](processing_samhq.py_docs.md)

### `original_size`

Occurrences: 3

Context: ...      self, target_size: int, coords: np.ndarray, original_size, is_bounding_box=False     ) -> np.ndarray:      ...

[View in documentation](processing_samhq.py_docs.md)

### `original_sizes`

Occurrences: 15

Context: ...utput_kwargs["images_kwargs"],         )          original_sizes = encoding_image_processor["original_sizes"]     ...

[View in documentation](processing_samhq.py_docs.md)

### `output_kwargs`

Occurrences: 7

Context: ...e model if they are provided.         """         output_kwargs = self._merge_kwargs(             SamHQProcessorK...

[View in documentation](processing_samhq.py_docs.md)

### `point_pad_value`

Occurrences: 9

Context: ...edList]     input_boxes: Optional[NestedList]     point_pad_value: Optional[int]     mask_size: dict[str, int]     ...

[View in documentation](processing_samhq.py_docs.md)

### `post_process_masks`

Occurrences: 2

Context: ...riginal_sizes", "reshaped_input_sizes"])      def post_process_masks(self, *args, **kwargs):         return self.image...

[View in documentation](processing_samhq.py_docs.md)

### `processed_input_points`

Occurrences: 3

Context: ...point.shape[0] for point in input_points)         processed_input_points = []         for i, point in enumerate(input_poin...

[View in documentation](processing_samhq.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...np  from ...image_utils import ImageInput from ...processing_utils import ImagesKwargs, ProcessingKwargs, ProcessorM...

[View in documentation](processing_samhq.py_docs.md)

### `reshaped_input_sizes`

Occurrences: 1

Context: ...image_processor_input_names + ["original_sizes", "reshaped_input_sizes"])      def post_process_masks(self, *args, **kwa...

[View in documentation](processing_samhq.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...             input_boxes=input_boxes,             return_tensors=output_kwargs["images_kwargs"].get("return_tensor...

[View in documentation](processing_samhq.py_docs.md)

### `segmentation_maps`

Occurrences: 1

Context: ...SamHQImagesKwargs(ImagesKwargs, total=False):     segmentation_maps: Optional[ImageInput]     input_points: Optional[...

[View in documentation](processing_samhq.py_docs.md)

### `target_size`

Occurrences: 5

Context: ...r("image_processor.size is not set")         self.target_size = self.image_processor.size["longest_edge"]      ...

[View in documentation](processing_samhq.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import BatchEncoding, PreTokenizedInput, TextInpu...

[View in documentation](processing_samhq.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...gs(             SamHQProcessorKwargs,             tokenizer_init_kwargs={},             **kwargs,         )          inpu...

[View in documentation](processing_samhq.py_docs.md)

### `torch`

Occurrences: 5

Context: ...h_available   if is_torch_available():     import torch  NestedList = list[Union[Optional[float | int], "...

[View in documentation](processing_samhq.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ss for SAMHQ. """  from copy import deepcopy from typing import Optional, Union  import numpy as np  from ...

[View in documentation](processing_samhq.py_docs.md)

