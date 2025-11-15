# Keywords: object_detection.py

**File**: `src/transformers/pipelines/object_detection.py`
**Keywords extracted**: 47

---

## Keyword Index

### `AutoModelForObjectDetection`

Occurrences: 1

Context: ...     """     Object detection pipeline using any `AutoModelForObjectDetection`. This pipeline predicts bounding boxes of object...

[View in documentation](object_detection.py_docs.md)

### `ForObjectDetectionModel`

Occurrences: 1

Context: ...ld]         else:             # This is a regular ForObjectDetectionModel             raw_annotations = self.image_processo...

[View in documentation](object_detection.py_docs.md)

### `Image`

Occurrences: 7

Context: ...MES,     )  if TYPE_CHECKING:     from PIL import Image  logger = logging.get_logger(__name__)   @add_end...

[View in documentation](object_detection.py_docs.md)

### `IntTensor`

Occurrences: 1

Context: ...age, timeout=timeout)         target_size = torch.IntTensor([[image.height, image.width]])         inputs = s...

[View in documentation](object_detection.py_docs.md)

### `ObjectDetectionPipeline`

Occurrences: 1

Context: ...peline_init_args(has_image_processor=True)) class ObjectDetectionPipeline(Pipeline):     """     Object detection pipeline ...

[View in documentation](object_detection.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...ble, logging, requires_backends from .base import Pipeline, build_pipeline_init_args   if is_vision_availabl...

[View in documentation](object_detection.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...from typing import TYPE_CHECKING, Any, Union, overload  from ..utils import add_en...

[View in documentation](object_detection.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...ms, {}, postprocess_kwargs      @overload     def __call__(self, image: Union[str, "Image.Image"], *args: An...

[View in documentation](object_detection.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...actor = False     _load_tokenizer = None      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](object_detection.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...ze"] = target_size         return inputs      def _forward(self, model_inputs):         target_size = model_...

[View in documentation](object_detection.py_docs.md)

### `_get_bounding_box`

Occurrences: 3

Context: ...ef unnormalize(bbox):                 return self._get_bounding_box(                     torch.Tensor(               ...

[View in documentation](object_detection.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...)         self.check_model_type(mapping)      def _sanitize_parameters(self, **kwargs):         preprocess_params = {}  ...

[View in documentation](object_detection.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...ECKING, Any, Union, overload  from ..utils import add_end_docstrings, is_torch_available, is_vision_available, logging...

[View in documentation](object_detection.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...ng, requires_backends from .base import Pipeline, build_pipeline_init_args   if is_vision_available():     from ..image_util...

[View in documentation](object_detection.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ..._TOKEN_CLASSIFICATION_MAPPING_NAMES)         self.check_model_type(mapping)      def _sanitize_parameters(self, **kw...

[View in documentation](object_detection.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...KING:     from PIL import Image  logger = logging.get_logger(__name__)   @add_end_docstrings(build_pipeline_in...

[View in documentation](object_detection.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ..._)   @add_end_docstrings(build_pipeline_init_args(has_image_processor=True)) class ObjectDetectionPipeline(Pipeline):  ...

[View in documentation](object_detection.py_docs.md)

### `image_dummy`

Occurrences: 1

Context: ... detector("https://huggingface.co/datasets/Narsil/image_dummy/raw/main/parrots.png")     [{'score': 0.997, 'lab...

[View in documentation](object_detection.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...mage.height, image.width]])         inputs = self.image_processor(images=[image], return_tensors="pt")         inpu...

[View in documentation](object_detection.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ..._init_args   if is_vision_available():     from ..image_utils import load_image   if is_torch_available():     ...

[View in documentation](object_detection.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...overload  from ..utils import add_end_docstrings, is_torch_available, is_vision_available, logging, requires_backends ...

[View in documentation](object_detection.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ls import add_end_docstrings, is_torch_available, is_vision_available, logging, requires_backends from .base import Pip...

[View in documentation](object_detection.py_docs.md)

### `label`

Occurrences: 9

Context: ...mmy/raw/main/parrots.png")     [{'score': 0.997, 'label': 'bird', 'box': {'xmin': 69, 'ymin': 171, 'xmax'...

[View in documentation](object_detection.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...vision_available():     from ..image_utils import load_image   if is_torch_available():     import torch      ...

[View in documentation](object_detection.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ize         return inputs      def _forward(self, model_inputs):         target_size = model_inputs.pop("target_...

[View in documentation](object_detection.py_docs.md)

### `model_outputs`

Occurrences: 8

Context: ...     outputs = self.model(**model_inputs)         model_outputs = outputs.__class__({"target_size": target_size, ...

[View in documentation](object_detection.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...lable():     import torch      from ..models.auto.modeling_auto import (         MODEL_FOR_OBJECT_DETECTION_MAPPI...

[View in documentation](object_detection.py_docs.md)

### `pipeline`

Occurrences: 10

Context: ...nPipeline(Pipeline):     """     Object detection pipeline using any `AutoModelForObjectDetection`. This pip...

[View in documentation](object_detection.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This object detection pipeline can currentl...

[View in documentation](object_detection.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...           raw_annotations = self.image_processor.post_process_object_detection(model_outputs, threshold, target_size)           ...

[View in documentation](object_detection.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...uts["bbox"]         return model_outputs      def postprocess(self, model_outputs, threshold=0.5):         targ...

[View in documentation](object_detection.py_docs.md)

### `postprocess_kwargs`

Occurrences: 3

Context: ...ess_params["timeout"] = kwargs["timeout"]         postprocess_kwargs = {}         if "threshold" in kwargs:           ...

[View in documentation](object_detection.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...return super().__call__(*args, **kwargs)      def preprocess(self, image, timeout=None):         image = load_...

[View in documentation](object_detection.py_docs.md)

### `preprocess_params`

Occurrences: 3

Context: ...def _sanitize_parameters(self, **kwargs):         preprocess_params = {}         if "timeout" in kwargs:             ...

[View in documentation](object_detection.py_docs.md)

### `raw_annotation`

Occurrences: 10

Context: ...odel_outputs, threshold, target_size)             raw_annotation = raw_annotations[0]             scores = raw_ann...

[View in documentation](object_detection.py_docs.md)

### `raw_annotations`

Occurrences: 2

Context: ... is a regular ForObjectDetectionModel             raw_annotations = self.image_processor.post_process_object_detect...

[View in documentation](object_detection.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...is_torch_available, is_vision_available, logging, requires_backends from .base import Pipeline, build_pipeline_init_a...

[View in documentation](object_detection.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...    inputs = self.image_processor(images=[image], return_tensors="pt")         inputs = inputs.to(self.dtype)     ...

[View in documentation](object_detection.py_docs.md)

### `target_size`

Occurrences: 11

Context: ...mage = load_image(image, timeout=timeout)         target_size = torch.IntTensor([[image.height, image.width]]) ...

[View in documentation](object_detection.py_docs.md)

### `torch`

Occurrences: 5

Context: ... load_image   if is_torch_available():     import torch      from ..models.auto.modeling_auto import (   ...

[View in documentation](object_detection.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...lasses.      Example:      ```python     >>> from transformers import pipeline      >>> detector = pipeline(mode...

[View in documentation](object_detection.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import TYPE_CHECKING, Any, Union, overload  from ...

[View in documentation](object_detection.py_docs.md)

### `unnormalize`

Occurrences: 2

Context: ... width = target_size[0].tolist()              def unnormalize(bbox):                 return self._get_bounding_...

[View in documentation](object_detection.py_docs.md)

