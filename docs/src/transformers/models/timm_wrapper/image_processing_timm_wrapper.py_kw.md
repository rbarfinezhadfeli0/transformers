# Keywords: image_processing_timm_wrapper.py

**File**: `src/transformers/models/timm_wrapper/image_processing_timm_wrapper.py`
**Keywords extracted**: 48

---

## Keyword Index

### `BaseImageProcessor`

Occurrences: 2

Context: ...port torch  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import to_...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...image_processing_utils import BaseImageProcessor, BatchFeature from ...image_transforms import to_pil_image from...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `ImageInput`

Occurrences: 3

Context: ...ms import to_pil_image from ...image_utils import ImageInput, make_flat_list_of_images from ...utils import Te...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `MaybeToTensor`

Occurrences: 1

Context: ...e input can be a tensor. In later timm versions, `MaybeToTensor` is used         # which can handle both numpy ar...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `PathLike`

Occurrences: 1

Context: ...cls, pretrained_model_name_or_path: Union[str, os.PathLike], **kwargs     ) -> tuple[dict[str, Any], dict[st...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...ut, make_flat_list_of_images from ...utils import TensorType, logging, requires_backends from ...utils.import_...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `TimmWrapperImageProcessor`

Occurrences: 4

Context: ...(backends=("torch", "timm", "torchvision")) class TimmWrapperImageProcessor(BaseImageProcessor):     """     Wrapper class fo...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `ToTensor`

Occurrences: 2

Context: ...elf.data_config, is_training=True)          # If `ToTensor` is in the transforms, then the input should be n...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...     if return_tensors != "pt":             raise ValueError(f"return_tensors for TimmWrapperImageProcessor mu...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...""      main_input_name = "pixel_values"      def __init__(         self,         pretrained_cfg: dict[str, ...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `create_transform`

Occurrences: 2

Context: ...se=False)         self.val_transforms = timm.data.create_transform(**self.data_config, is_training=False)          #...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `data_config`

Occurrences: 3

Context: ...__init__(architecture=architecture)          self.data_config = timm.data.resolve_data_config(pretrained_cfg, m...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `get_image_processor_dict`

Occurrences: 2

Context: ...)         return output      @classmethod     def get_image_processor_dict(         cls, pretrained_model_name_or_path: Unio...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   @requires(backends=("torch", "timm", ...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...mport Any, Optional, Union  import torch  from ...image_processing_utils import BaseImageProcessor, BatchFeature from ...i...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `image_processor_filename`

Occurrences: 4

Context: ...processor dict for the model.         """         image_processor_filename = kwargs.pop("image_processor_filename", "config....

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...s import BaseImageProcessor, BatchFeature from ...image_transforms import to_pil_image from ...image_utils import Im...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...m ...image_transforms import to_pil_image from ...image_utils import ImageInput, make_flat_list_of_images from ...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...sorType, logging, requires_backends from ...utils.import_utils import is_timm_available, is_torch_available, req...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `is_timm_available`

Occurrences: 2

Context: ...quires_backends from ...utils.import_utils import is_timm_available, is_torch_available, requires   if is_timm_availa...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...m ...utils.import_utils import is_timm_available, is_torch_available, requires   if is_timm_available():     import ti...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `is_training`

Occurrences: 2

Context: ... = timm.data.create_transform(**self.data_config, is_training=False)          # useful for training, see exampl...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...me of the architecture of the model.     """      main_input_name = "pixel_values"      def __init__(         self,...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `make_flat_list_of_images`

Occurrences: 2

Context: ..._pil_image from ...image_utils import ImageInput, make_flat_list_of_images from ...utils import TensorType, logging, require...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...ure of the model.     """      main_input_name = "pixel_values"      def __init__(         self,         pretrai...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `preprocess`

Occurrences: 2

Context: ...e_processor_filename, **kwargs         )      def preprocess(         self,         images: ImageInput,       ...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `pretrained_cfg`

Occurrences: 3

Context: ...o be used within transformers.      Args:         pretrained_cfg (`dict[str, Any]`):             The configuration...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 2

Context: ...od     def get_image_processor_dict(         cls, pretrained_model_name_or_path: Union[str, os.PathLike], **kwargs     ) -> tuple...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ..._images from ...utils import TensorType, logging, requires_backends from ...utils.import_utils import is_timm_availab...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `resolve_data_config`

Occurrences: 1

Context: ...chitecture)          self.data_config = timm.data.resolve_data_config(pretrained_cfg, model=None, verbose=False)       ...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...        self,         images: ImageInput,         return_tensors: Optional[Union[str, TensorType]] = "pt",     ) -...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `run_image_classification`

Occurrences: 1

Context: ...aining, see examples/pytorch/image-classification/run_image_classification.py         self.train_transforms = timm.data.crea...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...s": images}, tensor_type=return_tensors)      def save_pretrained(self, *args, **kwargs):         # disable it to m...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...    return BatchFeature({"pixel_values": images}, tensor_type=return_tensors)      def save_pretrained(self, *a...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `timm`

Occurrences: 9

Context: ...le, requires   if is_timm_available():     import timm  if is_torch_available():     import torch   logg...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...self.val_transforms.transforms         )      def to_dict(self) -> dict[str, Any]:         """         Seri...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `to_pil_image`

Occurrences: 2

Context: ...sor, BatchFeature from ...image_transforms import to_pil_image from ...image_utils import ImageInput, make_flat_...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `torch`

Occurrences: 7

Context: ...s from typing import Any, Optional, Union  import torch  from ...image_processing_utils import BaseImageP...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `train_transforms`

Occurrences: 2

Context: ...fication/run_image_classification.py         self.train_transforms = timm.data.create_transform(**self.data_config, ...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `typing`

Occurrences: 1

Context: ... # limitations under the License.  import os from typing import Any, Optional, Union  import torch  from ....

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `val_transforms`

Occurrences: 5

Context: ...ined_cfg, model=None, verbose=False)         self.val_transforms = timm.data.create_transform(**self.data_config, ...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...int the same as in `timm` library.         logger.warning_once(             "The `save_pretrained` method is dis...

[View in documentation](image_processing_timm_wrapper.py_docs.md)

