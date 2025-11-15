# Keywords: image_classification.py

**File**: `src/transformers/pipelines/image_classification.py`
**Keywords extracted**: 58

---

## Keyword Index

### `AutoModelForImageClassification`

Occurrences: 1

Context: ... """     Image classification pipeline using any `AutoModelForImageClassification`. This pipeline predicts the class of an     imag...

[View in documentation](image_classification.py_docs.md)

### `ClassificationFunction`

Occurrences: 11

Context: ...d from transformers.pipelines.text_classification.ClassificationFunction class ClassificationFunction(ExplicitEnum):     S...

[View in documentation](image_classification.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ...ad  import numpy as np  from ..utils import (     ExplicitEnum,     add_end_docstrings,     is_torch_available, ...

[View in documentation](image_classification.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](image_classification.py_docs.md)

### `Image`

Occurrences: 12

Context: ...s   if is_vision_available():     from PIL import Image      from ..image_utils import load_image  if is_...

[View in documentation](image_classification.py_docs.md)

### `ImageClassificationPipeline`

Occurrences: 1

Context: ...not apply any function on the output.""", ) class ImageClassificationPipeline(Pipeline):     """     Image classification pipel...

[View in documentation](image_classification.py_docs.md)

### `MODEL_FOR_IMAGE_CLASSIFICATION_MAPPING_NAMES`

Occurrences: 2

Context: ...orch      from ..models.auto.modeling_auto import MODEL_FOR_IMAGE_CLASSIFICATION_MAPPING_NAMES  logger = logging.get_logger(__name__)   # Copied...

[View in documentation](image_classification.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...gging,     requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_availabl...

[View in documentation](image_classification.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...es")         if inputs is None:             raise ValueError("Cannot call the image-classification pipeline wi...

[View in documentation](image_classification.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...ms, {}, postprocess_params      @overload     def __call__(self, inputs: Union[str, "Image.Image"], **kwargs...

[View in documentation](image_classification.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ctor = False     _load_tokenizer = False      def __init__(self, *args, **kwargs):         super().__init__(...

[View in documentation](image_classification.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...(self.dtype)         return model_inputs      def _forward(self, model_inputs):         model_outputs = self...

[View in documentation](image_classification.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ..._FOR_IMAGE_CLASSIFICATION_MAPPING_NAMES)      def _sanitize_parameters(self, top_k=None, function_to_apply=None, timeout...

[View in documentation](image_classification.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...s np  from ..utils import (     ExplicitEnum,     add_end_docstrings,     is_torch_available,     is_vision_available,...

[View in documentation](image_classification.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ... requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_available():     from PIL import I...

[View in documentation](image_classification.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...   requires_backends(self, "vision")         self.check_model_type(MODEL_FOR_IMAGE_CLASSIFICATION_MAPPING_NAMES)    ...

[View in documentation](image_classification.py_docs.md)

### `dict_scores`

Occurrences: 5

Context: ...o_apply` argument: {function_to_apply}")          dict_scores = [             {"label": self.model.config.id2la...

[View in documentation](image_classification.py_docs.md)

### `function_to_apply`

Occurrences: 24

Context: ..._args(has_image_processor=True),     r"""         function_to_apply (`str`, *optional*, defaults to `"default"`):    ...

