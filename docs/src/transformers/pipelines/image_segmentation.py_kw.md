# Keywords: image_segmentation.py

**File**: `src/transformers/pipelines/image_segmentation.py`
**Keywords extracted**: 51

---

## Keyword Index

### `Image`

Occurrences: 18

Context: ...s   if is_vision_available():     from PIL import Image      from ..image_utils import load_image  if is_...

[View in documentation](image_segmentation.py_docs.md)

### `ImageSegmentationPipeline`

Occurrences: 1

Context: ...peline_init_args(has_image_processor=True)) class ImageSegmentationPipeline(Pipeline):     """     Image segmentation pipelin...

[View in documentation](image_segmentation.py_docs.md)

### `OneFormerConfig`

Occurrences: 1

Context: ...      if self.model.config.__class__.__name__ == "OneFormerConfig":             if subtask is None:                ...

[View in documentation](image_segmentation.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...ble, logging, requires_backends from .base import Pipeline, build_pipeline_init_args   if is_vision_availabl...

[View in documentation](image_segmentation.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...es")         if inputs is None:             raise ValueError("Cannot call the image-classification pipeline wi...

[View in documentation](image_segmentation.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...gs, {}, postprocess_kwargs      @overload     def __call__(self, inputs: Union[str, "Image.Image"], **kwargs...

[View in documentation](image_segmentation.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...# Oneformer uses it but no-one else does      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](image_segmentation.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...ze"] = target_size         return inputs      def _forward(self, model_inputs):         target_size = model_...

[View in documentation](image_segmentation.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...)         self.check_model_type(mapping)      def _sanitize_parameters(self, **kwargs):         preprocess_kwargs = {}  ...

[View in documentation](image_segmentation.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...overload  import numpy as np  from ..utils import add_end_docstrings, is_torch_available, is_vision_available, logging...

[View in documentation](image_segmentation.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...ng, requires_backends from .base import Pipeline, build_pipeline_init_args   if is_vision_available():     from PIL import I...

[View in documentation](image_segmentation.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...NIVERSAL_SEGMENTATION_MAPPING_NAMES)         self.check_model_type(mapping)      def _sanitize_parameters(self, **kw...

[View in documentation](image_segmentation.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...MENTATION_MAPPING_NAMES,     )   logger = logging.get_logger(__name__)   @add_end_docstrings(build_pipeline_in...

[View in documentation](image_segmentation.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ..._)   @add_end_docstrings(build_pipeline_init_args(has_image_processor=True)) class ImageSegmentationPipeline(Pipeline):...

[View in documentation](image_segmentation.py_docs.md)

### `image_dummy`

Occurrences: 1

Context: ...segmenter("https://huggingface.co/datasets/Narsil/image_dummy/raw/main/parrots.png")     >>> len(segments)     ...

[View in documentation](image_segmentation.py_docs.md)

### `image_processor`

Occurrences: 8

Context: ...ask_inputs": [subtask]}             inputs = self.image_processor(images=[image], return_tensors="pt", **kwargs)   ...

[View in documentation](image_segmentation.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...vailable():     from PIL import Image      from ..image_utils import load_image  if is_torch_available():     f...

[View in documentation](image_segmentation.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...              return_tensors="pt",             )["input_ids"]         else:             inputs = self.image_p...

[View in documentation](image_segmentation.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...py as np  from ..utils import add_end_docstrings, is_torch_available, is_vision_available, logging, requires_backends ...

[View in documentation](image_segmentation.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ls import add_end_docstrings, is_torch_available, is_vision_available, logging, requires_backends from .base import Pip...

[View in documentation](image_segmentation.py_docs.md)

### `label`

Occurrences: 15

Context: ...    >>> len(segments)     2      >>> segments[0]["label"]     'bird'      >>> segments[1]["label"]     'b...

[View in documentation](image_segmentation.py_docs.md)

### `label_id`

Occurrences: 1

Context: ...      label = self.model.config.id2label[segment["label_id"]]                 score = segment["score"]      ...

[View in documentation](image_segmentation.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_image  if is_torch_available():     from ..models.auto....

[View in documentation](image_segmentation.py_docs.md)

### `mask_threshold`

Occurrences: 7

Context: ...gs["threshold"] = kwargs["threshold"]         if "mask_threshold" in kwargs:             postprocess_kwargs["mask_...

[View in documentation](image_segmentation.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...  inputs["task_inputs"],                 padding="max_length",                 max_length=self.model.config.ta...

[View in documentation](image_segmentation.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...ize         return inputs      def _forward(self, model_inputs):         target_size = model_inputs.pop("target_...

[View in documentation](image_segmentation.py_docs.md)

### `model_outputs`

Occurrences: 8

Context: ...et_size = model_inputs.pop("target_size")         model_outputs = self.model(**model_inputs)         model_output...

[View in documentation](image_segmentation.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...  if is_torch_available():     from ..models.auto.modeling_auto import (         MODEL_FOR_IMAGE_SEGMENTATION_MAP...

[View in documentation](image_segmentation.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...from typing import Any, Union, overload  import numpy as np  from ..utils import add_end_docstrings, is...

[View in documentation](image_segmentation.py_docs.md)

### `overlap_mask_area_threshold`

Occurrences: 7

Context: ...hreshold"] = kwargs["mask_threshold"]         if "overlap_mask_area_threshold" in kwargs:             postprocess_kwargs["overl...

[View in documentation](image_segmentation.py_docs.md)

### `pipeline`

Occurrences: 10

Context: ...ipeline(Pipeline):     """     Image segmentation pipeline using any `AutoModelForXXXSegmentation`. This pip...

