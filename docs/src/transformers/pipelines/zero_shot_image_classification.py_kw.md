# Keywords: zero_shot_image_classification.py

**File**: `src/transformers/pipelines/zero_shot_image_classification.py`
**Keywords extracted**: 50

---

## Keyword Index

### `FutureWarning`

Occurrences: 1

Context: ...ed in version 5 of Transformers",                 FutureWarning,             )             preprocess_params["tok...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `Image`

Occurrences: 11

Context: ...s   if is_vision_available():     from PIL import Image      from ..image_utils import load_image  if is_...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `MODEL_FOR_ZERO_SHOT_IMAGE_CLASSIFICATION_MAPPING_NAMES`

Occurrences: 2

Context: ...orch      from ..models.auto.modeling_auto import MODEL_FOR_ZERO_SHOT_IMAGE_CLASSIFICATION_MAPPING_NAMES   logger = logging.get_logger(__name__)   @add_en...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `Pipeline`

Occurrences: 2

Context: ...gging,     requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_availabl...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `UserDict`

Occurrences: 2

Context: ...import warnings from collections import UserDict from typing import Any, Union, overload  from ..u...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...ges")         if image is None:             raise ValueError("Cannot call the zero-shot-image-classification p...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `ZeroShotImageClassificationPipeline`

Occurrences: 1

Context: ...peline_init_args(has_image_processor=True)) class ZeroShotImageClassificationPipeline(Pipeline):     """     Zero shot image classifica...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...SSIFICATION_MAPPING_NAMES)      @overload     def __call__(         self, image: Union[str, "Image.Image"], ...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...actor = False     _load_tokenizer = True      def __init__(self, **kwargs):         super().__init__(**kwarg...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `_forward`

Occurrences: 1

Context: ..."] = [text_inputs]         return inputs      def _forward(self, model_inputs):         candidate_labels = m...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...idate_labels=candidate_labels, **kwargs)      def _sanitize_parameters(self, tokenizer_kwargs=None, **kwargs):         p...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...t Any, Union, overload  from ..utils import (     add_end_docstrings,     is_torch_available,     is_vision_available,...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ... requires_backends, ) from .base import Pipeline, build_pipeline_init_args   if is_vision_available():     from PIL import I...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `candidate_label`

Occurrences: 2

Context: ... result = [             {"score": score, "label": candidate_label}             for score, candidate_label in sorted...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `candidate_labels`

Occurrences: 27

Context: ...image when you     provide an image and a set of `candidate_labels`.      Example:      ```python     >>> from trans...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `check_model_type`

Occurrences: 1

Context: ...   requires_backends(self, "vision")         self.check_model_type(MODEL_FOR_ZERO_SHOT_IMAGE_CLASSIFICATION_MAPPING_...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `collections`

Occurrences: 1

Context: ...import warnings from collections import UserDict from typing import Any, Union, ov...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...E_CLASSIFICATION_MAPPING_NAMES   logger = logging.get_logger(__name__)   @add_end_docstrings(build_pipeline_in...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ..._)   @add_end_docstrings(build_pipeline_init_args(has_image_processor=True)) class ZeroShotImageClassificationPipeline(...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `hypothesis_template`

Occurrences: 7

Context: ...els for this image. They will be formatted using *hypothesis_template*.              hypothesis_template (`str`, *optio...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `image_dummy`

Occurrences: 2

Context: ...  ...     "https://huggingface.co/datasets/Narsil/image_dummy/raw/main/parrots.png",     ...     candidate_labe...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...age(image, timeout=timeout)         inputs = self.image_processor(images=[image], return_tensors="pt")         inpu...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...vailable():     from PIL import Image      from ..image_utils import load_image  if is_torch_available():     i...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...from ..utils import (     add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requir...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...  add_end_docstrings,     is_torch_available,     is_vision_available,     logging,     requires_backends, ) from .base...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_image  if is_torch_available():     import torch      f...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `logits_per_image`

Occurrences: 2

Context: ...           0 and 1, computed as the `softmax` of `logits_per_image`.         """         # After deprecation of this...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...         tokenizer_default_kwargs.update(padding="max_length", max_length=64, truncation=True)         tokeniz...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...ts]         return inputs      def _forward(self, model_inputs):         candidate_labels = model_inputs.pop("ca...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `model_outputs`

Occurrences: 5

Context: ...elf.model(**text_inputs, **model_inputs)          model_outputs = {             "candidate_labels": candidate_lab...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...": True}         if "siglip" in self.model.config.model_type:             tokenizer_default_kwargs.update(padd...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...lable():     import torch      from ..models.auto.modeling_auto import MODEL_FOR_ZERO_SHOT_IMAGE_CLASSIFICATION_M...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `pipeline`

Occurrences: 10

Context: ...line):     """     Zero shot image classification pipeline using `CLIPModel`. This pipeline predicts the cla...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This image classification pipeline can curr...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...,         }         return model_outputs      def postprocess(self, model_outputs):         candidate_labels = ...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...        return preprocess_params, {}, {}      def preprocess(         self,         image,         candidate_l...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `preprocess_params`

Occurrences: 6

Context: ...s(self, tokenizer_kwargs=None, **kwargs):         preprocess_params = {}         if "candidate_labels" in kwargs:    ...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ilable,     is_vision_available,     logging,     requires_backends, ) from .base import Pipeline, build_pipeline_ini...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...    inputs = self.image_processor(images=[image], return_tensors="pt")         inputs = inputs.to(self.dtype)     ...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `text_inputs`

Occurrences: 11

Context: ...r_default_kwargs.update(tokenizer_kwargs)         text_inputs = self.tokenizer(sequences, return_tensors="pt", ...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `tokenizer_default_kwargs`

Occurrences: 4

Context: ...late.format(x) for x in candidate_labels]         tokenizer_default_kwargs = {"padding": True}         if "siglip" in self.m...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 9

Context: ...ls, **kwargs)      def _sanitize_parameters(self, tokenizer_kwargs=None, **kwargs):         preprocess_params = {}  ...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `torch`

Occurrences: 2

Context: ...t load_image  if is_torch_available():     import torch      from ..models.auto.modeling_auto import MODE...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...abels`.      Example:      ```python     >>> from transformers import pipeline      >>> classifier = pipeline(mo...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt warnings from collections import UserDict from typing import Any, Union, overload  from ..utils import ...

[View in documentation](zero_shot_image_classification.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...import warnings from collections import UserDict from typing impo...

[View in documentation](zero_shot_image_classification.py_docs.md)

