# Keywords: zero_shot_object_detection.py

**File**: `src/transformers/pipelines/zero_shot_object_detection.py`
**Keywords extracted**: 57

---

## Keyword Index

### `BaseModelOutput`

Occurrences: 2

Context: ...ch      from transformers.modeling_outputs import BaseModelOutput      from ..models.auto.modeling_auto import MODE...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `ChunkPipeline`

Occurrences: 2

Context: ...ble, logging, requires_backends from .base import ChunkPipeline, build_pipeline_init_args   if is_vision_availabl...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `Image`

Occurrences: 8

Context: ...s   if is_vision_available():     from PIL import Image      from ..image_utils import load_image, valid_...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `MODEL_FOR_ZERO_SHOT_OBJECT_DETECTION_MAPPING_NAMES`

Occurrences: 2

Context: ...tput      from ..models.auto.modeling_auto import MODEL_FOR_ZERO_SHOT_OBJECT_DETECTION_MAPPING_NAMES  logger = logging.get_logger(__name__)   @add_end...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `ZeroShotObjectDetectionPipeline`

Occurrences: 1

Context: ...peline_init_args(has_image_processor=True)) class ZeroShotObjectDetectionPipeline(ChunkPipeline):     """     Zero shot object dete...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...T_DETECTION_MAPPING_NAMES)      @overload     def __call__(         self, image: Union[str, "Image.Image"], ...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...actor = False     _load_tokenizer = True      def __init__(self, **kwargs):         super().__init__(**kwarg...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...         **image_features,             }      def _forward(self, model_inputs):         target_size = model_...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `_get_bounding_box`

Occurrences: 2

Context: ...scores"][index].item()                 box = self._get_bounding_box(outputs["boxes"][index][0])                  resu...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...inputs, **kwargs)         return results      def _sanitize_parameters(self, **kwargs):         preprocess_params = {}  ...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ... import Any, Union, overload  from ..utils import add_end_docstrings, is_torch_available, is_vision_available, logging...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...equires_backends from .base import ChunkPipeline, build_pipeline_init_args   if is_vision_available():     from PIL import I...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `candidate_label`

Occurrences: 9

Context: ... image.width]], dtype=torch.int32)         for i, candidate_label in enumerate(candidate_labels):             text_...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `candidate_labels`

Occurrences: 24

Context: ...  objects when you provide an image and a set of `candidate_labels`.      Example:      ```python     >>> from trans...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...   requires_backends(self, "vision")         self.check_model_type(MODEL_FOR_ZERO_SHOT_OBJECT_DETECTION_MAPPING_NAME...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._OBJECT_DETECTION_MAPPING_NAMES  logger = logging.get_logger(__name__)   @add_end_docstrings(build_pipeline_in...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ..._)   @add_end_docstrings(build_pipeline_init_args(has_image_processor=True)) class ZeroShotObjectDetectionPipeline(Chun...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `image_dummy`

Occurrences: 1

Context: ...  ...     "https://huggingface.co/datasets/Narsil/image_dummy/raw/main/parrots.png",     ...     candidate_labe...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...candidate_label, return_tensors="pt")             image_features = self.image_processor(image, return_tensors="pt"...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `image_processor`

Occurrences: 2

Context: ...n_tensors="pt")             image_features = self.image_processor(image, return_tensors="pt")             image_fea...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...vailable():     from PIL import Image      from ..image_utils import load_image, valid_images  if is_torch_avai...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `is_last`

Occurrences: 5

Context: ...(self.dtype)             yield {                 "is_last": i == len(candidate_labels) - 1,                ...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...overload  from ..utils import add_end_docstrings, is_torch_available, is_vision_available, logging, requires_backends ...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...ls import add_end_docstrings, is_torch_available, is_vision_available, logging, requires_backends from .base import Chu...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_image, valid_images  if is_torch_available():     impor...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...e_features,             }      def _forward(self, model_inputs):         target_size = model_inputs.pop("target_...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `model_output`

Occurrences: 6

Context: ....1, top_k=None):         results = []         for model_output in model_outputs:             label = model_outpu...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `model_outputs`

Occurrences: 4

Context: ...    outputs = self.model(**model_inputs)          model_outputs = {"target_size": target_size, "candidate_label":...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...ts import BaseModelOutput      from ..models.auto.modeling_auto import MODEL_FOR_ZERO_SHOT_OBJECT_DETECTION_MAPPI...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ilable():     import torch      from transformers.modeling_outputs import BaseModelOutput      from ..models.auto.mo...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `pipeline`

Occurrences: 12

Context: ...Pipeline):     """     Zero shot object detection pipeline using `OwlViTForObjectDetection`. This pipeline p...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This object detection pipeline can currentl...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...utput)             outputs = self.image_processor.post_process_object_detection(                 outputs=model_output, threshold=...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ... **outputs}         return model_outputs      def postprocess(self, model_outputs, threshold=0.1, top_k=None): ...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `postprocess_params`

Occurrences: 4

Context: ...ess_params["timeout"] = kwargs["timeout"]         postprocess_params = {}         if "threshold" in kwargs:           ...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...reprocess_params, {}, postprocess_params      def preprocess(self, inputs, timeout=None):         image = load...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `preprocess_params`

Occurrences: 3

Context: ...def _sanitize_parameters(self, **kwargs):         preprocess_params = {}         if "timeout" in kwargs:             ...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...is_torch_available, is_vision_available, logging, requires_backends from .base import ChunkPipeline, build_pipeline_i...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...    text_inputs = self.tokenizer(candidate_label, return_tensors="pt")             image_features = self.image_pro...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `target_size`

Occurrences: 8

Context: ...ate_labels = candidate_labels.split(",")          target_size = torch.tensor([[image.height, image.width]], dty...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ...       outputs=model_output, threshold=threshold, target_sizes=model_output["target_size"]             )[0]     ...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `text_inputs`

Occurrences: 2

Context: ...label in enumerate(candidate_labels):             text_inputs = self.tokenizer(candidate_label, return_tensors=...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `text_queries`

Occurrences: 2

Context: ...`, `y_min`, `y_max` keys.         """         if "text_queries" in kwargs:             candidate_labels = kwargs...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `top_k`

Occurrences: 7

Context: ...lity necessary to make a prediction.              top_k (`int`, *optional*, defaults to None):           ...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `torch`

Occurrences: 5

Context: ...valid_images  if is_torch_available():     import torch      from transformers.modeling_outputs import Ba...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... is_torch_available():     import torch      from transformers.modeling_outputs import BaseModelOutput      from...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `transformers.modeling_outputs`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.modeling_outputs import BaseModelOutput      from ..models.auto.mo...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Any, Union, overload  from ..utils import ...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `valid_images`

Occurrences: 2

Context: ... Image      from ..image_utils import load_image, valid_images  if is_torch_available():     import torch      f...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `x_max`

Occurrences: 1

Context: .... It is a               dictionary with `x_min`, `x_max`, `y_min`, `y_max` keys.         """         if "...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `x_min`

Occurrences: 1

Context: ...inal size. It is a               dictionary with `x_min`, `x_max`, `y_min`, `y_max` keys.         """    ...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `y_max`

Occurrences: 1

Context: ...      dictionary with `x_min`, `x_max`, `y_min`, `y_max` keys.         """         if "text_queries" in k...

[View in documentation](zero_shot_object_detection.py_docs.md)

### `y_min`

Occurrences: 1

Context: ...               dictionary with `x_min`, `x_max`, `y_min`, `y_max` keys.         """         if "text_quer...

[View in documentation](zero_shot_object_detection.py_docs.md)