[View in documentation](image_segmentation.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 2

Context: ...stance", None} and hasattr(self.image_processor, "post_process_instance_segmentation"):             fn = self.image_processor.post_pro...

[View in documentation](image_segmentation.py_docs.md)

### `post_process_panoptic_segmentation`

Occurrences: 2

Context: ...noptic", None} and hasattr(self.image_processor, "post_process_panoptic_segmentation"):             fn = self.image_processor.post_pro...

[View in documentation](image_segmentation.py_docs.md)

### `post_process_semantic_segmentation`

Occurrences: 2

Context: ...mantic", None} and hasattr(self.image_processor, "post_process_semantic_segmentation"):             outputs = self.image_processor.pos...

[View in documentation](image_segmentation.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...target_size         return model_outputs      def postprocess(         self, model_outputs, subtask=None, thres...

[View in documentation](image_segmentation.py_docs.md)

### `postprocess_kwargs`

Occurrences: 6

Context: ...**kwargs):         preprocess_kwargs = {}         postprocess_kwargs = {}         if "subtask" in kwargs:             ...

[View in documentation](image_segmentation.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...eturn super().__call__(inputs, **kwargs)      def preprocess(self, image, subtask=None, timeout=None):        ...

[View in documentation](image_segmentation.py_docs.md)

### `preprocess_kwargs`

Occurrences: 4

Context: ...def _sanitize_parameters(self, **kwargs):         preprocess_kwargs = {}         postprocess_kwargs = {}         if "...

[View in documentation](image_segmentation.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...is_torch_available, is_vision_available, logging, requires_backends from .base import Pipeline, build_pipeline_init_a...

[View in documentation](image_segmentation.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...    inputs = self.image_processor(images=[image], return_tensors="pt", **kwargs)             inputs = inputs.to(se...

[View in documentation](image_segmentation.py_docs.md)

### `segments_info`

Occurrences: 1

Context: ...gmentation"]              for segment in outputs["segments_info"]:                 mask = (segmentation == segmen...

[View in documentation](image_segmentation.py_docs.md)

### `target_size`

Occurrences: 9

Context: ...mage = load_image(image, timeout=timeout)         target_size = [(image.height, image.width)]         if self.m...

[View in documentation](image_segmentation.py_docs.md)

### `target_sizes`

Occurrences: 2

Context: ...hold=overlap_mask_area_threshold,                 target_sizes=model_outputs["target_size"],             )[0]   ...

[View in documentation](image_segmentation.py_docs.md)

### `task_inputs`

Occurrences: 3

Context: ...= {}             else:                 kwargs = {"task_inputs": [subtask]}             inputs = self.image_proc...

[View in documentation](image_segmentation.py_docs.md)

### `task_seq_len`

Occurrences: 1

Context: ...th",                 max_length=self.model.config.task_seq_len,                 return_tensors="pt",            ...

[View in documentation](image_segmentation.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...lasses.      Example:      ```python     >>> from transformers import pipeline      >>> segmenter = pipeline(mod...

[View in documentation](image_segmentation.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Any, Union, overload  import numpy as np  ...

[View in documentation](image_segmentation.py_docs.md)

