# Keywords: video_classification.py

**File**: `src/transformers/pipelines/video_classification.py`
**Keywords extracted**: 48

---

## Keyword Index

### `AutoModelForVideoClassification`

Occurrences: 1

Context: ... """     Video classification pipeline using any `AutoModelForVideoClassification`. This pipeline predicts the class of a     video...

[View in documentation](video_classification.py_docs.md)

### `BytesIO`

Occurrences: 2

Context: ...under the License. import warnings from io import BytesIO from typing import Any, overload  import httpx  f...

[View in documentation](video_classification.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...eos` will no longer be accepted",                 FutureWarning,             )             inputs = kwargs.pop("v...

[View in documentation](video_classification.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](video_classification.py_docs.md)

### `MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING_NAMES`

Occurrences: 2

Context: ...le():     from ..models.auto.modeling_auto import MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING_NAMES  logger = logging.get_logger(__name__)   @add_end...

[View in documentation](video_classification.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...gging,     requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_av_available():...

[View in documentation](video_classification.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ftmax", "sigmoid", "none"]:                 raise ValueError(                     f"Invalid value for `functio...

[View in documentation](video_classification.py_docs.md)

### `VideoClassificationPipeline`

Occurrences: 1

Context: ...peline_init_args(has_image_processor=True)) class VideoClassificationPipeline(Pipeline):     """     Video classification pipel...

[View in documentation](video_classification.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...ms, {}, postprocess_params      @overload     def __call__(self, inputs: str, **kwargs: Any) -> list[dict[st...

[View in documentation](video_classification.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ctor = False     _load_tokenizer = False      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](video_classification.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...(self.dtype)         return model_inputs      def _forward(self, model_inputs):         model_outputs = self...

[View in documentation](video_classification.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ..._FOR_VIDEO_CLASSIFICATION_MAPPING_NAMES)      def _sanitize_parameters(self, top_k=None, num_frames=None, frame_sampling...

[View in documentation](video_classification.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...overload  import httpx  from ..utils import (     add_end_docstrings,     is_av_available,     is_torch_available,    ...

[View in documentation](video_classification.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ... requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_av_available():     import av     import ...

[View in documentation](video_classification.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...       requires_backends(self, "av")         self.check_model_type(MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING_NAMES)    ...

[View in documentation](video_classification.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ...r = av.open(video)          start_idx = 0         end_idx = num_frames * frame_sampling_rate - 1         in...

[View in documentation](video_classification.py_docs.md)

### `end_index`

Occurrences: 2

Context: ...ontainer.seek(0)     start_index = indices[0]     end_index = indices[-1]     for i, frame in enumerate(conta...

[View in documentation](video_classification.py_docs.md)

### `follow_redirects`

Occurrences: 1

Context: .../"):             video = BytesIO(httpx.get(video, follow_redirects=True).content)          container = av.open(video...

[View in documentation](video_classification.py_docs.md)

### `frame_sampling_rate`

Occurrences: 7

Context: ...ize_parameters(self, top_k=None, num_frames=None, frame_sampling_rate=None, function_to_apply=None):         preprocess...

[View in documentation](video_classification.py_docs.md)

### `function_to_apply`

Occurrences: 12

Context: ...=None, num_frames=None, frame_sampling_rate=None, function_to_apply=None):         preprocess_params = {}         if ...

[View in documentation](video_classification.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...EO_CLASSIFICATION_MAPPING_NAMES  logger = logging.get_logger(__name__)   @add_end_docstrings(build_pipeline_in...

[View in documentation](video_classification.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ..._)   @add_end_docstrings(build_pipeline_init_args(has_image_processor=True)) class VideoClassificationPipeline(Pipeline...

[View in documentation](video_classification.py_docs.md)

### `httpx`

Occurrences: 2

Context: ... BytesIO from typing import Any, overload  import httpx  from ..utils import (     add_end_docstrings,   ...

[View in documentation](video_classification.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ... video = list(video)          model_inputs = self.image_processor(video, return_tensors="pt")         model_inputs ...

[View in documentation](video_classification.py_docs.md)

### `is_av_available`

Occurrences: 2

Context: ...from ..utils import (     add_end_docstrings,     is_av_available,     is_torch_available,     logging,     require...

[View in documentation](video_classification.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...     add_end_docstrings,     is_av_available,     is_torch_available,     logging,     requires_backends, ) from .base...

[View in documentation](video_classification.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...er, indices)         video = list(video)          model_inputs = self.image_processor(video, return_tensors="pt"...

[View in documentation](video_classification.py_docs.md)

### `model_outputs`

Occurrences: 6

Context: ...ts      def _forward(self, model_inputs):         model_outputs = self.model(**model_inputs)         return model...

[View in documentation](video_classification.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...  if is_torch_available():     from ..models.auto.modeling_auto import MODEL_FOR_VIDEO_CLASSIFICATION_MAPPING_NAM...

[View in documentation](video_classification.py_docs.md)

### `num_frames`

Occurrences: 12

Context: ...)      def _sanitize_parameters(self, top_k=None, num_frames=None, frame_sampling_rate=None, function_to_apply...

[View in documentation](video_classification.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...="softmax"):         if top_k > self.model.config.num_labels:             top_k = self.model.config.num_labels...

[View in documentation](video_classification.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...   if is_av_available():     import av     import numpy as np   if is_torch_available():     from ..model...

[View in documentation](video_classification.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...del_inputs)         return model_outputs      def postprocess(self, model_outputs, top_k=5, function_to_apply="...

[View in documentation](video_classification.py_docs.md)

### `postprocess_params`

Occurrences: 5

Context: ...rocess_params["num_frames"] = num_frames          postprocess_params = {}         if top_k is not None:             po...

[View in documentation](video_classification.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...eturn super().__call__(inputs, **kwargs)      def preprocess(self, video, num_frames=None, frame_sampling_rate...

[View in documentation](video_classification.py_docs.md)

### `preprocess_params`

Occurrences: 4

Context: ...pling_rate=None, function_to_apply=None):         preprocess_params = {}         if frame_sampling_rate is not None: ...

[View in documentation](video_classification.py_docs.md)

### `read_video_pyav`

Occurrences: 2

Context: ... num=num_frames, dtype=np.int64)          video = read_video_pyav(container, indices)         video = list(video)  ...

[View in documentation](video_classification.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ailable,     is_torch_available,     logging,     requires_backends, ) from .base import Pipeline, build_pipeline_ini...

[View in documentation](video_classification.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...       model_inputs = self.image_processor(video, return_tensors="pt")         model_inputs = model_inputs.to(self...

[View in documentation](video_classification.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ...ent)          container = av.open(video)          start_idx = 0         end_idx = num_frames * frame_sampling...

[View in documentation](video_classification.py_docs.md)

### `start_index`

Occurrences: 2

Context: ...dices):     frames = []     container.seek(0)     start_index = indices[0]     end_index = indices[-1]     for ...

[View in documentation](video_classification.py_docs.md)

### `to_ndarray`

Occurrences: 1

Context: ...      frames.append(frame)     return np.stack([x.to_ndarray(format="rgb24") for x in frames]) ...

[View in documentation](video_classification.py_docs.md)

### `top_k`

Occurrences: 11

Context: ...APPING_NAMES)      def _sanitize_parameters(self, top_k=None, num_frames=None, frame_sampling_rate=None, ...

[View in documentation](video_classification.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. import warnings from io import BytesIO from typing import Any, overload  import httpx  from ..utils ...

[View in documentation](video_classification.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...sions and # limitations under the License. import warnings from io import BytesIO from typing import Any, ov...

[View in documentation](video_classification.py_docs.md)

