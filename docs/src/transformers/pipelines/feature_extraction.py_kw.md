# Keywords: feature_extraction.py

**File**: `src/transformers/pipelines/feature_extraction.py`
**Keywords extracted**: 27

---

## Keyword Index

### `FeatureExtractionPipeline`

Occurrences: 1

Context: ... framework, otherwise returns a list.""", ) class FeatureExtractionPipeline(Pipeline):     """     Feature extraction pipelin...

[View in documentation](feature_extraction.py_docs.md)

### `GenericTensor`

Occurrences: 2

Context: ...utils import add_end_docstrings from .base import GenericTensor, Pipeline, build_pipeline_init_args   @add_end_do...

[View in documentation](feature_extraction.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...cation" in tokenize_kwargs:                 raise ValueError(                     "truncation parameter define...

[View in documentation](feature_extraction.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...        return model_outputs[0].tolist()      def __call__(self, *args: str | list[str], **kwargs: Any) -> A...

[View in documentation](feature_extraction.py_docs.md)

### `_forward`

Occurrences: 1

Context: ...nize_kwargs)         return model_inputs      def _forward(self, model_inputs):         model_outputs = self...

[View in documentation](feature_extraction.py_docs.md)

### `_sanitize_parameters`

Occurrences: 1

Context: ...actor = False     _load_tokenizer = True      def _sanitize_parameters(self, truncation=None, tokenize_kwargs=None, retu...

[View in documentation](feature_extraction.py_docs.md)

### `add_end_docstrings`

Occurrences: 2

Context: ...from typing import Any  from ..utils import add_end_docstrings from .base import GenericTensor, Pipeline, build_...

[View in documentation](feature_extraction.py_docs.md)

### `build_pipeline_init_args`

Occurrences: 2

Context: ...trings from .base import GenericTensor, Pipeline, build_pipeline_init_args   @add_end_docstrings(     build_pipeline_init_ar...

[View in documentation](feature_extraction.py_docs.md)

### `has_tokenizer`

Occurrences: 1

Context: ...@add_end_docstrings(     build_pipeline_init_args(has_tokenizer=True, supports_binary_output=False),     r"""    ...

[View in documentation](feature_extraction.py_docs.md)

### `hidden_dimension`

Occurrences: 1

Context: ... # This is a tensor of shape [1, sequence_length, hidden_dimension] representing the input string.     torch.Size([1...

[View in documentation](feature_extraction.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...   # [0] is the first available tensor, logits or last_hidden_state.         if return_tensors:             return mo...

[View in documentation](feature_extraction.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...nize_kwargs) -> dict[str, GenericTensor]:         model_inputs = self.tokenizer(inputs, return_tensors="pt", **t...

[View in documentation](feature_extraction.py_docs.md)

### `model_outputs`

Occurrences: 5

Context: ...ts      def _forward(self, model_inputs):         model_outputs = self.model(**model_inputs)         return model...

[View in documentation](feature_extraction.py_docs.md)

### `pipeline`

Occurrences: 9

Context: ...ipeline(Pipeline):     """     Feature extraction pipeline uses no model head. This pipeline extracts the hi...

[View in documentation](feature_extraction.py_docs.md)

### `pipeline_tutorial`

Occurrences: 1

Context: ...of using a pipeline in the [pipeline tutorial](../pipeline_tutorial)      This feature extraction pipeline can curren...

[View in documentation](feature_extraction.py_docs.md)

### `postprocess`

Occurrences: 1

Context: ...del_inputs)         return model_outputs      def postprocess(self, model_outputs, return_tensors=False):      ...

[View in documentation](feature_extraction.py_docs.md)

### `postprocess_params`

Occurrences: 3

Context: ...     preprocess_params = tokenize_kwargs          postprocess_params = {}         if return_tensors is not None:      ...

[View in documentation](feature_extraction.py_docs.md)

### `preprocess`

Occurrences: 1

Context: ...reprocess_params, {}, postprocess_params      def preprocess(self, inputs, **tokenize_kwargs) -> dict[str, Gen...

[View in documentation](feature_extraction.py_docs.md)

### `preprocess_params`

Occurrences: 2

Context: ...kenize_kwargs["truncation"] = truncation          preprocess_params = tokenize_kwargs          postprocess_params = {...

[View in documentation](feature_extraction.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ... arguments passed along to the tokenizer.         return_tensors (`bool`, *optional*):             If `True`, retu...

[View in documentation](feature_extraction.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...>>> result.shape  # This is a tensor of shape [1, sequence_length, hidden_dimension] representing the input string....

[View in documentation](feature_extraction.py_docs.md)

### `supports_binary_output`

Occurrences: 1

Context: ...     build_pipeline_init_args(has_tokenizer=True, supports_binary_output=False),     r"""         tokenize_kwargs (`dict`,...

[View in documentation](feature_extraction.py_docs.md)

### `tokenize_kwargs`

Occurrences: 10

Context: ..., supports_binary_output=False),     r"""         tokenize_kwargs (`dict`, *optional*):                 Additional ...

[View in documentation](feature_extraction.py_docs.md)

### `transformers`

Occurrences: 1

Context: ... tasks.      Example:      ```python     >>> from transformers import pipeline      >>> extractor = pipeline(mod...

[View in documentation](feature_extraction.py_docs.md)

### `typing`

Occurrences: 1

Context: ...from typing import Any  from ..utils import add_end_docstring...

[View in documentation](feature_extraction.py_docs.md)