[View in documentation](image_classification.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...GE_CLASSIFICATION_MAPPING_NAMES  logger = logging.get_logger(__name__)   # Copied from transformers.pipelines....

[View in documentation](image_classification.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ...@add_end_docstrings(     build_pipeline_init_args(has_image_processor=True),     r"""         function_to_apply (`str`,...

[View in documentation](image_classification.py_docs.md)

### `image_dummy`

Occurrences: 1

Context: ...lassifier("https://huggingface.co/datasets/Narsil/image_dummy/raw/main/parrots.png")     [{'score': 0.442, 'lab...

[View in documentation](image_classification.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...age, timeout=timeout)         model_inputs = self.image_processor(images=image, return_tensors="pt")         model_...

[View in documentation](image_classification.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...vailable():     from PIL import Image      from ..image_utils import load_image  if is_torch_available():     i...

[View in documentation](image_classification.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...t (     ExplicitEnum,     add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requir...

[View in documentation](image_classification.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...  add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requires_backends, ) from .base...

[View in documentation](image_classification.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_image  if is_torch_available():     import torch      f...

[View in documentation](image_classification.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...mage = load_image(image, timeout=timeout)         model_inputs = self.image_processor(images=image, return_tenso...

[View in documentation](image_classification.py_docs.md)

### `model_outputs`

Occurrences: 4

Context: ...ts      def _forward(self, model_inputs):         model_outputs = self.model(**model_inputs)         return model...

[View in documentation](image_classification.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...lable():     import torch      from ..models.auto.modeling_auto import MODEL_FOR_IMAGE_CLASSIFICATION_MAPPING_NAM...

[View in documentation](image_classification.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...            if self.model.config.problem_type == "multi_label_classification" or self.model.config.num_labels == 1:           ...

[View in documentation](image_classification.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ..."multi_label_classification" or self.model.config.num_labels == 1:                 function_to_apply = Classif...

[View in documentation](image_classification.py_docs.md)

### `numpy`

Occurrences: 3

Context: .... from typing import Any, Union, overload  import numpy as np  from ..utils import (     ExplicitEnum,   ...

[View in documentation](image_classification.py_docs.md)

### `pipeline`

Occurrences: 12

Context: ...eline(Pipeline):     """     Image classification pipeline using any `AutoModelForImageClassification`. This...

[View in documentation](image_classification.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This image classification pipeline can curr...

[View in documentation](image_classification.py_docs.md)

### `poll_parrot`

Occurrences: 1

Context: ...st, lampooner'}, {'score': 0.046, 'label': 'poll, poll_parrot'}]     ```      Learn more about the basics of us...

[View in documentation](image_classification.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...del_inputs)         return model_outputs      def postprocess(self, model_outputs, function_to_apply=None, top_...

[View in documentation](image_classification.py_docs.md)

### `postprocess_params`

Occurrences: 4

Context: ...   preprocess_params["timeout"] = timeout         postprocess_params = {}         if top_k is not None:             po...

[View in documentation](image_classification.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...eturn super().__call__(inputs, **kwargs)      def preprocess(self, image, timeout=None):         image = load_...

[View in documentation](image_classification.py_docs.md)

### `preprocess_params`

Occurrences: 3

Context: ...e, function_to_apply=None, timeout=None):         preprocess_params = {}         if timeout is not None:             ...

[View in documentation](image_classification.py_docs.md)

### `problem_type`

Occurrences: 2

Context: ...o_apply is None:             if self.model.config.problem_type == "multi_label_classification" or self.model.con...

[View in documentation](image_classification.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ilable,     is_vision_available,     logging,     requires_backends, ) from .base import Pipeline, build_pipeline_ini...

[View in documentation](image_classification.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...model_inputs = self.image_processor(images=image, return_tensors="pt")         model_inputs = model_inputs.to(self...

[View in documentation](image_classification.py_docs.md)

### `shifted_exp`

Occurrences: 3

Context: ...es = np.max(_outputs, axis=-1, keepdims=True)     shifted_exp = np.exp(_outputs - maxes)     return shifted_exp...

[View in documentation](image_classification.py_docs.md)

### `sigmoid`

Occurrences: 10

Context: ...d from transformers.pipelines.text_classification.sigmoid def sigmoid(_outputs):     return 1.0 / (1.0 + np...

[View in documentation](image_classification.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ...          elif self.model.config.problem_type == "single_label_classification" or self.model.config.num_labels > 1:            ...

[View in documentation](image_classification.py_docs.md)

### `softmax`

Occurrences: 10

Context: ...d from transformers.pipelines.text_classification.softmax def softmax(_outputs):     maxes = np.max(_output...

[View in documentation](image_classification.py_docs.md)

### `text_classification`

Occurrences: 3

Context: ...(__name__)   # Copied from transformers.pipelines.text_classification.sigmoid def sigmoid(_outputs):     return 1.0 / (...

[View in documentation](image_classification.py_docs.md)

### `top_k`

Occurrences: 10

Context: ...APPING_NAMES)      def _sanitize_parameters(self, top_k=None, function_to_apply=None, timeout=None):     ...

[View in documentation](image_classification.py_docs.md)

### `torch`

Occurrences: 4

Context: ...t load_image  if is_torch_available():     import torch      from ..models.auto.modeling_auto import MODE...

[View in documentation](image_classification.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.pipelines.text_classification.sigmoid def sigmoid...

[View in documentation](image_classification.py_docs.md)

### `transformers.pipelines.text_classification.ClassificationFunction`

Occurrences: 1

Context: ...d_exp.sum(axis=-1, keepdims=True)   # Copied from transformers.pipelines.text_classification.ClassificationFunction class ClassificationFunction(ExplicitEnum):     S...

[View in documentation](image_classification.py_docs.md)

### `transformers.pipelines.text_classification.sigmoid`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.pipelines.text_classification.sigmoid def sigmoid(_outputs):     return 1.0 / (1.0 + np...

[View in documentation](image_classification.py_docs.md)

### `transformers.pipelines.text_classification.softmax`

Occurrences: 1

Context: ...n 1.0 / (1.0 + np.exp(-_outputs))   # Copied from transformers.pipelines.text_classification.softmax def softmax(_outputs):     maxes = np.max(_output...

[View in documentation](image_classification.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Any, Union, overload  import numpy as np  ...

[View in documentation](image_classification.py_docs.md)

