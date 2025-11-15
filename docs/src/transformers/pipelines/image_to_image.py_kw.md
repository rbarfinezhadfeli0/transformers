# Keywords: image_to_image.py

**File**: `src/transformers/pipelines/image_to_image.py`
**Keywords extracted**: 40

---

## Keyword Index

### `AutoModelForImageToImage`

Occurrences: 1

Context: ...):     """     Image to Image pipeline using any `AutoModelForImageToImage`. This pipeline generates an image based on a pre...

[View in documentation](image_to_image.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_to_image.py_docs.md)

### `Image`

Occurrences: 28

Context: ...s   if is_vision_available():     from PIL import Image      from ..image_utils import load_image  if is_...

[View in documentation](image_to_image.py_docs.md)

### `ImageToImagePipeline`

Occurrences: 1

Context: ...peline_init_args(has_image_processor=True)) class ImageToImagePipeline(Pipeline):     """     Image to Image pipeline us...

[View in documentation](image_to_image.py_docs.md)

### `MODEL_FOR_IMAGE_TO_IMAGE_MAPPING_NAMES`

Occurrences: 2

Context: ...le():     from ..models.auto.modeling_auto import MODEL_FOR_IMAGE_TO_IMAGE_MAPPING_NAMES  logger = logging.get_logger(__name__)   @add_end...

[View in documentation](image_to_image.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...gging,     requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_availabl...

[View in documentation](image_to_image.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...params, postprocess_params      @overload     def __call__(self, images: Union[str, "Image.Image"], **kwargs...

[View in documentation](image_to_image.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ctor = False     _load_tokenizer = False      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](image_to_image.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...eturn super().__call__(images, **kwargs)      def _forward(self, model_inputs):         model_outputs = self...

[View in documentation](image_to_image.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...(MODEL_FOR_IMAGE_TO_IMAGE_MAPPING_NAMES)      def _sanitize_parameters(self, **kwargs):         preprocess_params = {}  ...

[View in documentation](image_to_image.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...ad  import numpy as np  from ..utils import (     add_end_docstrings,     is_torch_available,     is_vision_available,...

[View in documentation](image_to_image.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ... requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_available():     from PIL import I...

[View in documentation](image_to_image.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...   requires_backends(self, "vision")         self.check_model_type(MODEL_FOR_IMAGE_TO_IMAGE_MAPPING_NAMES)      def ...

[View in documentation](image_to_image.py_docs.md)

### `forward_params`

Occurrences: 2

Context: ...rams = {}         postprocess_params = {}         forward_params = {}          if "timeout" in kwargs:            ...

[View in documentation](image_to_image.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...OR_IMAGE_TO_IMAGE_MAPPING_NAMES  logger = logging.get_logger(__name__)   @add_end_docstrings(build_pipeline_in...

[View in documentation](image_to_image.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ..._)   @add_end_docstrings(build_pipeline_init_args(has_image_processor=True)) class ImageToImagePipeline(Pipeline):     ...

[View in documentation](image_to_image.py_docs.md)

### `httpx`

Occurrences: 2

Context: ...thon     >>> from PIL import Image     >>> import httpx     >>> import io      >>> from transformers impo...

[View in documentation](image_to_image.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...age(image, timeout=timeout)         inputs = self.image_processor(images=[image], return_tensors="pt")         inpu...

[View in documentation](image_to_image.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...vailable():     from PIL import Image      from ..image_utils import load_image  if is_torch_available():     f...

[View in documentation](image_to_image.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...from ..utils import (     add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requir...

[View in documentation](image_to_image.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...  add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requires_backends, ) from .base...

[View in documentation](image_to_image.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_image  if is_torch_available():     from ..models.auto....

[View in documentation](image_to_image.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ..._call__(images, **kwargs)      def _forward(self, model_inputs):         model_outputs = self.model(**model_inpu...

[View in documentation](image_to_image.py_docs.md)

### `model_outputs`

Occurrences: 5

Context: ...s)      def _forward(self, model_inputs):         model_outputs = self.model(**model_inputs)         return model...

[View in documentation](image_to_image.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...  if is_torch_available():     from ..models.auto.modeling_auto import MODEL_FOR_IMAGE_TO_IMAGE_MAPPING_NAMES  lo...

[View in documentation](image_to_image.py_docs.md)

### `numpy`

Occurrences: 2

Context: .... from typing import Any, Union, overload  import numpy as np  from ..utils import (     add_end_docstrin...

[View in documentation](image_to_image.py_docs.md)

### `pipeline`

Occurrences: 8

Context: ...agePipeline(Pipeline):     """     Image to Image pipeline using any `AutoModelForImageToImage`. This pipeli...

[View in documentation](image_to_image.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...uts.to(self.dtype)         return inputs      def postprocess(self, model_outputs):         images = []        ...

[View in documentation](image_to_image.py_docs.md)

### `postprocess_params`

Occurrences: 2

Context: ...**kwargs):         preprocess_params = {}         postprocess_params = {}         forward_params = {}          if "tim...

[View in documentation](image_to_image.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...del_inputs)         return model_outputs      def preprocess(self, image, timeout=None):         image = load_...

[View in documentation](image_to_image.py_docs.md)

### `preprocess_params`

Occurrences: 3

Context: ...def _sanitize_parameters(self, **kwargs):         preprocess_params = {}         postprocess_params = {}         forw...

[View in documentation](image_to_image.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ilable,     is_vision_available,     logging,     requires_backends, ) from .base import Pipeline, build_pipeline_ini...

[View in documentation](image_to_image.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...    inputs = self.image_processor(images=[image], return_tensors="pt")         inputs = inputs.to(self.dtype)     ...

[View in documentation](image_to_image.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... >>> import httpx     >>> import io      >>> from transformers import pipeline      >>> upscaler = pipeline("ima...

[View in documentation](image_to_image.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Any, Union, overload  import numpy as np  ...

[View in documentation](image_to_image.py_docs.md)

### `upscaled_img`

Occurrences: 2

Context: ...tent))     >>> img = img.resize((64, 64))     >>> upscaled_img = upscaler(img)     >>> img.size     (64, 64)    ...

[View in documentation](image_to_image.py_docs.md)

