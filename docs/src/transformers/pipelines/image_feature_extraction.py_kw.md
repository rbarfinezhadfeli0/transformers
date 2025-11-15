# Keywords: image_feature_extraction.py

**File**: `src/transformers/pipelines/image_feature_extraction.py`
**Keywords extracted**: 34

---

## Keyword Index

### `GenericTensor`

Occurrences: 2

Context: ...docstrings, is_vision_available from .base import GenericTensor, Pipeline, build_pipeline_init_args   if is_visio...

[View in documentation](image_feature_extraction.py_docs.md)

### `Image`

Occurrences: 8

Context: ...s   if is_vision_available():     from PIL import Image      from ..image_utils import load_image   @add_...

[View in documentation](image_feature_extraction.py_docs.md)

### `ImageFeatureExtractionPipeline`

Occurrences: 1

Context: ...ll return the raw hidden states.     """, ) class ImageFeatureExtractionPipeline(Pipeline):     """     Image feature extraction p...

[View in documentation](image_feature_extraction.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...tput" not in model_outputs:                 raise ValueError(                     "No pooled output was return...

[View in documentation](image_feature_extraction.py_docs.md)

### `__call__`

Occurrences: 2

Context: ... outputs         return outputs.tolist()      def __call__(self, *args: Union[str, "Image.Image", list["Imag...

[View in documentation](image_feature_extraction.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...(self.dtype)         return model_inputs      def _forward(self, model_inputs):         model_outputs = self...

[View in documentation](image_feature_extraction.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...ctor = False     _load_tokenizer = False      def _sanitize_parameters(self, image_processor_kwargs=None, return_tensors...

[View in documentation](image_feature_extraction.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...rom typing import Any, Union  from ..utils import add_end_docstrings, is_vision_available from .base import GenericTen...

[View in documentation](image_feature_extraction.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...ilable from .base import GenericTensor, Pipeline, build_pipeline_init_args   if is_vision_available():     from PIL import I...

[View in documentation](image_feature_extraction.py_docs.md)

### `has_image_processor`

Occurrences: 1

Context: ...@add_end_docstrings(     build_pipeline_init_args(has_image_processor=True),     """         image_processor_kwargs (`d...

[View in documentation](image_feature_extraction.py_docs.md)

### `hidden_dimension`

Occurrences: 1

Context: ... # This is a tensor of shape [1, sequence_length, hidden_dimension] representing the input image.     torch.Size([1,...

[View in documentation](image_feature_extraction.py_docs.md)

### `image_dummy`

Occurrences: 1

Context: ...extractor("https://huggingface.co/datasets/Narsil/image_dummy/raw/main/parrots.png", return_tensors=True)     >...

[View in documentation](image_feature_extraction.py_docs.md)

### `image_processor`

Occurrences: 1

Context: ...age, timeout=timeout)         model_inputs = self.image_processor(image, return_tensors="pt", **image_processor_kwa...

[View in documentation](image_feature_extraction.py_docs.md)

### `image_processor_kwargs`

Occurrences: 6

Context: ...t_args(has_image_processor=True),     """         image_processor_kwargs (`dict`, *optional*):                 Additional ...

[View in documentation](image_feature_extraction.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...vailable():     from PIL import Image      from ..image_utils import load_image   @add_end_docstrings(     buil...

[View in documentation](image_feature_extraction.py_docs.md)

### `is_vision_available`

Occurrences: 2

Context: ...y, Union  from ..utils import add_end_docstrings, is_vision_available from .base import GenericTensor, Pipeline, build_...

[View in documentation](image_feature_extraction.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...   # [0] is the first available tensor, logits or last_hidden_state.             outputs = model_outputs[0]          ...

[View in documentation](image_feature_extraction.py_docs.md)

### `load_image`

Occurrences: 2

Context: ...m PIL import Image      from ..image_utils import load_image   @add_end_docstrings(     build_pipeline_init_ar...

[View in documentation](image_feature_extraction.py_docs.md)

### `model_inputs`

Occurrences: 6

Context: ...mage = load_image(image, timeout=timeout)         model_inputs = self.image_processor(image, return_tensors="pt"...

[View in documentation](image_feature_extraction.py_docs.md)

### `model_outputs`

Occurrences: 6

Context: ...ts      def _forward(self, model_inputs):         model_outputs = self.model(**model_inputs)         return model...

[View in documentation](image_feature_extraction.py_docs.md)

### `pipeline`

Occurrences: 11

Context: ...e(Pipeline):     """     Image feature extraction pipeline uses no model head. This pipeline extracts the hi...

[View in documentation](image_feature_extraction.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This image feature extraction pipeline can ...

[View in documentation](image_feature_extraction.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ...None else False          if pool:             if "pooler_output" not in model_outputs:                 raise Valu...

[View in documentation](image_feature_extraction.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...del_inputs)         return model_outputs      def postprocess(self, model_outputs, pool=None, return_tensors=Fa...

[View in documentation](image_feature_extraction.py_docs.md)

### `postprocess_params`

Occurrences: 4

Context: ...args is None else image_processor_kwargs          postprocess_params = {}         if pool is not None:             pos...

[View in documentation](image_feature_extraction.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...reprocess_params, {}, postprocess_params      def preprocess(self, image, timeout=None, **image_processor_kwar...

[View in documentation](image_feature_extraction.py_docs.md)

### `preprocess_params`

Occurrences: 3

Context: ...eturn_tensors=None, pool=None, **kwargs):         preprocess_params = {} if image_processor_kwargs is None else image...

[View in documentation](image_feature_extraction.py_docs.md)

### `return_tensors`

Occurrences: 8

Context: ...atasets/Narsil/image_dummy/raw/main/parrots.png", return_tensors=True)     >>> result.shape  # This is a tensor of...

[View in documentation](image_feature_extraction.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...>>> result.shape  # This is a tensor of shape [1, sequence_length, hidden_dimension] representing the input image. ...

[View in documentation](image_feature_extraction.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... tasks.      Example:      ```python     >>> from transformers import pipeline      >>> extractor = pipeline(mod...

[View in documentation](image_feature_extraction.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Any, Union  from ..utils import add_end_do...

[View in documentation](image_feature_extraction.py_docs.md)

