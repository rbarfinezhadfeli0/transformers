# Keywords: depth_estimation.py

**File**: `src/transformers/pipelines/depth_estimation.py`
**Keywords extracted**: 45

---

## Keyword Index

### `AutoModelForDepthEstimation`

Occurrences: 1

Context: ...     """     Depth estimation pipeline using any `AutoModelForDepthEstimation`. This pipeline predicts the depth of an image.  ...

[View in documentation](depth_estimation.py_docs.md)

### `DepthEstimationPipeline`

Occurrences: 1

Context: ...peline_init_args(has_image_processor=True)) class DepthEstimationPipeline(Pipeline):     """     Depth estimation pipeline ...

[View in documentation](depth_estimation.py_docs.md)

### `Image`

Occurrences: 14

Context: ...s   if is_vision_available():     from PIL import Image      from ..image_utils import load_image  if is_...

[View in documentation](depth_estimation.py_docs.md)

### `LiheYoung`

Occurrences: 1

Context: ...imator = pipeline(task="depth-estimation", model="LiheYoung/depth-anything-base-hf")     >>> output = depth_e...

[View in documentation](depth_estimation.py_docs.md)

### `MODEL_FOR_DEPTH_ESTIMATION_MAPPING_NAMES`

Occurrences: 2

Context: ...le():     from ..models.auto.modeling_auto import MODEL_FOR_DEPTH_ESTIMATION_MAPPING_NAMES  logger = logging.get_logger(__name__)   @add_end...

[View in documentation](depth_estimation.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...gging,     requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_availabl...

[View in documentation](depth_estimation.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...es")         if inputs is None:             raise ValueError("Cannot call the depth-estimation pipeline withou...

[View in documentation](depth_estimation.py_docs.md)

### `ZoeDepth`

Occurrences: 1

Context: ...ts,             # this acts as `source_sizes` for ZoeDepth and as `target_sizes` for the rest of the models ...

[View in documentation](depth_estimation.py_docs.md)

### `__call__`

Occurrences: 4

Context: ..._ESTIMATION_MAPPING_NAMES)      @overload     def __call__(self, inputs: Union[str, "Image.Image"], **kwargs...

[View in documentation](depth_estimation.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ctor = False     _load_tokenizer = False      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](depth_estimation.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...e.size[::-1]         return model_inputs      def _forward(self, model_inputs):         target_size = model_...

[View in documentation](depth_estimation.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...eturn super().__call__(inputs, **kwargs)      def _sanitize_parameters(self, timeout=None, parameters=None, **kwargs):  ...

[View in documentation](depth_estimation.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...t Any, Union, overload  from ..utils import (     add_end_docstrings,     is_torch_available,     is_vision_available,...

[View in documentation](depth_estimation.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ... requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_available():     from PIL import I...

[View in documentation](depth_estimation.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...   requires_backends(self, "vision")         self.check_model_type(MODEL_FOR_DEPTH_ESTIMATION_MAPPING_NAMES)      @o...

[View in documentation](depth_estimation.py_docs.md)

### `depth_estimator`

Occurrences: 2

Context: ...   >>> from transformers import pipeline      >>> depth_estimator = pipeline(task="depth-estimation", model="LiheYo...

[View in documentation](depth_estimation.py_docs.md)

### `formatted_outputs`

Occurrences: 4

Context: ...model_outputs["target_size"]],         )          formatted_outputs = []         for output in outputs:             d...

[View in documentation](depth_estimation.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._DEPTH_ESTIMATION_MAPPING_NAMES  logger = logging.get_logger(__name__)   @add_end_docstrings(build_pipeline_in...

[View in documentation](depth_estimation.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ..._)   @add_end_docstrings(build_pipeline_init_args(has_image_processor=True)) class DepthEstimationPipeline(Pipeline):  ...

[View in documentation](depth_estimation.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...image(image, timeout)         model_inputs = self.image_processor(images=image, return_tensors="pt")         model_...

[View in documentation](depth_estimation.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...vailable():     from PIL import Image      from ..image_utils import load_image  if is_torch_available():     f...

[View in documentation](depth_estimation.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...from ..utils import (     add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requir...

[View in documentation](depth_estimation.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...  add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requires_backends, ) from .base...

[View in documentation](depth_estimation.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_image  if is_torch_available():     from ..models.auto....

[View in documentation](depth_estimation.py_docs.md)

### `model_inputs`

Occurrences: 8

Context: ...       image = load_image(image, timeout)         model_inputs = self.image_processor(images=image, return_tenso...

[View in documentation](depth_estimation.py_docs.md)

### `model_outputs`

Occurrences: 7

Context: ...et_size = model_inputs.pop("target_size")         model_outputs = self.model(**model_inputs)         model_output...

[View in documentation](depth_estimation.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...  if is_torch_available():     from ..models.auto.modeling_auto import MODEL_FOR_DEPTH_ESTIMATION_MAPPING_NAMES  ...

[View in documentation](depth_estimation.py_docs.md)

### `pipeline`

Occurrences: 13

Context: ...nPipeline(Pipeline):     """     Depth estimation pipeline using any `AutoModelForDepthEstimation`. This pip...

[View in documentation](depth_estimation.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)       This depth estimation pipeline can current...

[View in documentation](depth_estimation.py_docs.md)

### `post_process_depth_estimation`

Occurrences: 1

Context: ..._outputs):         outputs = self.image_processor.post_process_depth_estimation(             model_outputs,             # this ac...

[View in documentation](depth_estimation.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...target_size         return model_outputs      def postprocess(self, model_outputs):         outputs = self.imag...

[View in documentation](depth_estimation.py_docs.md)

### `predicted_depth`

Occurrences: 5

Context: ...xpressed in meters for each pixel     >>> output["predicted_depth"].shape     torch.Size([1, 384, 384])     ```    ...

[View in documentation](depth_estimation.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...        return preprocess_params, {}, {}      def preprocess(self, image, timeout=None):         image = load_...

[View in documentation](depth_estimation.py_docs.md)

### `preprocess_params`

Occurrences: 4

Context: ...timeout=None, parameters=None, **kwargs):         preprocess_params = {}         if timeout is not None:             ...

[View in documentation](depth_estimation.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ilable,     is_vision_available,     logging,     requires_backends, ) from .base import Pipeline, build_pipeline_ini...

[View in documentation](depth_estimation.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...model_inputs = self.image_processor(images=image, return_tensors="pt")         model_inputs = model_inputs.to(self...

[View in documentation](depth_estimation.py_docs.md)

### `source_sizes`

Occurrences: 1

Context: ...       model_outputs,             # this acts as `source_sizes` for ZoeDepth and as `target_sizes` for the rest ...

[View in documentation](depth_estimation.py_docs.md)

### `target_size`

Occurrences: 7

Context: ...model_inputs.to(self.dtype)         model_inputs["target_size"] = image.size[::-1]         return model_inputs ...

[View in documentation](depth_estimation.py_docs.md)

### `target_sizes`

Occurrences: 2

Context: ... this acts as `source_sizes` for ZoeDepth and as `target_sizes` for the rest of the models so do *not*          ...

[View in documentation](depth_estimation.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... image.      Example:      ```python     >>> from transformers import pipeline      >>> depth_estimator = pipeli...

[View in documentation](depth_estimation.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Any, Union, overload  from ..utils import ...

[View in documentation](depth_estimation.py_docs.md)

